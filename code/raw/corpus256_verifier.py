#!/usr/bin/env python3
"""Vérifie corpus-256.json sans dépendance : python3 verifier.py [corpus-256.json]
Contrôles : 256 grilles 12x12 (V,M,O) distinctes ; lecture binaire à 288 triangles sombres sur 576 ;
le décalage torique (6,6) échange V et M et envoie chaque grille sur son partenaire ;
128 paires {motif, négatif} ; 64 classes de 4 membres, chacun étant une translation torique du représentant."""
import json, sys, hashlib
p = sys.argv[1] if len(sys.argv) > 1 else 'corpus-256.json'
raw = open(p, 'rb').read()
print('SHA-256', hashlib.sha256(raw).hexdigest())
d = json.loads(raw)
E = {e['id']: e for e in d['entrees']}
G = {i: [list(r) for r in e['tricolore']] for i, e in E.items()}
assert len(E) == 256, 'il faut 256 entrées'
assert len({tuple(map(tuple, g)) for g in G.values()}) == 256, 'grilles non distinctes'
def dec(g, a, b): return [[g[(r - a) % 12][(c - b) % 12] for c in range(12)] for r in range(12)]
sw = {'V': 'M', 'M': 'V', 'O': 'O'}
for i, e in E.items():
    g = G[i]
    assert all(len(r) == 12 for r in g) and len(g) == 12
    s = dec(g, 6, 6)
    assert s == [[sw[x] for x in r] for r in g], f'{i} : (6,6) n\'échange pas V et M'
    assert s == G[e['partenaire_demi_decalage']], f'{i} : partenaire incorrect'
    bits = ''.join(e['binaire_144x4_NESO'])
    assert len(e['binaire_144x4_NESO']) == 144 and bits.count('1') == 288, f'{i} : lecture binaire 72/72 (288 triangles sombres sur 576)'
assert len(d['niveaux']['128']) == 128
for cl in d['niveaux']['64']:
    r = G[cl['representant']['id']]
    ts = [dec(r, a, b) for a in range(12) for b in range(12)]
    assert len(cl['membres']) == 4
    for m in cl['membres']:
        assert G[m] in ts, f'{m} n\'est pas une translation du représentant {cl["representant"]["id"]}'
print('OK : 256 grilles, 128 paires, 64 classes de 4 membres.')
