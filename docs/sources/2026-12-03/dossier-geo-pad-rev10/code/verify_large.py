# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Anibal Edelberto Amiot
# Écrit à la demande de l'auteur ; l'IA n'est ni auteur ni co-auteur.
"""Check the original geometric generator and authenticated large frames."""
from pathlib import Path
from tempfile import TemporaryDirectory
from random import Random
from secrets import randbits
import sys

import numpy as np
from durable_indices import DurableIndices
from geo_large import LargeAlphabet, LargeFrame
from geo_pad_protocol import MacKey, MaskPool
from results import finish


def shifted_noise(grid, code, positions):
    shifted = np.roll(np.frombuffer(grid, dtype=np.uint8).reshape(code.side, code.side),
                      (code.side//2, code.side//2), (0, 1)).ravel().copy()
    shifted[positions] = (shifted[positions] + 1) % 3
    return shifted.tobytes()


def run():
    rng = Random(47)
    results = {}
    for order in (18, 30):
        code = LargeAlphabet(order)
        for i in range(code.width):
            word = 1 << i
            assert code.decode(shifted_noise(code[word], code, code.copies[0][:15])) == word
        key = MacKey()
        pool = MaskPool(None, 0, key.key_id, masks=[randbits(code.width) for _ in range(16)])
        with TemporaryDirectory() as tmp:
            db = DurableIndices(Path(tmp)/"indices.sqlite3", create=True)
            frame = LargeFrame(order, key, pool, db)
            payload = bytes(range(16))
            packet = frame.send(payload)
            assert frame.receive(dict(packet, tag=bytes(32))) is None
            for errors in (7, 15):
                damaged = [shifted_noise(g, code, rng.sample(range(code.side**2), errors))
                           for g in packet["grids"]]
                assert frame.receive(dict(packet, grids=damaged)) == payload
                assert frame.receive(packet) is None
                if errors == 7:
                    packet = frame.send(payload)
        results[str(order)] = dict(side=code.side, local_bits=code.q, copies=32, width=code.width,
                                   distance=32, tested_errors=[7, 15], grids=frame.count,
                                   mask_bits=frame.count*code.width)
    print(results)
    return results


if __name__ == "__main__":
    finish("verify_large", run(), sys.argv)
