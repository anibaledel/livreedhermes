#!/usr/bin/env python3
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
# AGPL v3 / licence commerciale sur demande : voir LICENSE
"""
generate_galerie_1056.py — écrit data/galerie-1056-images.json, la liste des 1 056 motifs de la construction centrée
(seize échiquiers de 64 + 32 classes réservées, révision « Two Geomantic Phases » du manuscrit JMA 265236627,
23 décembre 2026), lue par scripts/build-galerie-1056-tri.js et scripts/build-galerie-1056-bi.js.

Lit data/up1056-centre.json (les 1 056 motifs, copie non modifiée de up1056_centred.json du paquet de reproduction
JMA 265236627 — schema_version 2.0-centred) et assets/galerie-1056/{tri,bi,thumb-tri,thumb-bi}/ (les images, copiées
telles quelles depuis ce même paquet, rendues par son render_1056_gallery.py). N'invente aucune donnée : échoue si une
image attendue manque.

Auteur des travaux : Anibal Edelberto Amiot, 23 décembre 2026.

Usage : python3 tools/generate_galerie_1056.py             écrit data/galerie-1056-images.json
        python3 tools/generate_galerie_1056.py --verifie   échoue si le fichier en place diffère
"""
import json, os, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = 'data/up1056-centre.json'
A = 'assets/galerie-1056'
SORTIE = 'data/galerie-1056-images.json'


def produire():
    d = json.load(open(os.path.join(R, SOURCE), encoding='utf-8'))
    motifs = d['motifs']
    if len(motifs) != 1056:
        sys.exit(f"attendu 1056 motifs, trouvé {len(motifs)}")

    boards = {}
    reservees = []
    for m in motifs:
        tri = f"{A}/tri/{m['id']}.svg"
        bi = f"{A}/bi/{m['id']}.svg"
        tv = f"{A}/thumb-tri/{m['id']}.png"
        bv = f"{A}/thumb-bi/{m['id']}.png"
        for p in (tri, bi, tv, bv):
            if not os.path.exists(os.path.join(R, p)):
                sys.exit(f"image absente : {p}")
        item = {
            'id': m['id'], 'board': m['board'], 'position': m['position'],
            'binary_weight': m['binary_weight'], 'hexagram_bits': m['hexagram_bits'], 'king_wen': m['king_wen'],
            'tricolore_svg': tri, 'bicolore_svg': bi, 'tricolore_vignette': tv, 'bicolore_vignette': bv,
        }
        if m['board'] is None:
            reservees.append(item)
        else:
            boards.setdefault(m['board'], []).append(item)

    for b, classes in boards.items():
        if len(classes) != 64:
            sys.exit(f"échiquier {b} : attendu 64 classes, trouvé {len(classes)}")
    if len(reservees) != 32:
        sys.exit(f"classes réservées : attendu 32, trouvé {len(reservees)}")

    sections = []
    for b in sorted(boards):
        classes = sorted(boards[b], key=lambda c: c['position'])
        sections.append({'id': f'board-{b:02d}', 'numero': b, 'classes': classes})
    sections.append({'id': 'reservees', 'numero': None, 'classes': sorted(reservees, key=lambda c: c['position'])})

    out = {
        '_doc': "La liste des images de la galerie du corpus de 1 056 (construction centrée). Engendrée par tools/generate_galerie_1056.py depuis data/up1056-centre.json ; ne pas éditer ici.",
        'auteur': 'Anibal Edelberto Amiot',
        'date_travaux': '2026-12-23',
        'comptes': {'motifs': 1056, 'echiquiers': 16, 'par_echiquier': 64, 'reservees': 32},
        'palettes': {'tricolore': d['tricolour_palette'], 'bicolore': d['bicolour_palette']},
        'sections': sections,
    }
    return out


def main():
    verifie = '--verifie' in sys.argv[1:]
    out = produire()
    s = json.dumps(out, ensure_ascii=False, indent=1) + '\n'
    cible = os.path.join(R, SORTIE)
    if verifie:
        avant = open(cible, encoding='utf-8').read() if os.path.exists(cible) else None
        if avant != s:
            sys.exit(f"PÉRIMÉ {SORTIE}")
        print(f"OK    {SORTIE} conforme à {SOURCE}")
        return
    open(cible, 'w', encoding='utf-8').write(s)
    print(f"ÉCRIT {SORTIE} : {len(out['sections'])} sections (16 échiquiers + réservées).")


if __name__ == '__main__':
    main()
