#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# © Anibal Edelberto Amiot — 4 déc. 2026
"""
distances_champs.py — distance de Hamming (sur les 144 cases, teintes nommées, sans translation) d'un champ unifié tiré uniformément à la grille la plus proche
des 512 grilles nommées (corpus de jeu-unifie-96.json).
Champ unifié de teinte fixe tau : g(x + (6, 6)) = pi(g(x)), pi échange les deux autres teintes, effectifs 48 / 48 / 48.
  - « support S » : le support des 48 cases de teinte fixe est celui des 512 grilles (fixed_support), tau = 1 ou 2 (les deux teintes fixes du corpus) ; les 48 paires
    {x, x + (6, 6)} restantes sont orientées indépendamment et uniformément (2^48 champs).
  - « support aléatoire » : 24 des 72 paires sont choisies uniformément comme paires de teinte fixe (tau tirée uniformément parmi 1 et 2), les 48 autres orientées
    uniformément.
Graine 359 (numpy.random.default_rng), 10^5 champs par cas. Usage : python3 distances_champs.py [dossier du corpus] [n]
"""
import sys, itertools
import numpy as np
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def corpus(dossier):
    import json
    x = json.load(open(dossier + '/upload/jeu-unifie-96.json')); lev = np.array(x['layer_of']); full = {}
    for p in x['plaques']:
        k = p['famille'], p['couche']; a = full.setdefault(k, np.full((12, 12), -1, dtype=int))
        for j, col in enumerate(x['colors']):
            for r, c in p[col + '_positions']: a[r, c] = j
    G = {}
    for fam in sorted({k[0] for k in full}):
        for ca, cb in [('YANG', 'YANG-MUT'), ('YIN', 'YIN-MUT')]:
            a, b = full[fam, ca], full[fam, cb]
            for bits in itertools.product([0, 1], repeat=6):
                g = np.where(np.array(bits)[lev - 1], b, a); G[g.astype('uint8').tobytes()] = g
    return np.array(list(G.values())).reshape(len(G), 144)

def support_S(C):
    sups = set()
    for g in C:
        h = np.roll(g.reshape(12, 12), (6, 6), (0, 1)).flatten()
        p = [q for q in itertools.permutations(range(3)) if np.array_equal(np.array(q)[g], h)][0]
        t = [j for j in range(3) if p[j] == j][0]
        sups.add(tuple((g == t).astype(int)))
    assert len(sups) == 1
    return np.array(sups.pop(), dtype=bool)

def sigma_index():
    idx = np.arange(144).reshape(12, 12)
    return np.roll(idx, (-6, -6), (0, 1)).flatten()   # indice de x + (6, 6)

def tirer(rng, n, S, tau, aleatoire):
    sg = sigma_index()
    m1, m2 = [j for j in range(3) if j != tau][:2]
    reps = np.array([i for i in range(144) if i < sg[i]])        # un représentant par paire (72)
    out = np.empty((n, 144), dtype=np.int8)
    for i in range(n):
        if aleatoire:
            t = rng.integers(1, 3); mob = [j for j in range(3) if j != t]
            fixes = np.zeros(72, dtype=bool); fixes[rng.choice(72, 24, replace=False)] = True
        else:
            t = tau; mob = [m1, m2]
            fixes = S[reps]
        o = rng.integers(0, 2, 72)
        g = np.empty(144, dtype=np.int8)
        for k, r in enumerate(reps):
            if fixes[k]: g[r] = t; g[sg[r]] = t
            else: g[r] = mob[o[k]]; g[sg[r]] = mob[1 - o[k]]
        out[i] = g
    return out

def distance_min(X, C, bloc=5000):
    Cu = np.eye(3, dtype=np.float32)[C].reshape(len(C), 432)
    d = np.empty(len(X), dtype=np.int16)
    for i in range(0, len(X), bloc):
        Xu = np.eye(3, dtype=np.float32)[X[i:i + bloc]].reshape(-1, 432)
        d[i:i + bloc] = 144 - np.rint((Xu @ Cu.T).max(axis=1)).astype(np.int16)
    return d

def resume(nom, d):
    h = np.bincount(d, minlength=145)
    print(f'{nom} : n = {len(d)}, min {d.min()}, médiane {int(np.median(d))}, max {d.max()}')
    print('  histogramme (distance : effectif) : ' + ' '.join(f'{k}:{v}' for k, v in enumerate(h) if v))

if __name__ == '__main__':
    dossier = sys.argv[1] if len(sys.argv) > 1 else '../../article-v0.16/dossier-v0.14'
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 100000
    C = corpus(dossier); S = support_S(C)
    print(f'corpus : {len(C)} grilles ; support S : {int(S.sum())} cases ; graine 359 ; {n} champs par cas')
    rng = np.random.default_rng(359)
    for tau in (1, 2):
        resume(f'support S, teinte fixe {tau}', distance_min(tirer(rng, n, S, tau, False), C))
    resume('support aléatoire (teinte fixe 1 ou 2)', distance_min(tirer(rng, n, S, 1, True), C))
