# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Anibal Edelberto Amiot
"""Table 3 (families of 32 forms) and Table A2 (triangles joining units), with spanning-tree checks.

Run beside audit297.py, geo_core.py and results.py (Python 3.10+).
"""
import contextlib
import io
import sys

from audit297 import CELLS, audit, orbit, reading_spec, shift
from geo_core import INDEX, block_units, cube_grids, unit_cells
from results import finish

FLIP = bytes((1, 0, 2))

# Table A2: (unit in the first cube, unit in the second cube, cell, side 0=N 1=E 2=S 3=W).
B_ROWS = [(1, 3, (0, 2), 0), (2, 4, (0, 3), 0), (3, 5, (0, 4), 0), (5, 6, (1, 2), 0),
          (7, 7, (2, 2), 0), (4, 1, (0, 0), 0), (1, 2, (0, 1), 0), (4, 2, (0, 1), 2),
          (4, 6, (1, 1), 1), (6, 4, (1, 3), 0), (6, 6, (1, 3), 2), (6, 5, (1, 4), 2),
          (6, 7, (2, 3), 0)]
C_ROWS = [(1, 1, (0, 1), 0), (3, 4, (0, 5), 0), (4, 5, (1, 2), 0), (5, 6, (1, 3), 0),
          (6, 7, (1, 4), 0), (8, 8, (2, 3), 0), (4, 2, (0, 2), 0), (2, 2, (0, 2), 1),
          (1, 2, (0, 2), 3), (2, 6, (0, 3), 0), (2, 3, (0, 3), 1), (6, 3, (0, 4), 0),
          (3, 3, (0, 4), 1), (7, 5, (2, 2), 0), (7, 8, (2, 2), 1)]

# Table A1: representatives of the yellow orbits, with the mirror placement a.
A1 = {
    'B1': (11, [(0, 0), (0, 1), (0, 5), (1, 4), (2, 3)]),
    'B5': (11, [(0, 5), (1, 1), (1, 3), (1, 4), (2, 3)]),
    'C1': (0, [(0, 0), (0, 2), (0, 4), (0, 6), (1, 1), (1, 5), (2, 4), (3, 3)]),
    'C6': (0, [(0, 0), (0, 3), (0, 6), (1, 1), (1, 5), (2, 2), (2, 4), (3, 3)]),
}


def span(masks):
    out = [0]
    for mask in masks:
        out += [x ^ mask for x in out]
    assert len(set(out)) == 64
    return out


def check_families(cubes_by_a):
    totals = {'families': 0, 'forms': 0, 'by_placement': {11: 0, 0: 0}}
    for a, cubes in cubes_by_a.items():
        for record in cubes:
            grids, cells = cube_grids(record)
            U = len(cells)
            masks = [sum(1 << i for i in block) for block in block_units(cells)]
            subgroup = span(masks)
            sigma = (1 << U) - 1  # flipping every unit is the half-shift
            half_shift = [INDEX[shift(x)] for x in CELLS]
            seen, families = set(), []
            for word in grids:
                if word in seen:
                    continue
                members = [word ^ s for s in subgroup]
                assert all(m in grids for m in members)
                seen.update(members)
                families.append(members)
            assert len(seen) == len(grids) == 2 ** U
            assert len(families) == 2 ** (U - 6), (a, U, len(families))
            for members in families:
                assert len(set(members)) == 64
                assert all(m ^ sigma in members for m in members)
                forms = set()
                for m in members:
                    g, g2 = grids[m], grids[m ^ sigma]
                    # Half-shift identity g∘σ = π∘g: flipping all units equals the shifted grid.
                    assert all(g2[i] == FLIP[g[i]] == g[half_shift[i]] for i in range(144))
                    forms.add(min(g, g2))
                assert len(forms) == 32
            totals['families'] += len(families)
            totals['forms'] += 32 * len(families)
            totals['by_placement'][a] += len(families)
    assert totals['families'] == 109 and totals['forms'] == 3488
    assert totals['by_placement'] == {11: 9, 0: 100}
    return totals


def support_from_reps(a, reps):
    support = set()
    for r in reps:
        o = orbit(r, a)
        support |= o | frozenset(map(shift, o))
    return frozenset(support)


def unit_labels(record):
    labels = {}
    for i, (o, p) in enumerate(record[3], 1):
        for c in o | p:
            labels[c] = i
    return labels


def check_triangles(cubes_by_a):
    report = {}
    for pair, rows in (('B', B_ROWS), ('C', C_ROWS)):
        names = ('B1', 'B5') if pair == 'B' else ('C1', 'C6')
        records = {}
        for name in names:
            a, reps = A1[name]
            support = support_from_reps(a, reps)
            assert len(support) == 48, (name, len(support))
            matches = [r for r in cubes_by_a[a] if r[1] == support]
            assert len(matches) == 1, name
            records[name] = matches[0]
        sources = {name: reading_spec(records[name][1])[0] for name in names}
        labels = {name: unit_labels(records[name]) for name in names}
        counts = {name: len(records[name][3]) for name in names}
        edges = []
        for i, j, cell, side in rows:
            t = 4 * INDEX[cell] + side
            for name, expected in ((names[0], i), (names[1], j)):
                got = {labels[name][c] for c in sources[name][t]}
                assert got == {expected}, (name, cell, side, got, expected)
            edges.append((i, j))
        parent = {}

        def find(x):
            parent.setdefault(x, x)
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for i, j in edges:
            ri, rj = find(('A', i)), find(('B', j))
            assert ri != rj, ('cycle', i, j)
            parent[ri] = rj
        roots = {find(('A', i)) for i in range(1, counts[names[0]] + 1)}
        roots |= {find(('B', j)) for j in range(1, counts[names[1]] + 1)}
        assert len(roots) == 1, 'not connected'
        assert len(edges) == counts[names[0]] + counts[names[1]] - 1
        report[pair] = {'pair': list(names), 'units': counts, 'triangles': len(rows),
                        'spanning_tree': True}
    return report


if __name__ == '__main__':
    cubes_by_a = {}
    for a in (11, 0):
        with contextlib.redirect_stdout(io.StringIO()):
            perfect, _ = audit(a)
        cubes_by_a[a] = perfect
    families = check_families(cubes_by_a)
    triangles = check_triangles(cubes_by_a)
    print(f"families {families['families']}, forms {families['forms']}, "
          f"per placement {families['by_placement']}")
    print('triangle tables verified:', ', '.join(triangles))
    finish('verify_families_triangles', {'families': families, 'triangles': triangles}, sys.argv)
