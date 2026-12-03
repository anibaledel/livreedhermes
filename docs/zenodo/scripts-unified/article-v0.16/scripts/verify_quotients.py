# 256 classes sous sigma, 128 sous renommage, 128 classes de 4 sous Gamma (8 symétries du carré x sigma x S3) sur les 512 grilles.
# Auteur : Anibal Edelberto Amiot. AGPL-3.0-only. Réécrit à sa demande le 3 déc. 2026 ; l'IA n'est ni auteur ni co-auteur.
import json, itertools
import numpy as np
from common import *
x = json.load(open(os.path.join(D, 'jeu-unifie-96.json'))); lev = np.array(x['layer_of']); full = {}
for p in x['plaques']:
    a = full.setdefault((p['famille'], p['couche']), np.full((12, 12), -1, dtype=int))
    for j, col in enumerate(x['colors']):
        for r, c in p[col + '_positions']: a[r, c] = j
grids = set()
for fam in sorted({k[0] for k in full}):
    for ca, cb in [('YANG', 'YANG-MUT'), ('YIN', 'YIN-MUT')]:
        a, b = full[fam, ca], full[fam, cb]
        for bits in itertools.product([0, 1], repeat=6):
            grids.add(np.where(np.array(bits)[lev - 1], b, a).astype('uint8').tobytes())
G = [np.frombuffer(g, dtype='uint8').reshape(12, 12).astype(int) for g in grids]
print('grilles distinctes', len(G)); assert len(G) == 512
key = lambda g: g.astype('uint8').tobytes()
perms = [np.array(p) for p in itertools.permutations(range(3))]
sym = [lambda g, k=k, f=f: np.rot90(g[:, ::-1] if f else g, k) for k in range(4) for f in (0, 1)]
def classes(ops):
    seen, n = set(), 0
    for g in G:
        if key(g) in seen: continue
        n += 1; frontier = [g]; seen.add(key(g))
        while frontier:
            h = frontier.pop()
            for o in ops:
                k = o(h)
                if key(k) not in seen: seen.add(key(k)); frontier.append(k)
    return n
S = {key(g) for g in G}
print('classes sous sigma', classes([sigma]))
print('classes sous renommage', classes([lambda g, p=p: p[g] for p in perms]))
Gam = [sigma] + [lambda g, p=p: p[g] for p in perms] + sym
n = classes(Gam); print('classes sous Gamma', n)
sizes = {}
seen = {}
# taille des orbites de Gamma dans le corpus
rem = set(S); sz = []
while rem:
    g0 = np.frombuffer(next(iter(rem)), dtype='uint8').reshape(12, 12).astype(int)
    orb = {key(g0)}; fr = [g0]
    while fr:
        h = fr.pop()
        for o in Gam:
            k = o(h)
            if key(k) not in orb: orb.add(key(k)); fr.append(k)
    sz.append(len(orb & S)); rem -= orb
print('tailles des intersections', sorted(set(sz)), 'x', len(sz))
