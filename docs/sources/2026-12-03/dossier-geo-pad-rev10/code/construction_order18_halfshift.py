# SPDX-License-Identifier: AGPL-3.0-only
"""Ordre 18 : tricoloration 108/108/108 qui conserve le demi-décalage.

Analogue direct du 12×12 : demi-décalage h = (9, 9) sur le tore 18×18,
combiné à l'échange de deux classes (A = gris, B = jaune), la classe
C = rouge ∪ bleu restant fixe. Relation exigée pour toute case x :
    T(x + h) = π(T(x)),  π = (A B) , π(C) = C.

Construction. Le domaine D = lignes 0..8 (162 cases) contient exactement
un représentant de chaque paire {x, x + h}. On choisit 54 cases de D en
classe C (donc 108 cases C au total) et une orientation A/B pour les 108
autres (donc 108 A et 108 B). Chaque choix donne une grille valide : le
nombre de choix possibles est C(162, 54) · 2^108.
"""
import random
import sys
from collections import Counter

from results import finish

N, H = 18, 9
A, B, C = 0, 1, 2
PI = {A: B, B: A, C: C}
DOMAIN = [(i, j) for i in range(H) for j in range(N)]


def build(seed):
    rng = random.Random(seed)
    c_cells = set(rng.sample(DOMAIN, 54))
    grid = [[None] * N for _ in range(N)]
    for (i, j) in DOMAIN:
        if (i, j) in c_cells:
            grid[i][j] = C
            grid[(i + H) % N][(j + H) % N] = C
        else:
            t = rng.choice((A, B))
            grid[i][j] = t
            grid[(i + H) % N][(j + H) % N] = PI[t]
    return grid


def verify(grid):
    flat = Counter(x for row in grid for x in row)
    counts_ok = flat[A] == flat[B] == flat[C] == 108
    half_ok = all(grid[(i + H) % N][(j + H) % N] == PI[grid[i][j]]
                  for i in range(N) for j in range(N))
    return counts_ok, half_ok


if __name__ == "__main__":
    seeds = range(1000) if "--verifie" in sys.argv else range(1)
    bad = []
    for s in seeds:
        g = build(s)
        ok_c, ok_h = verify(g)
        if not (ok_c and ok_h):
            bad.append(s)
    print(f"grilles testées : {len(seeds)} ; échecs : {bad}")
    assert not bad, bad
    if "--verifie" in sys.argv:
        print("OK : 108/108/108 et demi-décalage (9,9) avec échange A<->B sur toutes les cases")
    finish("construction_order18_halfshift",
           {"grilles_testees": len(seeds), "echecs": bad, "effectifs_108_108_108": True,
            "demi_decalage_9_9_echange_A_B": True}, sys.argv)
