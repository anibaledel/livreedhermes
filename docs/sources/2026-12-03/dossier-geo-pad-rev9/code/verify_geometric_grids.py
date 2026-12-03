# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Anibal Edelberto Amiot
"""Grid-level checks: parity-code grids, distance 16 on real grids, seven-cell decoding, HMAC demo.

Run beside audit297.py, geo_core.py, results.py and verify_geometric_pad.py (Python 3.10+).
The HMAC key below is a public, deterministic test value. It is not a production key.
"""
import contextlib
import io
import sys
from hashlib import sha256
from hmac import compare_digest
from itertools import combinations
from random import Random

from audit297 import audit
from geo_core import (block_units, cell_distance, corrupt, decode, geometric_code,
                      pack, seven_in_block, seven_in_row, seven_random, tag_for, unit_cells)
from results import finish
from verify_geometric_pad import PROFILES, verify

DEMO_KEY = sha256(b"public test fixture").digest()  # PUBLIC TEST VALUE, NOT A PRODUCTION KEY
DEMO_KEY_ID = "demo-key-id"


def check_authentication(grids, code, rng):
    first, second, third = list(grids)[:3]
    messages, masks = (first, second), (second, third)
    sent = [grids[m ^ k] for m, k in zip(messages, masks)]
    cube, indices = "a11-cube1", (4, 5)
    tag = tag_for(DEMO_KEY, DEMO_KEY_ID, cube, indices, sent)

    def receive(received, received_indices=indices, received_tag=tag,
                received_cube=cube, received_key_id=DEMO_KEY_ID):
        decoded = [decode(grid, code) for grid in received]
        canonical = [grids[word] for word in decoded]
        expected = tag_for(DEMO_KEY, received_key_id, received_cube, received_indices, canonical)
        if not compare_digest(received_tag, expected):
            return None
        return tuple(word ^ mask for word, mask in zip(decoded, masks))

    corrected = [corrupt(g, seven_random(rng), rng) for g in sent]
    assert receive(corrected) == messages
    assert receive([grids[(messages[0] ^ masks[0]) ^ second], sent[1]]) is None
    assert receive(sent[::-1]) is None
    assert receive(sent, (5, 4)) is None
    assert receive(sent, received_cube="other-cube") is None
    assert receive(sent, received_key_id="0" * 16) is None
    assert receive(sent, received_tag=bytes([tag[0] ^ 1]) + tag[1:]) is None
    assert receive(sent[:1], (4,)) is None
    return True


def main():
    for short, long in PROFILES:
        with contextlib.redirect_stdout(io.StringIO()):
            verify(short, long)
    rng = Random(311)
    codewords = perfect = pairs = 0
    modes = {'random': 0, 'row': 0, 'block': 0}
    for a in (11, 0):
        with contextlib.redirect_stdout(io.StringIO()):
            cubes, _ = audit(a)
        for index, record in enumerate(cubes):
            grids = geometric_code(a, record)
            code = {word: pack(grid) for word, grid in grids.items()}
            perfect += len(record[2])
            distances = [cell_distance(x, y) for x, y in combinations(code.values(), 2)]
            assert min(distances) == 16, (a, index)
            pairs += len(distances)
            cells = unit_cells(record)
            blocks = [set().union(*(cells[i] for i in block)) for block in block_units(cells)]
            for word, grid in grids.items():
                assert decode(corrupt(grid, seven_random(rng), rng), code) == word
                modes['random'] += 1
                assert decode(corrupt(grid, seven_in_row(rng), rng), code) == word
                modes['row'] += 1
                assert decode(corrupt(grid, seven_in_block(rng.choice(blocks), rng), rng), code) == word
                modes['block'] += 1
            codewords += len(grids)
            if a == 11 and index == 0:
                check_authentication(grids, code, rng)
    assert (codewords, perfect) == (1760, 6976)
    print(f"{codewords} parity-code codewords out of {perfect} perfect grids across 20 cubes.")
    print(f"{pairs} within-cube pairs checked; minimum distance 16 in every cube.")
    print(f"seven-cell decoding trials: {modes}")
    print("HMAC-SHA-256 demo: correction accepted; substitution, order, key id, cube, tag and truncation rejected.")
    finish('verify_geometric_grids', {
        'codewords': codewords, 'perfect_grids': perfect, 'within_cube_pairs': pairs,
        'min_distance': 16, 'seven_cell_trials': modes,
        'authentication_demo': 'accepted correction; rejected substitution, order, key id, cube, tag, truncation',
        'demo_key': 'public test value, not for production'}, sys.argv)


if __name__ == '__main__':
    main()
