#!/usr/bin/env python3
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
# AGPL v3 / licence commerciale sur demande : voir LICENSE
"""
check_bicolore_up.py — rejoue verifier.py du dossier bicolore-UP (livraison 397) sur les 64 champs unifiés normalisés : la règle bicolore UP donne, pour chaque champ, un négatif exact par le décalage (6,6) et 288 triangles de chaque couleur.

Auteur des travaux : Anibal Edelberto Amiot, 9 décembre 2026.

Contrôles : l'empreinte de data/champs-UP-normalises.json est celle du fichier livré (dossier 397) ; 64 champs, 16 historiques et 48
nouveaux, chacun 12 × 12 en teintes 0, 1, 2 ; pour chaque champ, tools/bicolore_up.verifier donne
(négatif exact, 288, 288) ; data/gamme_bicolore_up.json est ce que produit la règle. La ligne imprimée est celle de verifier.py.
Il ÉCHOUE, il ne corrige pas : l'écart est l'information.

Usage : python3 tools/check_bicolore_up.py          contrôle
        python3 tools/check_bicolore_up.py --essai  fausse un champ et montre que le contrôle le refuse
"""
import copy, hashlib, json, os, subprocess, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, 'tools'))
import bicolore_up

SHA256_DOSSIER_397 = '4d787f94bfbcfb314a949838d793fca5aae44bef22dcc4e3415c8853b2480fa6'
CHAMPS = os.path.join(R, 'data', 'champs-UP-normalises.json')


def ecarts_des_champs(champs):
    e = []
    if len(champs) != 64:
        e.append(f'{len(champs)} champs au lieu de 64')
    n_hist = sum(1 for c in champs if c.get('origine') == 'historique')
    if (n_hist, len(champs) - n_hist) != (16, 48):
        e.append(f'{n_hist} historiques et {len(champs) - n_hist} nouveaux au lieu de 16 et 48')
    for k, c in enumerate(champs):
        f = c['champ']
        if len(f) != 12 or any(len(l) != 12 for l in f) or any(v not in (0, 1, 2) for l in f for v in l):
            e.append(f'champ {k} : pas un champ 12 × 12 en teintes 0, 1, 2')
            continue
        r = bicolore_up.verifier(f)
        if r != (True, 288, 288):
            e.append(f'champ {k} : verifier = {r} au lieu de (True, 288, 288) : négatif exact par le décalage (6,6) et 288 triangles de chaque couleur')
    return e


if '--essai' in sys.argv:
    d = json.load(open(CHAMPS, encoding='utf-8'))
    faux = copy.deepcopy(d['champs'])
    i, j = next((i, j) for i in range(12) for j in range(12) if faux[0]['champ'][i][j] == 1)
    faux[0]['champ'][i][j] = 2          # une case de teinte 1 passe à 2 : plus de négatif exact ni de 288/288
    if not ecarts_des_champs(faux):
        sys.exit("ÉCHEC --essai : un champ faussé n'est pas refusé.")
    print('OK    --essai : un champ faussé est refusé.')
    sys.exit(0)

ecarts = []
brut = open(CHAMPS, 'rb').read()
if hashlib.sha256(brut).hexdigest() != SHA256_DOSSIER_397:
    ecarts.append('data/champs-UP-normalises.json : empreinte différente de celle du fichier livré (dossier 397)')
d = json.loads(brut.decode('utf-8'))
ecarts += ecarts_des_champs(d['champs'])
g = subprocess.run([sys.executable, '-I', os.path.join(R, 'tools', 'generate_gamme_bicolore_up.py'), '--verifie'], capture_output=True, text=True)
if g.returncode:
    ecarts.append((g.stderr or g.stdout).strip())
for x in ecarts:
    print('ÉCART ' + x, file=sys.stderr)
if ecarts:
    sys.exit(1)
print(len(d['champs']), 'champs ; tous : négatif exact et 288/288')
