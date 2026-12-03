# SPDX-License-Identifier: AGPL-3.0-only
"""Ordre 18 : tricoloration en blocs de 3×3 monochromes, avec demi-décalage (9, 9).

Référence : livre, page 34 (sous-ensembles remplacés par une couleur).
Le tore 18×18 est un tore 6×6 de blocs 3×3 monochromes. Le demi-décalage
(9, 9) en cases vaut (3, 3) en blocs. Classes : A = gris, B = jaune,
C = rouge ∪ bleu. Relation exigée : T(x + (9,9)) = π(T(x)), avec π = (A B),
C fixe.

Construction. Le domaine D = blocs de lignes 0..2 (18 blocs) contient un
représentant de chaque paire {u, u + (3,3)}. On choisit 6 blocs de D en
classe C (donc 12 blocs C) et une orientation A/B pour les 12 autres
(donc 12 blocs A et 12 blocs B). Cela donne 108 cases par classe.
"""
import random
import sys
from collections import Counter

from results import finish

N, S, H = 18, 3, 9          # taille, taille de bloc, demi-décalage en cases
NB = N // S                  # 6 blocs par côté
HB = H // S                  # décalage en blocs : 3
A, B, C = 0, 1, 2
PI = {A: B, B: A, C: C}
DOMAIN = [(u, v) for u in range(HB) for v in range(NB)]   # 18 blocs


def build(seed):
    rng = random.Random(seed)
    c_blocks = set(rng.sample(DOMAIN, 6))
    block = {}
    for (u, v) in DOMAIN:
        if (u, v) in c_blocks:
            t = C
        else:
            t = rng.choice((A, B))
        block[(u, v)] = t
        block[((u + HB) % NB, (v + HB) % NB)] = PI[t]
    grid = [[block[(i // S, j // S)] for j in range(N)] for i in range(N)]
    return grid


def verify(grid):
    flat = Counter(x for row in grid for x in row)
    counts_ok = flat[A] == flat[B] == flat[C] == 108
    half_ok = all(grid[(i + H) % N][(j + H) % N] == PI[grid[i][j]]
                  for i in range(N) for j in range(N))
    blocks_ok = all(len({grid[S * u + a][S * v + b] for a in range(S) for b in range(S)}) == 1
                    for u in range(NB) for v in range(NB))
    return counts_ok, half_ok, blocks_ok


if __name__ == "__main__":
    seeds = range(1000) if "--verifie" in sys.argv else range(1)
    bad = []
    for s in seeds:
        ok_c, ok_h, ok_b = verify(build(s))
        if not (ok_c and ok_h and ok_b):
            bad.append(s)
    print(f"grilles testées : {len(seeds)} ; échecs : {bad}")
    assert not bad, bad
    if "--verifie" in sys.argv:
        print("OK : blocs 3×3 monochromes, 108/108/108 et demi-décalage (9,9) avec échange A<->B")
    finish("construction_order18_blocs3",
           {"grilles_testees": len(seeds), "echecs": bad, "blocs_3x3_monochromes": True,
            "effectifs_108_108_108": True, "demi_decalage_9_9_echange_A_B": True}, sys.argv)
