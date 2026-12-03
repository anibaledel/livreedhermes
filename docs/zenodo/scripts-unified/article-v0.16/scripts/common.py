# Auteur : Anibal Edelberto Amiot (règle et travaux du 3 déc. 2026). Licence AGPL-3.0-only.
# Réécrit à la demande de l'auteur le 3 déc. 2026 ; l'IA n'est ni auteur ni co-auteur.
import json, os, itertools
import numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
def sources():
    r = json.load(open(os.path.join(D, 'referent_256_v3.json')))
    out = []
    for f in r['forms']:
        a = np.full((6, 6), '', dtype='<U1')
        for lab, key in (('B', 'bleu_positions'), ('R', 'rouge_positions'), ('G', 'vert_positions'), ('J', 'jaune_positions')):
            for i, j in f[key]:
                assert a[i, j] == ''; a[i, j] = lab
        assert (a != '').all(); out.append(a)
    return out
def fold(S):
    f = lambda r: r if r < 6 else 11 - r
    return np.array([[S[f(r), f(c)] for c in range(12)] for r in range(12)])
def merge(T):  # B,R -> X ; G, J inchangés ; codes G=0, J=1, X=2
    return np.vectorize({'G': 0, 'J': 1, 'B': 2, 'R': 2}.get)(T)
def sigma(g): return np.roll(g, (6, 6), (0, 1))
def perm_between(g, h):
    return [p for p in itertools.permutations(range(3)) if np.array_equal(np.array(p)[g], h)]
