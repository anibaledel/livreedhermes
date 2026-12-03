# SPDX-License-Identifier: AGPL-3.0-only
"""Ordre 18 : distance minimale et décodage pour la famille blocs 3×3.

Famille : construction_order18_blocs3.py. Une forme est une classe {g, π∘g}
(π échange A et B, comme le codebook du 12×12 prend le minimum de w et de
son complément). Chaque paire de blocs {u, u+(3,3)} a 3 options possibles :
C, (A,B) ou (B,A). Le coût d'une grille reçue est additif sur les paires,
donc le décodage exact sous contrainte de tiers choisit six options C
par ordre de surcoût croissant par rapport à la meilleure orientation mobile.
"""
import random
import sys

from results import finish
from construction_order18_blocs3 import build, PI, A, B, C, NB, S, HB, DOMAIN

N = 18


def pair_cells(u, v):
    cells = []
    for uu, vv in ((u, v), ((u + HB) % NB, (v + HB) % NB)):
        cells += [(S * uu + a, S * vv + b) for a in range(S) for b in range(S)]
    return cells


def options(u, v):
    """Trois options pour la paire de blocs contenant (u, v) dans DOMAIN."""
    (u2, v2) = ((u + HB) % NB, (v + HB) % NB)
    return {
        "C": {(u, v): C, (u2, v2): C},
        "AB": {(u, v): A, (u2, v2): B},
        "BA": {(u, v): B, (u2, v2): A},
    }


def decode(received):
    """Return a closest balanced grid and its cell Hamming distance."""
    choices = []
    for u, v in DOMAIN:
        candidates = options(u, v)
        costs = {
            name: sum(received[i][j] != tint
                      for block, tint in assignment.items()
                      for i, j in cells_of(block))
            for name, assignment in candidates.items()
        }
        mobile = min(("AB", "BA"), key=costs.__getitem__)
        choices.append((costs["C"] - costs[mobile], costs[mobile],
                        candidates["C"], candidates[mobile]))
    choices.sort(key=lambda option: option[0])
    blocks, distance = {}, 0
    for i, (extra, cost, fixed, mobile) in enumerate(choices):
        blocks.update(fixed if i < 6 else mobile)
        distance += cost + (extra if i < 6 else 0)
    grid = [[blocks[(i // S, j // S)] for j in range(N)] for i in range(N)]
    return grid, distance


def cells_of(blk):
    u, v = blk
    return [(S * u + a, S * v + b) for a in range(S) for b in range(S)]


def cell_dist(g, h):
    return sum(g[i][j] != h[i][j] for i in range(N) for j in range(N))


def class_dist(g, h):
    """Distance entre classes {g, π∘g} et {h, π∘h}."""
    ph = [[PI[x] for x in row] for row in h]
    return min(cell_dist(g, h), cell_dist(g, ph))


def min_distance_check(rng, trials=300):
    """Distance minimale des classes : voisins à une paire près, plus échantillons."""
    best = 10**9
    for s in range(trials):
        g = build(rng.randrange(10**6))
        for (u, v) in DOMAIN:
            for name, opt in options(u, v).items():
                if name == "C" or g[u*S][v*S] == C:
                    continue
                h = [row[:] for row in g]
                for blk, t in opt.items():
                    for (i, j) in cells_of(blk):
                        h[i][j] = t
                if h != g:
                    best = min(best, class_dist(g, h))
    return best


def decode_trials(rng, errors, trials=2000):
    ok = 0
    for _ in range(trials):
        g = build(rng.randrange(10**6))
        r = [row[:] for row in g]
        for (i, j) in rng.sample([(i, j) for i in range(N) for j in range(N)], errors):
            r[i][j] = (r[i][j] + rng.choice((1, 2))) % 3
        out, distance = decode(r)
        assert distance == errors
        assert all(sum(row.count(t) for row in out) == 108 for t in (A, B, C))
        if out == g or [[PI[x] for x in row] for row in out] == g:
            ok += 1
    return ok, trials


if __name__ == "__main__":
    rng = random.Random(18)
    d = min_distance_check(rng)
    print(f"distance minimale entre classes (voisinage d'une paire, échantillon) : {d}")
    ok7, t7 = decode_trials(rng, 7)
    ok8, t8 = decode_trials(rng, 8)
    print(f"décodage exact : 7 erreurs {ok7}/{t7} ; 8 erreurs {ok8}/{t8}")
    recorded = {"distance_minimale_echantillon": d,
                "decodage_7_erreurs": [ok7, t7], "decodage_8_erreurs": [ok8, t8]}
    if "--verifie" in sys.argv:
        assert d == 18, d
        assert ok7 == t7, (ok7, t7)
        assert ok8 == t8, (ok8, t8)
        uniform = [[A] * N for _ in range(N)]
        out, distance = decode(uniform)
        assert all(sum(row.count(t) for row in out) == 108 for t in (A, B, C))
        assert distance == cell_dist(out, uniform) == 216
        recorded["entree_uniforme_distance"] = distance
        print("OK : distance 18, décodage équilibré aux rayons 7 et 8")
    finish("verify_order18_code", recorded, sys.argv)
