#!/usr/bin/env python3
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
# AGPL v3 / licence commerciale sur demande : voir LICENSE
"""
generate_galerie_bicolore_up.py — écrit data/galerie-bicolore-up-images.json, la liste des images de la galerie bicolore UP (ordre 6 : 12 classes d'isométrie et 24 classes de translation avec leurs 8 références historiques ; ordre 12 : 314 classes, 22 historiques puis 292 extérieures), lue par scripts/build-galerie-bicolore-up.js.

Auteur des travaux : Anibal Edelberto Amiot, 9 décembre 2026 (paquets 400, 408 et 409).

Lit assets/galerie-bicolore-up/ (les images du paquet 409, tricolores et bicolores) et data/classes-motifs-v0.12.json (les 314 classes d'ordre 12).
Le pic dominant de chaque classe d'ordre 12 est CALCULÉ comme dans spectres/spectres_314.py du paquet 409 (spectre périodique à trois indicateurs,
pic le plus haut hors fréquence nulle, ramené à min(i, 12 − i) sur chaque axe, trié) ; rien n'est inventé : la sortie porte les comptes
(171 classes extérieures à pic (4,4), d'après le paquet) et le script échoue s'ils diffèrent. Dépend de numpy.

Usage : python3 tools/generate_galerie_bicolore_up.py             écrit le fichier
        python3 tools/generate_galerie_bicolore_up.py --verifie   échoue si le fichier en place diffère
"""
import collections, json, os, re, sys

import numpy as np

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = 'assets/galerie-bicolore-up'
SORTIE = 'data/galerie-bicolore-up-images.json'


def spec(g):
    P = sum(np.abs(np.fft.fft2((g == t).astype(float))) ** 2 for t in range(3))
    P[0, 0] = 0
    return P


def pic(P):
    return tuple(sorted(int(min(i, 12 - i)) for i in np.unravel_index(np.argmax(P), P.shape)))


def produire():
    existe = lambda p: os.path.exists(os.path.join(R, p))
    sections = []
    for cle, dossier, nh, nn in (('ordre6-isometries-12', 'ordre6-isometries-12', 8, 12), ('ordre6-translations-24', 'ordre6-translations-24', 8, 24)):
        items = []
        for origine, n in (('H', nh), ('N', nn)):
            nom = 'historique' if origine == 'H' else 'nouvelle'
            for k in range(1, n + 1):
                num = f'{k:02d}'
                tri, bi, svg = (f'{A}/{dossier}/tricolore-{nom}-{num}.png', f'{A}/{dossier}/bicolore-{nom}-{num}.png', f'{A}/{dossier}/bicolore-{nom}-{num}.svg')
                for p in (tri, bi, svg):
                    if not existe(p):
                        sys.exit(f'image absente : {p}')
                items.append({'id': f'{origine}{k}', 'origine': origine, 'numero': k, 'tricolore': tri, 'bicolore': bi, 'svg': svg})
        sections.append({'id': cle, 'classes': items})
    d = json.load(open(os.path.join(R, 'data/classes-motifs-v0.12.json'), encoding='utf-8'))['classes']
    items, comptes = [], collections.Counter()
    for c in d:
        g = np.frombuffer(bytes.fromhex(c['canonical_hex']), np.uint8).reshape(12, 12)
        p = pic(spec(g))
        h = bool(c['historical'])
        nom = 'historique' if h else 'exterieure'
        num = f"{c['id']:03d}"
        tri, bi = f'{A}/ordre12-314/tricolore-{nom}-{num}.png', f'{A}/ordre12-314/bicolore-{nom}-{num}.png'
        for q in (tri, bi):
            if not existe(q):
                sys.exit(f'image absente : {q}')
        comptes[('H' if h else 'N', p)] += 1
        items.append({'id': c['id'], 'origine': 'H' if h else 'N', 'pic': list(p), 'tricolore': tri, 'bicolore': bi})
    items.sort(key=lambda x: (x['origine'] != 'H', x['id']))  # les 22 historiques d'abord, puis les 292 extérieures
    n_h = sum(1 for x in items if x['origine'] == 'H')
    ext44 = comptes[('N', (4, 4))]
    if (len(items), n_h, ext44) != (314, 22, 171):
        sys.exit(f'ÉCART : {len(items)} classes dont {n_h} historiques et {ext44} extérieures à pic (4,4) ; le paquet dit 314, 22 et 171')
    sections.append({'id': 'ordre12-314', 'classes': items})
    return {
        '_doc': "La liste des images de la galerie bicolore UP. Engendrée par tools/generate_galerie_bicolore_up.py ; ne pas éditer ici.",
        'auteur': 'Anibal Edelberto Amiot', 'date_travaux': '2026-12-09',
        'comptes_ordre12': {'classes': 314, 'historiques': 22, 'exterieures': 292, 'exterieures_pic_4_4': ext44,
                            'pics_exterieurs': {f'{a},{b}': n for (o, (a, b)), n in sorted(comptes.items()) if o == 'N'}},
        'sections': sections,
    }


if __name__ == '__main__':
    voulu = json.dumps(produire(), ensure_ascii=False, indent=1) + '\n'
    chemin = os.path.join(R, SORTIE)
    if '--verifie' in sys.argv:
        if not os.path.exists(chemin) or open(chemin, encoding='utf-8').read() != voulu:
            sys.exit(f'ÉCART {SORTIE} diffère de ce que produit le script')
        print(f'OK    {SORTIE} conforme')
    else:
        open(chemin, 'w', encoding='utf-8').write(voulu)
        print(f'écrit {SORTIE}')
