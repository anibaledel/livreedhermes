#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# © Anibal Edelberto Amiot — 4 déc. 2026
"""
quatre_miroirs.py — nombre exact de champs unifiés (teinte fixe de support S, transposition imposée, sur les 2^48 champs) invariants, teintes nommées, par les
miroirs H, V, D, A, seuls, par sous-ensembles et ensemble ; comparaison avec les grilles à quatre miroirs des 512 grilles nommées.
Miroirs (cartes de enum4.py du dépôt Chladni v2.16, supplement-quatre-axes/verification/rb) pour le paramètre a (a = 11 : entre les cases ; a = 0 : centres de cases) :
  H : (r, c) -> (r, a - c)    V : (r, c) -> (a - r, c)    D : (r, c) -> (c, r)    A : (r, c) -> (a - c, a - r)     (indices modulo 12)
Un champ invariant par un miroir m vérifie g(m x) = g(x) (teintes nommées, pas d'échange). Avec g(x + (6, 6)) = pi(g(x)), les cases hors de S forment des classes
reliées par les miroirs (parité 0) et par σ (parité 1, échange des deux teintes mobiles) : une composante cohérente (sans cycle impair) admet exactement 2 colorations,
une composante incohérente 0. Les cases de S doivent rester dans S sous chaque miroir (sinon aucun champ). Compte = 2^(composantes) ou 0.
Usage : python3 quatre_miroirs.py [dossier du corpus]
"""
import sys, itertools
import numpy as np
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from distances_champs import corpus, support_S

def miroirs(a):
    return {'H': lambda r, c: (r, (a - c) % 12), 'V': lambda r, c: ((a - r) % 12, c),
            'D': lambda r, c: (c, r), 'A': lambda r, c: ((a - c) % 12, (a - r) % 12)}

def compte(S, a, noms):
    M = miroirs(a)
    Sg = S.reshape(12, 12)
    for n in noms:
        for r in range(12):
            for c in range(12):
                rr, cc = M[n](r, c)
                if Sg[r, c] != Sg[rr, cc]: return 0, 'S non invariant'
    hors = [(r, c) for r in range(12) for c in range(12) if not Sg[r, c]]
    idx = {p: i for i, p in enumerate(hors)}
    par = list(range(len(hors))); pr = [0] * len(hors)
    def find(x):
        if par[x] == x: return x, 0
        r, p = find(par[x]); par[x] = r; pr[x] ^= p; return r, pr[x]
    comp_ok = True
    def union(x, y, w):
        nonlocal comp_ok
        rx, px = find(x); ry, py = find(y)
        if rx == ry:
            if px ^ py != w: comp_ok = False
        else:
            par[rx] = ry; pr[rx] = px ^ py ^ w
    for (r, c), i in idx.items():
        union(i, idx[((r + 6) % 12, (c + 6) % 12)], 1)
        for n in noms:
            union(i, idx[M[n](r, c)], 0)
    if not comp_ok: return 0, 'composante incohérente'
    k = len({find(i)[0] for i in range(len(hors))})
    return 2 ** k, f'{k} composantes'

def invariants_corpus(C, a, noms):
    M = miroirs(a); n = 0
    for g in C:
        G = g.reshape(12, 12)
        if all(all(G[M[m](r, c)] == G[r, c] for r in range(12) for c in range(12)) for m in noms): n += 1
    return n

if __name__ == '__main__':
    dossier = sys.argv[1] if len(sys.argv) > 1 else '../../article-v0.16/dossier-v0.14'
    C = corpus(dossier); S = support_S(C)
    print(f'support S : {int(S.sum())} cases ; champs unifiés de support S et de teinte fixe donnée : 2^48 = {2**48}')
    for a, nom in ((11, 'entre les cases (a = 11)'), (0, 'centres de cases (a = 0)')):
        print(f'--- miroirs {nom}')
        for k in range(1, 5):
            for noms in itertools.combinations('HVDA', k):
                v, why = compte(S, a, noms)
                print(f'  {"+".join(noms):8s} champs invariants : {v}  ({why})  ; grilles du corpus invariantes : {invariants_corpus(C, a, noms)} sur {len(C)}')
