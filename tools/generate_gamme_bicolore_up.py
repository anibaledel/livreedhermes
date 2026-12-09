#!/usr/bin/env python3
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
# AGPL v3 / licence commerciale sur demande : voir LICENSE
"""
generate_gamme_bicolore_up.py — écrit data/gamme_bicolore_up.json, la gamme bicolore des 64 champs unifiés normalisés (16 historiques, 48 nouveaux), par la règle bicolore UP de tools/bicolore_up.py.

Auteur des travaux : Anibal Edelberto Amiot, 9 décembre 2026 (dossier bicolore-UP, livraison 397).

Lit data/champs-UP-normalises.json (copie exacte du fichier du dossier 397) ; pour chaque champ, la case jaune est coupée
en quatre triangles et le motif bicolore est écrit en 576 caractères (voir tools/bicolore_up.py pour le format).
Le fichier produit ne porte que ce que la règle calcule : aucun nom de gamme n'est inventé, chaque motif garde l'identifiant
et les classes (translations et renommage, isométries) du champ dont il vient.

Usage : python3 tools/generate_gamme_bicolore_up.py             écrit data/gamme_bicolore_up.json
        python3 tools/generate_gamme_bicolore_up.py --verifie   échoue si le fichier en place diffère de ce que produit la règle
"""
import hashlib, json, os, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, 'tools'))
import bicolore_up

SOURCE = 'data/champs-UP-normalises.json'
SORTIE = 'data/gamme_bicolore_up.json'


def produire():
    brut = open(os.path.join(R, SOURCE), 'rb').read()
    d = json.loads(brut.decode('utf-8'))
    motifs = []
    for c in d['champs']:
        negatif, clair, sombre = bicolore_up.verifier(c['champ'])
        entree = {k: v for k, v in c.items() if k != 'champ'}
        entree.update({'negatif_exact_6_6': negatif, 'triangles_teinte_1': clair, 'triangles_teinte_2': sombre, 'motif': bicolore_up.motif(c['champ'])})
        motifs.append(entree)
    return {
        '_doc': "La gamme bicolore des 64 champs unifiés normalisés, par la règle bicolore UP (case jaune coupée en quatre triangles, chacun prenant la couleur de la première case non jaune rencontrée dans sa direction). Engendré par tools/generate_gamme_bicolore_up.py depuis data/champs-UP-normalises.json ; ne pas éditer ici. Format du motif : voir tools/bicolore_up.py.",
        'auteur': 'Anibal Edelberto Amiot',
        'date_travaux': '2026-12-09',
        'source': SOURCE,
        'sha256_source': hashlib.sha256(brut).hexdigest(),
        'regle': 'tools/bicolore_up.py',
        'format_motif': '576 caractères : 12 × 12 cases, ligne par ligne, quatre triangles par case dans l’ordre N, E, S, O ; 1 ou 2 = teinte',
        'motifs': motifs,
    }


if __name__ == '__main__':
    voulu = json.dumps(produire(), ensure_ascii=False, indent=1) + '\n'
    chemin = os.path.join(R, SORTIE)
    if '--verifie' in sys.argv:
        en_place = open(chemin, encoding='utf-8').read() if os.path.exists(chemin) else None
        if en_place != voulu:
            sys.exit(f'ÉCART {SORTIE} diffère de ce que produit la règle (relancer tools/generate_gamme_bicolore_up.py)')
        print(f'OK    {SORTIE} identique à ce que produit la règle')
    else:
        open(chemin, 'w', encoding='utf-8').write(voulu)
        print(f'écrit {SORTIE} : {len(json.loads(voulu)["motifs"])} motifs')
