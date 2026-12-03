# SPDX-License-Identifier: AGPL-3.0-only
"""Check shape decoding and process interruption after durable reservation."""
import io
import multiprocessing
import os
import sys
from contextlib import redirect_stdout
from itertools import combinations
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory

from audit297 import audit
from durable_indices import DurableIndices
from geo_core import (cell_distance, corrupt, decode_form, geometric_code,
                      half_shift, pack, seven_random)
from geo_pad_protocol import MacKey, MaskPool, Receiver, Sender
from results import finish


class InterruptedRegistry(DurableIndices):
    def reserve(self, *args):
        super().reserve(*args)
        os._exit(73)

    def consume(self, *args):
        if super().consume(*args):
            os._exit(73)
        return False


def interrupt_sender(path, key, pool, grids):
    Sender(key, pool, "test-cube", grids, InterruptedRegistry(path)).send([0])


def interrupt_receiver(path, key, pool, grids, code, packet):
    Receiver(key, pool, "test-cube", code, grids,
             registry=InterruptedRegistry(path)).receive(packet)


def run_interruption(target, args):
    process = multiprocessing.get_context("spawn").Process(target=target, args=args)
    process.start()
    process.join(20)
    if process.is_alive():
        process.kill()
        process.join()
    assert process.exitcode == 73, process.exitcode


def check_restart(grids, code, rng):
    key = MacKey()
    pool = MaskPool(list(grids), 8, key.key_id)
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "indices.sqlite3"
        DurableIndices(path, create=True)
        run_interruption(interrupt_sender, (path, key, pool, grids))
        sender = Sender(key, pool, "test-cube", grids, DurableIndices(path))
        packet = sender.send([0])
        assert packet["indices"] == [1]
        packet["grids"] = [corrupt(half_shift(g), seven_random(rng), rng)
                           for g in packet["grids"]]
        run_interruption(interrupt_receiver, (path, key, pool, grids, code, packet))
        receiver = Receiver(key, pool, "test-cube", code, grids,
                            registry=DurableIndices(path))
        assert receiver.receive(packet) is None
        next_packet = sender.send([0])
        next_packet["grids"] = [corrupt(half_shift(g), seven_random(rng), rng)
                                for g in next_packet["grids"]]
        assert receiver.receive(next_packet) == (0,)
        assert receiver.receive(next_packet) is None


def run():
    rng = Random(311)
    trials = pairs = 0
    for a in (11, 0):
        with redirect_stdout(io.StringIO()):
            cubes, _ = audit(a)
        for i, record in enumerate(cubes):
            grids = geometric_code(a, record)
            code = {word: pack(g) for word, g in grids.items()}
            shifted = {word: pack(half_shift(g)) for word, g in grids.items()}
            minimum = 144
            for left, right in combinations(grids, 2):
                distance = min(cell_distance(code[left], code[right]),
                               cell_distance(code[left], shifted[right]))
                minimum = min(minimum, distance)
                pairs += 1
            assert minimum == 16, (a, i, minimum)
            for word, grid in grids.items():
                received = corrupt(half_shift(grid), seven_random(rng), rng)
                assert decode_form(received, code) == word
                trials += 1
            if a == 11 and i == 0:
                check_restart(grids, code, rng)
    print(f"{pairs} form pairs, minimum distance 16 in each cube; {trials} shifted and corrupted grids recovered.")
    print("HMAC verified after correction; sender and receiver interruptions preserved used indices.")
    return {"form_pairs": pairs, "minimum_distance": 16, "shifted_trials": trials,
            "sender_interruption": True, "receiver_interruption": True}


if __name__ == "__main__":
    finish("verify_phase_and_restart", run(), sys.argv)
