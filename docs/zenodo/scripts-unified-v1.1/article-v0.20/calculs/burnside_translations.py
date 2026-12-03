#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# © Anibal Edelberto Amiot — 4 déc. 2026
"""
burnside_translations.py — nombre de champs unifiés de la classe générale, à translation près (formule de Burnside), et rang du corpus de 512 grilles.

Champ unifié d'ordre N : g : (Z/N)² -> {0, 1, 2} avec g(x + σ) = π(g(x)) pour σ = (N/2, N/2), π une transposition des teintes (la teinte fixe de π est
la teinte fixe du champ), et trois effectifs égaux (N²/3 chacun). Une translation t laisse g invariant si g(x + t) = g(x).
Points fixes de t : si σ est dans le groupe engendré par t, g(x) = π(g(x)) force la teinte fixe partout : effectifs impossibles, 0. Sinon les orbites de <t>
(de taille m) se rangent en P = N²/(2m) paires échangées par σ ; chaque paire est soit de teinte fixe (2m cases), soit orientée de deux façons (m cases de chacune
des deux autres teintes). Avec a paires de teinte fixe : 2m·a = N²/3, soit a = N²/(6m), et il reste P - a paires orientées : C(P, a) · 2^(P-a) points fixes.
Burnside : classes = (1/N²) · somme des points fixes sur les N² translations. Calcul exact en entiers (Python), pour UNE teinte fixe ; le total sur les trois
transpositions est le triple.
Usage : python3 burnside_translations.py [dossier du corpus]   (défaut : ../../article-v0.16/dossier-v0.14)
"""
import sys, itertools, math
from fractions import Fraction
import numpy as np

def points_fixes(N, t):
    a, b = t
    s = (N // 2, N // 2)
    # ordre de t et appartenance de σ à <t>
    m = 1
    x = (a % N, b % N)
    mult = {(0, 0): 0}
    cur = (0, 0)
    k = 0
    while True:
        k += 1
        cur = ((cur[0] + a) % N, (cur[1] + b) % N)
        mult[cur] = k
        if cur == (0, 0):
            m = k
            break
    if s in mult:
        return m, 0
    n2 = N * N
    if n2 % (6 * m):
        return m, 0
    P = n2 // (2 * m)
    A = n2 // (6 * m)
    return m, math.comb(P, A) * 2 ** (P - A)

def burnside(N):
    tot = 0
    par_ordre = {}
    for a in range(N):
        for b in range(N):
            m, f = points_fixes(N, (a, b))
            tot += f
            par_ordre.setdefault(m, [0, 0])
            par_ordre[m][0] += 1
            par_ordre[m][1] += f
    assert tot % (N * N) == 0
    return tot // (N * N), par_ordre, points_fixes(N, (0, 0))[1]

def classes_du_corpus(dossier):
    sys.path.insert(0, dossier)
    import json
    x = json.load(open(dossier + '/upload/jeu-unifie-96.json')); lev = np.array(x['layer_of']); full = {}
    for p in x['plaques']:
        k = p['famille'], p['couche']; a = full.setdefault(k, np.full((12, 12), -1, dtype=int))
        for j, col in enumerate(x['colors']):
            for r, c in p[col + '_positions']: a[r, c] = j
    grilles = {}
    for fam in sorted({k[0] for k in full}):
        for ca, cb in [('YANG', 'YANG-MUT'), ('YIN', 'YIN-MUT')]:
            a, b = full[fam, ca], full[fam, cb]
            for bits in itertools.product([0, 1], repeat=6):
                g = np.where(np.array(bits)[lev - 1], b, a); grilles[g.astype('uint8').tobytes()] = g
    def canon(g):
        return min(np.roll(g, (i, j), (0, 1)).astype('uint8').tobytes() for i in range(12) for j in range(12))
    cl = {}
    for g in grilles.values():
        h = np.roll(g, (6, 6), (0, 1))
        p = [q for q in itertools.permutations(range(3)) if np.array_equal(np.array(q)[g], h)][0]
        t = [j for j in range(3) if p[j] == j][0]
        cl.setdefault(t, set()).add(canon(g))
    return len(grilles), {t: len(v) for t, v in cl.items()}, len(set().union(*cl.values()))

if __name__ == '__main__':
    dossier = sys.argv[1] if len(sys.argv) > 1 else '../../article-v0.16/dossier-v0.14'
    for N in (6, 12):
        c, par, p0 = burnside(N)
        print(f'N={N} : champs unifiés pour une teinte fixe (identité fixe tout) : {p0}')
        for m in sorted(par):
            print(f'  translations d\'ordre {m} : {par[m][0]} translations, {par[m][1]} points fixes au total')
        print(f'N={N} : classes à translation près, pour une teinte fixe : {c}')
        print(f'N={N} : classes à translation près, trois teintes fixes (triple) : {3 * c}')
    n, par_teinte, total = classes_du_corpus(dossier)
    print(f'corpus : {n} grilles distinctes ; classes de translation occupées par teinte fixe : {par_teinte} ; au total {total}')
    c12 = burnside(12)[0]
    print(f'rang du corpus : {total} classes occupées sur {3 * c12} (trois teintes fixes) ; {total} sur {2 * c12} si l\'on ne garde que les deux teintes fixes du corpus')
