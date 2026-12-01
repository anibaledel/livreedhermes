# SPDX-License-Identifier: AGPL-3.0-only
"""Public known-answer vector and shared-register tests."""
import io
import json
import multiprocessing
import sys
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory

from audit297 import audit
from durable_indices import DurableIndices
from geo_core import decode_form, geometric_code, half_shift, pack
from geo_pad_protocol import MacKey, MaskPool, Receiver, Sender
from results import finish

CUBE = "a11-cube1"
VECTOR = Path(__file__).with_name("data") / "reference-vector.json"


def reference_vector(grids, code):
    # Public deterministic fixtures for interoperability, never deployment keys.
    key = MacKey(bytes(range(32)), "0001020304050607")
    words = sorted(grids)
    masks, messages = words[2:4], words[4:6]
    pool = MaskPool(None, 0, key.key_id, masks=masks)
    packet = Sender(key, pool, CUBE, grids).send(messages)
    received = bytearray(half_shift(packet["grids"][0]))
    changed = [0, 13, 26, 39, 52, 65, 78]
    for index in changed:
        received[index] = (received[index] + 1) % 3
    incoming = dict(packet, grids=[bytes(received), packet["grids"][1]])
    corrected = [decode_form(g, code) for g in incoming["grids"]]
    ciphertext = [m ^ k for m, k in zip(messages, masks)]
    assert corrected == ciphertext
    recovered = Receiver(key, pool, CUBE, code, grids).receive(incoming)
    assert recovered == tuple(messages)
    return {
        "fixture": "Public test keys and masks only",
        "cube": CUBE,
        "key_id": key.key_id,
        "hmac_key_hex": key.material.hex(),
        "indices": packet["indices"],
        "messages": messages,
        "masks": masks,
        "ciphertext_words": ciphertext,
        "canonical_ciphertext_grids_hex": [g.hex() for g in packet["grids"]],
        "changed_cell_indices_in_first_shifted_grid": changed,
        "received_grids_hex": [g.hex() for g in incoming["grids"]],
        "corrected_words": corrected,
        "tag_hex": packet["tag"].hex(),
        "tag_accepted": recovered is not None,
        "recovered_words": list(recovered),
    }


def send_worker(path, key, pool, grids, barrier, results):
    sender = Sender(key, pool, CUBE, grids, DurableIndices(path))
    barrier.wait(15)
    results.put(sender.send([0, 0]))


def receive_worker(path, key, pool, grids, code, packet, barrier, results):
    receiver = Receiver(key, pool, CUBE, code, grids, registry=DurableIndices(path))
    barrier.wait(15)
    results.put(receiver.receive(packet))


def race(worker, args):
    ctx = multiprocessing.get_context("spawn")
    barrier = ctx.Barrier(2)
    results = ctx.Queue()
    processes = [ctx.Process(target=worker, args=(*args, barrier, results))
                 for _ in range(2)]
    try:
        for process in processes:
            process.start()
        values = [results.get(timeout=20) for _ in processes]
        for process in processes:
            process.join(10)
            assert process.exitcode == 0, process.exitcode
        return values
    finally:
        for process in processes:
            if process.is_alive():
                process.kill()
                process.join()
        results.close()


def check_concurrency(grids, code):
    key = MacKey()
    pool = MaskPool(list(grids), 8, key.key_id)
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "indices.sqlite3"
        DurableIndices(path, create=True)
        first, second = race(send_worker, (path, key, pool, grids))
        assert len(set(first["indices"] + second["indices"])) == 4
        assert sorted(first["indices"] + second["indices"]) == [0, 1, 2, 3]
        outcomes = race(receive_worker, (path, key, pool, grids, code, first))
        assert outcomes.count((0, 0)) == outcomes.count(None) == 1
        receiver = Receiver(key, pool, CUBE, code, grids, registry=DurableIndices(path))
        assert receiver.receive(first) is None
        assert receiver.receive(second) == (0, 0)


if __name__ == "__main__":
    with redirect_stdout(io.StringIO()):
        cubes, _ = audit(11)
    grids = geometric_code(11, cubes[0])
    code = {word: pack(grid) for word, grid in grids.items()}
    vector = reference_vector(grids, code)
    if "--write-vector" in sys.argv:
        VECTOR.write_text(json.dumps(vector, indent=2) + "\n", encoding="utf-8")
    assert vector == json.loads(VECTOR.read_text(encoding="utf-8"))
    check_concurrency(grids, code)
    print("Reference vector matches; concurrent senders reserved disjoint indices; exactly one receiver delivered plaintext.")
    finish("verify_reference_and_concurrency",
           {"reference_matches": True, "concurrent_senders": 2,
            "distinct_reserved_indices": 4, "concurrent_receivers": 2,
            "plaintext_deliveries": 1}, sys.argv)
