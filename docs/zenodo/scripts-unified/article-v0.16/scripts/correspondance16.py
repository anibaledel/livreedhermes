# Correspondance des 16 représentants historiques avec la grammaire (famille D* = YANG-MUT, A = état YANG, B = état YANG-MUT).
# Renommage des teintes (G,J,X) -> images du tableau de l'article. Auteur : Anibal Edelberto Amiot. AGPL-3.0-only.
# Réécrit à sa demande le 3 déc. 2026 ; l'IA n'est ni auteur ni co-auteur.
import json, itertools
from common import *
x = json.load(open(os.path.join(D, 'jeu-unifie-96.json'))); lev = np.array(x['layer_of']); full = {}
for p in x['plaques']:
    a = full.setdefault((p['famille'], p['couche']), np.full((12, 12), -1, dtype=int))
    for j, col in enumerate(x['colors']):
        for r, c in p[col + '_positions']: a[r, c] = j
A, B = full['YANG-MUT', 'YANG'], full['YANG-MUT', 'YANG-MUT']
code = {'V': 0, 'M': 1, 'O': 2}
TABLE = [(0,15,'VOM'),(14,15,'OVM'),(32,29,'VOM'),(46,29,'OVM'),(64,3,'MOV'),(78,3,'OMV'),(96,17,'MOV'),(110,17,'OMV'),
         (128,26,'OMV'),(142,26,'MOV'),(160,22,'OMV'),(174,22,'MOV'),(192,4,'OMV'),(206,4,'MOV'),(224,8,'OMV'),(238,8,'MOV')]
def phi(n):  # bit i = 1 (poids 2^(i-1)) : image A au niveau i, sinon B
    bits = np.array([(n >> i) & 1 for i in range(6)])
    return np.where(bits[lev - 1] == 1, A, B)
S = sources(); ok = 0; found = {}
for sid, n, ren in TABLE:
    g = merge(fold(S[sid]))  # G=0, J=1, X=2
    h = np.array([code[c] for c in ren])[g]
    hits = [m for m in range(64) if np.array_equal(h, phi(m))]
    found[sid] = hits
    print(f'source {sid:3d} mot annoncé {n:2d} renommage {ren} -> mots trouvés {hits}'); ok += (n in hits)
print(ok, '/ 16 conformes au tableau')
