# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Anibal Edelberto Amiot
"""Shared helpers for the unified-grid scripts (standard library only, Python 3.10+)."""
import json
from hmac import digest

from audit297 import CELLS, orbit, reading_spec, shift

INDEX = {cell: i for i, cell in enumerate(CELLS)}
LOW_BITS = sum(1 << (2 * i) for i in range(144))
FLIP = bytes((1, 0, 2))  # V <-> M, O fixed; tints are 0 = V, 1 = M, 2 = O
RADIUS = 7
TAG_LABEL = "unified-pad-v2"


def pack(grid):
    return sum(tint << (2 * i) for i, tint in enumerate(grid))


def cell_distance(left, right):
    difference = left ^ right
    return ((difference | (difference >> 1)) & LOW_BITS).bit_count()


def decode(received, code):
    """Nearest codeword within radius seven; ambiguity or absence raises."""
    received = pack(received)
    candidates = [word for word, grid in code.items() if cell_distance(received, grid) <= RADIUS]
    if len(candidates) != 1:
        raise ValueError("no unique codeword within radius seven")
    return candidates[0]


SHIFT_INDICES = tuple(INDEX[shift(cell)] for cell in CELLS)


def half_shift(grid):
    return bytes(grid[index] for index in SHIFT_INDICES)


def decode_form(received, code):
    """Decode either phase to the canonical word of its half-shift class."""
    if len(received) != 144 or any(tint not in FLIP for tint in received):
        raise ValueError("invalid grid")
    direct, shifted = pack(received), pack(half_shift(received))
    candidates = [word for word, grid in code.items()
                  if min(cell_distance(direct, grid), cell_distance(shifted, grid)) <= RADIUS]
    if len(candidates) != 1:
        raise ValueError("no unique form within radius seven")
    return candidates[0]


def unit_cells(record):
    return [left | right for left, right in record[3]]


def reference_grid(record):
    reference = bytearray([2] * 144)
    for left, right in record[3]:
        for cell in left:
            reference[INDEX[cell]] = 0
        for cell in right:
            reference[INDEX[cell]] = 1
    return bytes(reference)


def flip_grid(reference, cells, word):
    grid = bytearray(reference)
    for i, unit in enumerate(cells):
        if word >> i & 1:
            for cell in unit:
                grid[INDEX[cell]] = FLIP[grid[INDEX[cell]]]
    return bytes(grid)


def block_units(cells):
    """Six blocks as lists of unit indices: each 16-cell unit, plus consecutive pairs of 8-cell units."""
    short = [i for i, unit in enumerate(cells) if len(unit) == 8]
    blocks = [[i] for i, unit in enumerate(cells) if len(unit) == 16]
    blocks += [[i, j] for i, j in zip(short[::2], short[1::2])]
    assert len(blocks) == 6
    assert sorted(i for block in blocks for i in block) == list(range(len(cells)))
    return blocks


def cube_grids(record):
    """All 2^U grids of a cube, indexed by unit bits."""
    cells = unit_cells(record)
    reference = reference_grid(record)
    return {w: flip_grid(reference, cells, w) for w in range(1 << len(cells))}, cells


def geometric_code(a, record):
    """Parity-code grids of a cube, with every admissibility property checked."""
    _, support, _, units = record
    cells = unit_cells(record)
    assert sum(map(len, cells)) == len(set().union(*cells)) == 96
    assert set().union(*cells).isdisjoint(support)
    blocks = [set().union(*(cells[i] for i in block)) for block in block_units(cells)]
    assert len(blocks) == 6 and all(len(b) == 16 for b in blocks)
    assert len(set().union(*blocks)) == 96
    sources, _ = reading_spec(support)
    assert sources is not None
    symmetries = [[INDEX[y] for y in orbit(x, a)] for x in CELLS]
    half_shift = [INDEX[shift(x)] for x in CELLS]
    short = [i for i, unit in enumerate(cells) if len(unit) == 8]
    reference = reference_grid(record)
    grids = {}
    for word in range(1 << len(units)):
        if sum(word >> i & 1 for i in short) % 2:
            continue
        grid = flip_grid(reference, cells, word)
        assert all(grid.count(tint) == 48 for tint in range(3))
        assert all(grid[i] == grid[j] for i, group in enumerate(symmetries) for j in group)
        assert all(grid[j] == FLIP[grid[i]] for i, j in enumerate(half_shift))
        assert all(len({grid[INDEX[x]] for x in choice}) == 1 for choice in sources)
        grids[word] = grid
    assert len(set(grids.values())) == len(grids)
    # Each form appears twice (word and its complement). Keep the class minimum only.
    full = (1 << len(units)) - 1
    grids = {w: g for w, g in grids.items() if w == min(w, w ^ full) and (w ^ full) in grids}
    return grids


def tag_for(key, key_id, cube, indices, canonical_grids):
    """HMAC-SHA-256 over the v2 record: label, key id, cube, indices, count, canonical grids."""
    if len(indices) != len(canonical_grids) or len(set(indices)) != len(indices):
        raise ValueError("invalid mask indices")
    record = [TAG_LABEL, key_id, cube, list(indices), len(canonical_grids),
              [grid.hex() for grid in canonical_grids]]
    return digest(key, json.dumps(record, separators=(",", ":")).encode("ascii"), "sha256")


def corrupt(grid, positions, rng):
    altered = bytearray(grid)
    for i in positions:
        altered[i] = (altered[i] + rng.randrange(1, 3)) % 3
    return bytes(altered)


def seven_random(rng):
    return rng.sample(range(144), 7)


def seven_in_row(rng):
    row, start = rng.randrange(12), rng.randrange(12)
    return [INDEX[(row, (start + k) % 12)] for k in range(7)]


def seven_in_block(block_cell_set, rng):
    return [INDEX[c] for c in rng.sample(sorted(block_cell_set), 7)]
