# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Anibal Edelberto Amiot
# Date des travaux : 3 décembre 2026
# Assemblages par pliage des 256 sources : 64 classes à quatre phases, 64 sources à couverture antipodale monochrome,
# 16 classes sélectionnées, unification vérifiée. VERSION SUR DONNÉES (sans lecture de l'image de la planche 47).
# Auteur : Anibal Edelberto Amiot. AGPL-3.0-only. Réécrit à sa demande le 3 déc. 2026 ; l'IA n'est ni auteur ni co-auteur.
from common import *
S = sources(); T = [fold(s) for s in S]
key = lambda a: a.tobytes()
assert len({key(t) for t in T}) == 256
phases = lambda t: [np.roll(t, (i, j), (0, 1)) for i in (0, 6) for j in (0, 6)]
cls = {}
for k, t in enumerate(T): cls.setdefault(min(key(p) for p in phases(t)), []).append(k)
print('classes à quatre phases', len(cls), 'tailles', sorted({len(v) for v in cls.values()}))
def cover(s): return {s[i, i] for i in range(6)} | {s[i, 5 - i] for i in range(6)}
mono = [k for k in range(256) if len(cover(S[k])) == 1]
print('sources à couverture monochrome', len(mono))
uni = [k for k in range(256) if len(perm_between(merge(T[k]), sigma(merge(T[k])))) == 1 and
       all((merge(T[k]) == v).sum() == 48 for v in range(3)) and
       sum(perm_between(merge(T[k]), sigma(merge(T[k])))[0][v] == v for v in range(3)) == 1]
print('assemblages unifiés (équilibre 48 + transposition)', len(uni))
assert set(uni) == set(mono), 'la proposition 5.2 est contredite sur les données'
sel = {min(key(p) for p in phases(T[k])) for k in mono}
print('classes sélectionnées', len(sel)); assert len(sel) == 16
print('OK : unifié <=> couverture monochrome sur les 256 sources')
