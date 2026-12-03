# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Anibal Edelberto Amiot
"""Independent enumeration of draft 297, using only Python's standard library."""
from collections import Counter
from itertools import combinations, product
from math import comb, factorial
from random import Random

N = 12
CELLS = tuple(product(range(N), repeat=2))
FULL = (1 << 576) - 1


def orbit(cell, a):
    r, c = cell
    pairs = product({r, (a-r) % N}, {c, (a-c) % N})
    return frozenset(p for x, y in pairs for p in ((x, y), (y, x)))


def shift(cell):
    return tuple((x+6) % N for x in cell)


def position(cell, dr, dc):
    r, c = cell
    return (r+dr) % N, (c+dc) % N


def supports(blocks, size, start=0):
    if size == 0:
        yield ()
    for i in range(start, len(blocks)):
        width = len(blocks[i])
        if width <= size:
            for rest in supports(blocks, size-width, i+1):
                yield (i,) + rest


def partitions(blocks, remaining):
    if not remaining:
        yield ()
        return
    anchor, *rest = remaining
    weights = [len(blocks[i]) for i in remaining]
    for group in supports([blocks[i] for i in rest],
                          24-weights[0]):
        chosen = frozenset(rest[i] for i in group) | {anchor}
        for tail in partitions(blocks, tuple(i for i in remaining if i not in chosen)):
            yield (chosen,) + tail


def reading_spec(support):
    offsets = ((-1, 0), (0, 1), (1, 0), (0, -1))
    diagonals = ((-1, -1), (-1, 1), (1, 1), (1, -1))
    sources, special = [], []
    for cell in CELLS:
        if cell not in support:
            sources.extend([(cell,)] * 4)
            continue
        neighbours = tuple(position(cell, *offset) for offset in offsets)
        if all(c in support for c in neighbours):
            copies = tuple(position(cell, *offset) for offset in diagonals
                           if position(cell, *offset) not in support)
            if not copies:
                return None, None
            sources.extend([copies] * 4)
            special.append(cell)
            continue
        for i, neighbour in enumerate(neighbours):
            if neighbour not in support:
                sources.append((neighbour,))
                continue
            choices = tuple(neighbours[j % 4] for j in (i-1, i+1)
                            if neighbours[j % 4] not in support)
            if len(choices) != 1:
                return None, None
            sources.append(choices)
    return sources, special


def audit(a):
    orbits = sorted({orbit(c, a) for c in CELLS}, key=min)
    shifted = {o: frozenset(map(shift, o)) for o in orbits}
    fixed = tuple(o for o in orbits if shifted[o] == o)
    units = tuple((o, shifted[o]) for o in orbits if min(o) < min(shifted[o]))
    mandatory = frozenset().union(*fixed)
    blocks = fixed + tuple(o | p for o, p in units)
    count = Counter()
    perfect = []
    for chosen in supports(blocks[len(fixed):], 48-len(mandatory)):
        chosen = frozenset(i+len(fixed) for i in chosen) | frozenset(range(len(fixed)))
        support = frozenset().union(*(blocks[i] for i in chosen))
        active = tuple(unit for i, unit in enumerate(units, len(fixed)) if i not in chosen)
        count['supports'] += 1
        count['admissibles'] += 2**len(active)
        sources, special = reading_spec(support)
        if sources is None:
            continue
        lookup = {c: (i, side) for i, unit in enumerate(active)
                  for side, o in enumerate(unit) for c in o}
        masks = [0]*len(active)
        base = 0
        for j, cells in enumerate(sources):
            labels = {lookup[c] for c in cells}
            if len(labels) != 1:
                if len({i for i, _ in labels}) > 1:
                    count['potential_mixed_supports'] += 1
                break
            (i, side), = labels
            masks[i] |= 1 << j
            base |= side << j
        else:
            assert all(masks) and sum(masks) == FULL
            readings = [base]
            for mask in masks:
                readings += [r ^ mask for r in readings]
            assert len(set(readings)) == len(readings)
            assert all(r.bit_count() == 288 for r in readings)
            reading_set = set(readings)
            assert all(r ^ FULL in reading_set for r in readings)
            perfect.append((chosen, support, readings, active))
            count['parfaites'] += len(readings)
            print(a, len(active), sorted(m.bit_count() for m in masks), 'cas speciaux', len(special))
    hits = [0]*len(perfect)
    maps = Counter()
    for partition in partitions(blocks, tuple(range(len(blocks)))):
        matched = 0
        for i, (chosen, _, _, _) in enumerate(perfect):
            if all(sum(len(blocks[j]) for j in level & chosen) == 8 for level in partition):
                hits[i] += factorial(6)
                matched += 1
        maps[matched] += factorial(6)
    all_readings = set().union(*(set(p[2]) for p in perfect))
    print(a, dict(count), 'cubes', len(perfect), 'lectures distinctes', len(all_readings))
    print(a, 'partitions non etiquetees', {k: v//factorial(6) for k, v in maps.items()},
          'partitions par support', [v//factorial(6) for v in hits])
    cubes = [p[2] for p in perfect]
    for k in (1, 2):
        checks = [x ^ y ^ z in all_readings
                  for A, B, C in combinations(cubes, 3)
                  for x, y, z in product(*(q[:1] if k == 1 else (q[0], q[-1])
                                           for q in (A, B, C)))]
        print(a, 'triples entre trois cubes, non ordonnes', sum(checks), len(checks))
    hits = trials = 0
    for i, A in enumerate(cubes):
        outside = [r for j, B in enumerate(cubes) if j != i for r in B]
        for x in A[1:]:
            hits += sum(A[0] ^ x ^ y in all_readings for y in outside)
            trials += len(outside)
    print(a, 'triples avec une base imposee', hits, trials)
    assert all(sum((r >> (4*i) & 15) << (4*j)
                   for i, cell in enumerate(CELLS) for j in [CELLS.index(shift(cell))])
               == r ^ FULL for r in all_readings)
    multiplicities = Counter(r for cube in cubes for r in cube)
    print(a, 'multiplicites des lectures', dict(sorted(Counter(multiplicities.values()).items())))
    return perfect, all_readings


def cell_mask(cells):
    return sum(1 << (12*r+c) for r, c in cells)


def grid_masks(cubes):
    for _, support, _, active in cubes:
        orange = cell_mask(support)
        mobile = ((1 << 144) - 1) ^ orange
        units = [tuple(map(cell_mask, unit)) for unit in active]
        for sides in product(range(2), repeat=len(units)):
            violet = sum(unit[side] for unit, side in zip(units, sides))
            yield violet, mobile ^ violet, orange


def audit_products(cubes):
    grids = sorted(set(grid_masks(cubes)))
    valid = set(grids)
    unordered_forms = {min(g, (g[1], g[0], g[2])) for g in grids}
    print("Grilles et formes distinctes, deux placements reunis", len(grids),
          len(unordered_forms))
    domain = tuple(product(range(3), repeat=2))
    permutation = (1, 0, 2)
    reps = [(i, j) for i, j in domain
            if (i, j) <= (permutation[i], permutation[j])]
    candidates = []
    for values in product(range(3), repeat=len(reps)-1):
        table = {(2, 2): 2}
        for (i, j), value in zip(reps[:-1], values):
            table[i, j] = value
            table[permutation[i], permutation[j]] = permutation[value]
        candidates.append(tuple(table[key] for key in domain))
    unary = {tuple(p[key[axis]] for key in domain)
             for p in (range(3), permutation) for axis in range(2)}
    assert unary <= set(candidates)
    rng = Random(297)
    for _ in range(10000):
        if set(candidates) == unary:
            break
        g, h = rng.choices(grids, k=2)
        regions = [g[i] & h[j] for i, j in domain]
        survivors = []
        for table in candidates:
            out = [0, 0, 0]
            for region, colour in zip(regions, table):
                out[colour] |= region
            if tuple(out) in valid:
                survivors.append(table)
        candidates = survivors
    assert set(candidates) == unary
    print("81 tables equivariantes, quatre preservent la perfection",
          "(les deux projections et leur composee avec la transposition)")


if __name__ == '__main__':
    import sys
    from results import finish
    left, readings_left = audit(11)
    right, readings_right = audit(0)
    print('Lectures communes', len(readings_left & readings_right))
    print("Paires de lectures avec repetition",
          *(comb(len(R)+1, 2) for R in (readings_left, readings_right)))
    audit_products(left + right)
    summary = {}
    for name, cubes, readings in (('between_cells', left, readings_left),
                                  ('cell_centres', right, readings_right)):
        grids = sum(len(cube[2]) for cube in cubes)
        summary[name] = {'cubes': len(cubes), 'perfect_grids': grids,
                         'forms': grids // 2, 'distinct_readings': len(readings)}
    summary['common_readings'] = len(readings_left & readings_right)
    summary['pairs_with_repetition'] = {
        name: comb(len(R)+1, 2) for name, R in (('between_cells', readings_left),
                                                ('cell_centres', readings_right))}
    assert summary['between_cells']['perfect_grids'] == 576
    assert summary['cell_centres']['perfect_grids'] == 6400
    assert summary['common_readings'] == 0
    finish('audit297', summary, sys.argv)

