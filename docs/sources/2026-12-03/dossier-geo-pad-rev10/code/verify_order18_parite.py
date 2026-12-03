# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Anibal Edelberto Amiot
# Écrit à la demande de l'auteur ; l'IA n'est ni auteur ni co-auteur.
"""Code à parité paire : 6 paires de blocs C, parité paire sur les 12 orientations A/B.
Vérifie : le comptage (19 009 536 formes après quotient par π), la distance minimale 4b² (même support et supports différents), et la capacité de correction."""
import argparse
import itertools
import random
from math import comb

from results import finish
A, B, C = 0, 1, 2
PI = {A: B, B: A, C: C}

def domain():
    return [(u, v) for u in range(3) for v in range(6)]

def make(cset, orient, b):
    blk = {}
    for p in domain():
        u, v = p
        t = C if p in cset else (A if orient[p] == 0 else B)
        blk[p] = t
        blk[((u + 3) % 6, (v + 3) % 6)] = PI[t]
    n = 6 * b
    return [[blk[(i // b, j // b)] for j in range(n)] for i in range(n)]

def dist_mod_pi(g, h):
    n = len(g)
    d1 = sum(g[i][j] != h[i][j] for i in range(n) for j in range(n))
    d2 = sum(g[i][j] != PI[h[i][j]] for i in range(n) for j in range(n))
    return min(d1, d2)

def free_pairs(cset):
    return [p for p in domain() if p not in cset]

def even_vectors(k):
    for bits in itertools.product((0, 1), repeat=k):
        if sum(bits) % 2 == 0:
            yield bits

def decode(received, b):
    """Nearest balanced even-parity grid, including beyond the unique radius."""
    n = 6 * b
    if b < 1 or len(received) != n or any(len(row) != n for row in received):
        raise ValueError("invalid grid size")
    if any(tint not in PI for row in received for tint in row):
        raise ValueError("invalid tint")
    pairs = domain()
    states = {(0, 0): (0, ())}
    for u, v in pairs:
        coords = ((u, v), ((u + 3) % 6, (v + 3) % 6))
        costs = [sum(received[b*r+i][b*c+j] != tint
                     for (r, c), tint in zip(coords, (value, PI[value]))
                     for i in range(b) for j in range(b))
                 for value in (A, B, C)]
        following = {}
        for (fixed, parity), (cost, choices) in states.items():
            for value in (A, B, C):
                state = (fixed + (value == C), parity ^ (value == B))
                if state[0] > 6:
                    continue
                candidate = (cost + costs[value], choices + (value,))
                if state not in following or candidate < following[state]:
                    following[state] = candidate
        states = following
    cost, choices = states[6, 0]
    support = {p for p, value in zip(pairs, choices) if value == C}
    orientations = {p: value for p, value in zip(pairs, choices) if value != C}
    return make(support, orientations, b), cost


def check_decode(b):
    rng = random.Random(2026 + b)
    n = 6 * b
    radius = 2 * b * b - 1
    for trial in range(100):
        support = set(rng.sample(domain(), 6))
        mobile = free_pairs(support)
        bits = [rng.randrange(2) for _ in mobile[:-1]]
        bits.append(sum(bits) % 2)
        grid = make(support, dict(zip(mobile, bits)), b)
        shifted = [[grid[(i + n//2) % n][(j + n//2) % n]
                    for j in range(n)] for i in range(n)]
        received = [row[:] for row in shifted]
        if trial % 2:
            positions = rng.sample(range(n*n), radius)
        else:
            u, v = mobile[0]
            u2, v2 = (u+3) % 6, (v+3) % 6
            positions = [n*(b*r+i)+b*c+j for r, c in ((u,v),(u2,v2))
                         for i in range(b) for j in range(b)][:radius]
        for position in positions:
            i, j = divmod(position, n)
            received[i][j] = (received[i][j] + 1) % 3
        decoded, cost = decode(received, b)
        assert cost == radius and dist_mod_pi(grid, decoded) == 0
    decoded, cost = decode([[A]*n for _ in range(n)], b)
    assert [sum(row.count(t) for row in decoded) for t in (A,B,C)] == [n*n//3]*3
    assert sum(decoded[b*u][b*v] == B for u,v in domain()) % 2 == 0
    assert cost == 2*n*n//3
    print(f"ordre {n}: 100/100 demi-décalages avec {radius} erreurs; entrée uniforme équilibrée")
    return {"ordre": n, "demi_decalages_decodes": 100, "tirages": 100, "erreurs": radius,
            "entree_uniforme_equilibree": True}


def check_beyond_radius(b):
    """Exhibit a tie at half the distance and a wrong unique decision beyond it."""
    support = set(domain()[:6])
    free = free_pairs(support)
    first = make(support, dict.fromkeys(free, 0), b)
    orientations = {pair: int(pair in free[:2]) for pair in free}
    second = make(support, orientations, b)
    n = 6*b
    changes = [(i, j) for i in range(n) for j in range(n)
               if first[i][j] != second[i][j]]
    assert len(changes) == dist_mod_pi(first, second) == 4*b*b
    received = [row[:] for row in first]
    half = len(changes)//2
    for i, j in changes[:half]:
        received[i][j] = second[i][j]
    assert dist_mod_pi(received, first) == dist_mod_pi(received, second) == half
    _, cost = decode(received, b)
    assert cost == half
    i, j = changes[half]
    received[i][j] = second[i][j]
    decoded, cost = decode(received, b)
    assert dist_mod_pi(received, first) == half+1
    assert cost == half-1 and dist_mod_pi(decoded, second) == 0
    assert dist_mod_pi(decoded, first) != 0
    print(f"ordre {n}: ex aequo à {half} erreurs ; à {half+1}, une autre forme est décodée")
    return {"ordre": n, "ex_aequo_a_erreurs": half, "autre_forme_decodee_a_erreurs": half + 1}


def verify_distance(b):
    n = 6 * b
    dom = domain()

    # 1) Comptage
    total = comb(18, 6) * 2 ** 11                 # parité : 2^11 orientations paires sur 12 bits
    classes = total // 2                          # quotient par π
    print("grilles à parité paire :", total, "| formes après π :", classes,
          "| 2^24 =", 2 ** 24, "| suffisant :", classes >= 2 ** 24)

    # 2) Même support : les vecteurs v et leur complément désignent la même classe sous π.
    #    Distance minimale = 2·b²·min(poids(v⊕w), 12−poids(v⊕w)) sur les paires non équivalentes.
    cset = set(dom[:6])
    free = free_pairs(cset)
    vecs = list(even_vectors(len(free)))
    base = vecs[0]
    weights = []
    for v in vecs[1:]:
        x = sum(a != c for a, c in zip(base, v))
        if x in (0, len(free)):
            continue
        weights.append(min(x, len(free) - x))
    best_same = 2 * b * b * min(weights)
    # contrôle direct sur quelques paires, par construction complète des grilles
    for v in vecs[1:40]:
        x = sum(a != c for a, c in zip(base, v))
        if x in (0, len(free)):
            continue
        o1 = dict(zip(free, base)); o2 = dict(zip(free, v))
        assert dist_mod_pi(make(cset, o1, b), make(cset, o2, b)) == 2 * b * b * min(x, len(free) - x)
    print(f"même support : distance minimale (cases) = {best_same}, attendu 4b² = {4*b*b}")

    # 3) Supports différents : échange d'une paire C avec une paire libre, orientations choisies
    rng = random.Random(5)
    best_diff = None
    for _ in range(300):
        cs = set(rng.sample(dom, 6))
        p = rng.choice(sorted(cs))
        q = rng.choice(free_pairs(cs))
        cs2 = (cs - {p}) | {q}
        f1, f2 = free_pairs(cs), free_pairs(cs2)
        common = [x for x in dom if x not in cs and x not in cs2]
        o1 = {x: rng.randrange(2) for x in f1}
        o2 = {x: rng.randrange(2) for x in f2}
        for x in common:
            o2[x] = o1[x]
        # parité : ajuster q (dans f1) et p (dans f2)
        s_common = sum(o1[x] for x in common)
        o1[q] = s_common % 2
        o2[p] = s_common % 2
        if sum(o1.values()) % 2 or sum(o2.values()) % 2:
            continue
        d = dist_mod_pi(make(cs, o1, b), make(cs2, o2, b))
        best_diff = d if best_diff is None else min(best_diff, d)
    print(f"supports différents (tirages construits) : distance minimale observée = {best_diff}, borne 4b² = {4*b*b}")

    # 4) Capacité de correction
    d = 4 * b * b
    print(f"capacité de correction ⌊(d−1)/2⌋ = {(d - 1) // 2} erreurs de teinte")

    ok = best_same == 4 * b * b and best_diff is not None and best_diff >= 4 * b * b and classes >= 2 ** 24
    print("OK" if ok else "ÉCHEC")
    assert ok
    return {"ordre": n, "grilles_parite_paire": total, "formes_apres_pi": classes,
            "distance_minimale_meme_support_cases": best_same,
            "distance_minimale_supports_differents_cases": best_diff,
            "distance_attendue_4b2": 4 * b * b, "capacite_de_correction": (d - 1) // 2}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("b", nargs="?", type=int)
    parser.add_argument("--verifie", action="store_true")
    args = parser.parse_args()
    if args.b is not None and args.b < 1:
        parser.error("b doit être positif")
    recorded = {}
    for b in ((args.b,) if args.b else (3, 5)):
        recorded[f"b{b}"] = {"distance": verify_distance(b), "decodage": check_decode(b),
                             "hors_rayon": check_beyond_radius(b)}
    if args.b is None:
        # Une seule taille donnée en argument : rien n'est enregistré, pour ne pas
        # écraser l'enregistrement des deux tailles.
        finish("verify_order18_parite", recorded, ["--verifie"] if args.verifie else [])
    else:
        print(f"taille b = {args.b} seule : résultat non enregistré dans data/resultats-etablis.json")
