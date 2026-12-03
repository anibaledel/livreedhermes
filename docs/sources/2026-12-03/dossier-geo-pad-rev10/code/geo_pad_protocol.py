# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Anibal Edelberto Amiot
"""Key lifecycle, mask pools, persistence and replay rejection (Appendix D of the note).

Python 3.10+, standard library only. Run beside geo_core.py, audit297.py and results.py.
"""
import json
import os
import secrets
import sys
import tempfile
from hmac import compare_digest
from random import Random

from audit297 import audit
from geo_core import (block_units, corrupt, decode_form, geometric_code, pack, seven_in_block,
                      seven_in_row, seven_random, tag_for, unit_cells)
from results import finish

CUBE = "a11-cube1"


class MacKey:
    def __init__(self, material=None, key_id=None):
        self.material = material if material is not None else secrets.token_bytes(32)
        self.key_id = key_id if key_id is not None else secrets.token_hex(8)

    def erase(self):
        self.material = bytes(32)


class MaskPool:
    """Mask words with an index each; `used` records indices consumed by the sender."""

    def __init__(self, code_words, size, key_id, masks=None, used=None):
        self.key_id = key_id
        self.masks = masks if masks is not None else [secrets.choice(code_words) for _ in range(size)]
        self.used = set(used or ())

    def take(self, count):
        free = [i for i in range(len(self.masks)) if i not in self.used]
        if len(free) < count:
            raise RuntimeError("mask pool exhausted; rotate the key")
        indices = free[:count]
        self.used.update(indices)  # marked before anything is transmitted
        return indices, [self.masks[i] for i in indices]

    def erase(self):
        self.masks = [0] * len(self.masks)
        self.used = set()

    def to_json(self):
        return {"key_id": self.key_id, "masks": self.masks, "used": sorted(self.used)}

    @classmethod
    def from_json(cls, data):
        return cls(None, 0, data["key_id"], masks=list(data["masks"]), used=data["used"])


class Sender:
    def __init__(self, key, pool, cube, grids, registry=None):
        self.key, self.pool, self.cube, self.grids = key, pool, cube, grids
        self.registry = registry

    def send(self, message_words):
        message_words = tuple(message_words)
        if any(word not in self.grids for word in message_words):
            raise ValueError("invalid message word")
        if self.registry is None:
            indices, masks = self.pool.take(len(message_words))
        else:
            indices = self.registry.reserve(self.key.key_id, len(self.pool.masks),
                                            len(message_words))
            masks = [self.pool.masks[i] for i in indices]
        sent = [self.grids[m ^ k] for m, k in zip(message_words, masks)]
        tag = tag_for(self.key.material, self.key.key_id, self.cube, indices, sent)
        return {"key_id": self.key.key_id, "cube": self.cube,
                "indices": indices, "grids": sent, "tag": tag}


class Receiver:
    def __init__(self, key, pool, cube, code, grids, consumed=None, registry=None, decoder=None):
        self.key, self.pool, self.cube = key, pool, cube
        self.code, self.grids = code, grids
        self.decoder = decoder if decoder is not None else lambda grid: decode_form(grid, self.code)
        self.consumed = set(consumed or ())
        self.registry = registry

    def state(self):
        return {"key_id": self.key.key_id, "consumed": sorted(self.consumed)}

    def receive(self, msg):
        if msg["key_id"] != self.key.key_id or msg["cube"] != self.cube:
            return None
        indices = msg["indices"]
        if len(indices) != len(msg["grids"]) or len(set(indices)) != len(indices):
            return None
        if any(type(i) is not int or not 0 <= i < len(self.pool.masks) for i in indices):
            return None
        if any(i in self.consumed for i in indices):
            return None  # replay or reuse
        try:
            decoded = [self.decoder(g) for g in msg["grids"]]
        except ValueError:
            return None
        canonical = [self.grids[w] for w in decoded]
        expected = tag_for(self.key.material, self.key.key_id, self.cube, indices, canonical)
        if not compare_digest(msg["tag"], expected):
            return None
        if self.registry is not None and not self.registry.consume(self.key.key_id, indices):
            return None
        self.consumed.update(indices)  # recorded only after the tag verifies
        return tuple(w ^ self.pool.masks[i] for w, i in zip(decoded, indices))


def save_json(path, obj):
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(obj, handle)


def load_json(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def run_tests():
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        cubes, _ = audit(11)
    record = cubes[0]
    grids = geometric_code(11, record)
    code = {w: pack(g) for w, g in grids.items()}
    words = list(code)
    cells = unit_cells(record)
    blocks = [set().union(*(cells[i] for i in b)) for b in block_units(cells)]
    rng = Random(7)
    passed = []

    # 1. Key material.
    k1, k2 = MacKey(), MacKey()
    assert len(k1.material) == 32 and k1.material != k2.material and k1.key_id != k2.key_id
    k1.erase()
    assert k1.material == bytes(32)
    passed.append("key material")

    # 2. Flow with structured corruptions: accepted once, each mode.
    key = MacKey()
    pool = MaskPool(words, 96, key.key_id)
    sender = Sender(key, pool, CUBE, grids)
    receiver = Receiver(key, pool, CUBE, code, grids)
    modes = {"random": seven_random, "row": seven_in_row,
             "block": lambda r: seven_in_block(r.choice(blocks), r)}
    message_log = []
    for name, pattern in modes.items():
        msg_words = [words[rng.randrange(len(words))] for _ in range(3)]
        out = sender.send(msg_words)
        damaged = dict(out, grids=[corrupt(g, pattern(rng), rng) for g in out["grids"]])
        assert receiver.receive(damaged) == tuple(msg_words), name
        message_log.append((out, tuple(msg_words)))
    passed.append("accepts seven-cell corruption: random, row, block")

    # 3. Replay, index reuse, wrong key, wrong key id, cube, forged tag.
    first, _ = message_log[0]
    assert receiver.receive(first) is None
    fresh = sender.send([words[5]])
    assert receiver.receive(dict(fresh, indices=[first["indices"][0]])) is None
    assert receiver.receive(dict(fresh, key_id="0" * 16)) is None
    assert receiver.receive(dict(fresh, cube="other")) is None
    other = MacKey()
    forged = tag_for(other.material, key.key_id, CUBE, fresh["indices"], fresh["grids"])
    assert receiver.receive(dict(fresh, tag=forged)) is None
    assert receiver.receive(fresh) == (words[5],)
    assert receiver.receive(fresh) is None
    passed.append("rejects replay, index reuse, wrong key id, cube, forged tag")

    # 4. Restart: persist both sides, reload, keep rejecting old messages.
    with tempfile.TemporaryDirectory() as tmp:
        sender_path = os.path.join(tmp, "sender.json")
        receiver_path = os.path.join(tmp, "receiver.json")
        save_json(sender_path, pool.to_json())
        save_json(receiver_path, receiver.state())
        pool2 = MaskPool.from_json(load_json(sender_path))
        state = load_json(receiver_path)
        assert state["key_id"] == key.key_id
        receiver2 = Receiver(key, pool2, CUBE, code, grids, consumed=state["consumed"])
        sender2 = Sender(key, pool2, CUBE, grids)
        before = set(pool2.used)
        new = sender2.send([words[9]])
        assert not set(new["indices"]) & before, "sender reused an index after restart"
        assert receiver2.receive(message_log[0][0]) is None
        assert receiver2.receive(new) == (words[9],)
    passed.append("restart: sender never reuses an index; receiver keeps rejecting replays")

    # 5. Exhaustion, then rotation: old tags fail under the new key.
    small = MaskPool(words, 2, key.key_id)
    s_small = Sender(key, small, CUBE, grids)
    s_small.send([words[0], words[1]])
    try:
        s_small.send([words[2]])
        raise AssertionError("expected exhaustion")
    except RuntimeError:
        pass
    new_key = MacKey()
    new_pool = MaskPool(words, 64, new_key.key_id)
    new_sender = Sender(new_key, new_pool, CUBE, grids)
    new_receiver = Receiver(new_key, new_pool, CUBE, code, grids)
    old_msg = sender.send([words[3]])
    assert new_receiver.receive(old_msg) is None
    rotated = new_sender.send([words[3]])
    assert new_receiver.receive(rotated) == (words[3],)
    key.erase()
    pool.erase()
    assert key.material == bytes(32) and all(m == 0 for m in pool.masks)
    passed.append("exhaustion raises; rotation rejects old-key tags; retired material erased")

    return {"tests_passed": passed, "pool_size": 96, "modes": list(modes)}


if __name__ == "__main__":
    results = run_tests()
    for name in results["tests_passed"]:
        print("OK:", name)
    finish("geo_pad_protocol", results, sys.argv)
