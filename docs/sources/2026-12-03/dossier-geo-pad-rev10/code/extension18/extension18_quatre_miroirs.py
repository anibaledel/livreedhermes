# SPDX-License-Identifier: AGPL-3.0-only
"""Extension à l'ordre 18 du critère du brouillon (quatre miroirs, demi-période, 1/3).

Hypothèse d'extension (non démontrée par la théorie du 12×12) :
- tore Z_18², groupe H des quatre miroirs avec a = 17 (axes entre cases) ou a = 0 (axes par les centres) ;
- σ = (9, 9), demi-période ; π = (V M), O fixe ;
- grille admissible : H-invariante, unifiée (g∘σ = π∘g), |O| = 108, |V| = |M| = 108.

Comptage exact : les orbites de H sont regroupées en classes sous σ.
Une orbite fixée par σ doit être O. Une paire {Ω, σΩ} est O (1 choix) ou non-O
(2 choix : laquelle des deux orbites est V). On compte par programmation dynamique
sur la taille de S = g⁻¹(O).
"""
import sys
from collections import defaultdict

N = 18
H_PERIOD = 9


def group_orbits(a):
    def refl(p):
        r, c = p
        return [((a - r) % N, c), (r, (a - c) % N), (c, r), ((a - c) % N, (a - r) % N)]
    seen, orbits = set(), []
    for r in range(N):
        for c in range(N):
            if (r, c) in seen:
                continue
            orb, stack = set(), [(r, c)]
            while stack:
                p = stack.pop()
                if p in orb:
                    continue
                orb.add(p)
                stack.extend(refl(p))
            seen |= orb
            orbits.append(frozenset(orb))
    return orbits


def sigma(p):
    return ((p[0] + H_PERIOD) % N, (p[1] + H_PERIOD) % N)


def classes(a):
    orbits = group_orbits(a)
    index = {}
    for k, o in enumerate(orbits):
        for p in o:
            index[p] = k
    fixed, pairs, used = [], [], set()
    for k, o in enumerate(orbits):
        if k in used:
            continue
        img = {index[sigma(p)] for p in o}
        assert len(img) == 1
        j = img.pop()
        used.add(k)
        if j == k:
            fixed.append(len(o))
        else:
            used.add(j)
            pairs.append(len(o))  # |σΩ| = |Ω|
    return fixed, pairs


def count_admissible(a, target_O=108):
    """Nombre de grilles admissibles, O fixé, |O| = target_O."""
    fixed, pairs = classes(a)
    base = sum(fixed)
    # dist[t] = nombre de façons d'atteindre une taille t de O
    dist = defaultdict(int)
    dist[base] = 1
    for s in pairs:
        new = defaultdict(int)
        for t, w in dist.items():
            new[t] += 2 * w            # paire non-O : deux choix V/M
            new[t + 2 * s] += w        # paire O
        dist = new
    return dist.get(target_O, 0), len(fixed), len(pairs), base


if __name__ == "__main__":
    total = 0
    for a in (17, 0):
        n, nf, npairs, base = count_admissible(a)
        print(f"a={a}: classes fixes={nf} (taille O forcée {base}), paires={npairs}, grilles admissibles (O fixé) = {n}")
        total += n
    print(f"total (O fixé) = {total} ; toutes teintes = {3 * total}")
    if "--verifie" in sys.argv:
        assert count_admissible(17)[0] > 0 and count_admissible(0)[0] > 0
        print("OK : extension comptée exactement (sans construction ad hoc)")
