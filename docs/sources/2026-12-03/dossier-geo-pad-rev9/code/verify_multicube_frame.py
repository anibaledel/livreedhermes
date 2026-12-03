# SPDX-License-Identifier: AGPL-3.0-only
"""Verify the alphabet and exercise an authenticated, shifted, noisy frame."""
from itertools import combinations
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory
import sys

from durable_indices import DurableIndices
from geo_core import cell_distance, corrupt, half_shift, pack, seven_random
from geo_multicube import (FRAME_GRIDS, MultiCubeReceiver, MultiCubeSender,
                           alphabet, decode_payload, encode_payload)
from geo_pad_protocol import MacKey, MaskPool
from results import finish


def run():
    identifier, grids = alphabet()
    words = [(pack(g), pack(half_shift(g))) for g in grids]
    minimum = min(min(cell_distance(x, y), cell_distance(x, shifted))
                  for (x, _), (y, shifted) in combinations(words, 2))
    assert minimum == 16
    for payload in (bytes(16), bytes(range(16)), bytes([255])*16):
        assert decode_payload(encode_payload(payload)) == payload
    rng = Random(105)
    payload = bytes(range(16))
    key = MacKey()
    pool = MaskPool(list(range(1024)), 2*FRAME_GRIDS, key.key_id)
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "indices.sqlite3"
        sender = MultiCubeSender(key, pool, DurableIndices(path, create=True))
        receiver = MultiCubeReceiver(key, pool, DurableIndices(path))
        packet = sender.send(payload)
        assert len(packet["grids"]) == FRAME_GRIDS and packet["cube"] == identifier
        assert receiver.receive(dict(packet, grids=packet["grids"][:-1])) is None
        assert receiver.receive(dict(packet, cube="wrong-alphabet")) is None
        altered = [corrupt(half_shift(g), seven_random(rng), rng) for g in packet["grids"]]
        assert receiver.receive(dict(packet, grids=altered)) == payload
        assert receiver.receive(packet) is None
        second = sender.send(payload)
        assert set(packet["indices"]).isdisjoint(second["indices"])
        assert receiver.receive(second) == payload
    print("1024 multi-cube forms; minimum distance 16; 128 bits recovered from 13 shifted grids with seven errors each.")
    return {"alphabet_identifier": identifier, "alphabet_size": len(grids),
            "compared_pairs": len(grids)*(len(grids)-1)//2, "minimum_distance": minimum,
            "payload_bits": 128, "grids_per_frame": FRAME_GRIDS,
            "mask_bits_per_frame": 130, "hmac_tag_bytes": 32}


if __name__ == "__main__":
    finish("verify_multicube_frame", run(), sys.argv)
