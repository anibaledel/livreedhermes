# Source 2 : équilibre 48/48/48 sans symétrie colorée de demi-décalage (article v0.16, §6).
# Auteur : Anibal Edelberto Amiot. AGPL-3.0-only. Réécrit à sa demande le 3 déc. 2026 ; l'IA n'est ni auteur ni co-auteur.
from common import *
S = sources()[2]; g = merge(fold(S)); names = 'VOM'  # G->V, J->O, X->M
print('comptes', [(g == k).sum() for k in range(3)])
p, q = (0, 1), (2, 2)
h = sigma(g)
print('g(p)', names[g[p]], 'g(sigma p)', names[h[p]], '| g(q)', names[g[q]], 'g(sigma q)', names[h[q]])
assert g[p] == g[q] and h[p] != h[q]
print('permutations compatibles (sur 6) :', len(perm_between(g, h)))
assert not perm_between(g, h); print('OK : aucun témoin global')
