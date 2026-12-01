#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
"""
vocabulaire_depots.py — le vocabulaire des dépôts Zenodo, pour valider les termes des alt d'images (prompt 332). LECTURE SEULE.

  python3 -I tools/vocabulaire_depots.py [--ecrire]

Lit data/zenodo/brut/*/rec-*.json (fiches brutes, une par enregistrement) et research/status.json (résumés fr/en) ; compte, pour chaque terme candidat,
le nombre de fiches (sur le total) dont le titre, les mots-clés ou la description le portent, et le nombre de résumés du registre. Un terme à 0 n'est écrit
dans aucun dépôt : il ne peut pas être présenté comme extrait des dépôts (il vient alors de l'auteur). --ecrire écrit docs/vocabulaire-images-proposition.md.
"""
import glob
import html
import json
import re
import sys
from collections import Counter
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
TERMES = {
    'couleur / colour': [r'colou?r', r'teinte', r'tint'], 'tissage Jacquard / Jacquard weaving': [r'jacquard'], 'tissage / weaving': [r'weav', r'tissage'],
    'carré magique / magic square': [r'magic squar', r'carr[ée]s? magique'], 'grille 12×12 / 12×12 grid': [r'12\s*[×x]\s*12'],
    'demi-décalage, demi-période / half-shift': [r'half-shift', r'demi-d[ée]calage', r'demi-p[ée]riode', r'half-period'],
    'symétrie / symmetry': [r'symmetr', r'sym[ée]trie'], 'mathématiques / mathematics': [r'mathemat', r'math[ée]matique'],
    'arithmogéométrie / arithmogeometry': [r'arithmog'], 'tuilage, pavage / tiling': [r'tiling', r'tuilage', r'pavage', r'tessellat'],
    'six niveaux / six levels': [r'six[- ]level', r'six niveaux'], 'équilibré / balanced': [r'balanced', r'[ée]quilibr'],
    'Chladni, cymatique / cymatics': [r'chladni', r'cymat'], 'pattern unifié / unified pattern': [r'unified', r'unifi[ée]'], 'design': [r'design'],
    'codage binaire / binary coding': [r'binary (reading|coding|code)', r'codage binaire', r'lecture binaire'], 'hexagramme / hexagram': [r'hexagram'],
    'cryptologie / cryptography': [r'cryptogra', r'cryptolog', r'one-time pad'], 'Yi King / I Ching': [r'yi king', r'yi jing', r'i ching'], 'textile': [r'textile'],
    'six traits / six lines': [r'six[- ]trait', r'six lines', r'six traits'], 'art génératif / generative art': [r'generative', r'g[ée]n[ée]ratif'],
    'arts divinatoires / divination': [r'divin'], 'art géométrique / geometric art': [r'geometric art', r'art g[ée]om'], 'hermétisme / hermeticism': [r'hermet', r'herm[ée]tis'],
    'maïeutique / maieutics': [r'maieut', r'ma[ïi]eut'], 'stéganographie / steganography': [r'stegan', r'st[ée]gan'],
}


def charger():
    recs = {}
    for f in sorted(glob.glob(str(RACINE / 'data/zenodo/brut/*/rec-*.json'))):
        r = json.load(open(f, encoding='utf-8'))
        recs[r.get('id', f)] = r  # la plus récente écrase
    fiches = []
    for r in recs.values():
        m = r['metadata']
        d = re.sub(r'<[^>]+>', ' ', html.unescape(m.get('description', '')))
        fiches.append((m['title'] + ' ' + ' '.join(m.get('keywords') or []) + ' ' + d).lower())
    works = json.load(open(RACINE / 'research/status.json', encoding='utf-8'))['works']
    resumes = [(w['title'] + ' ' + w.get('summary_fr', '') + ' ' + w.get('summary_en', '')).lower() for w in works]
    kw = Counter(k.strip().lower() for r in recs.values() for k in (r['metadata'].get('keywords') or []))
    return fiches, resumes, kw


def main():
    fiches, resumes, kw = charger()
    lignes = []
    for terme, pats in TERMES.items():
        a = sum(1 for t in fiches if any(re.search(p, t) for p in pats))
        b = sum(1 for t in resumes if any(re.search(p, t) for p in pats))
        n = sum(len(re.findall(p, ' '.join(fiches))) for p in pats)
        lignes.append((terme, a, b, n))
    lignes.sort(key=lambda x: (-x[1], x[0]))
    out = [f'# Vocabulaire des dépôts Zenodo — proposition pour les alt d\'images (prompt 332)\n',
           f'Source : {len(fiches)} fiches Zenodo (data/zenodo/brut/, la plus récente par enregistrement) et {len(resumes)} résumés du registre (research/status.json). '
           'Produit par tools/vocabulaire_depots.py. **Liste à valider avant tout alt écrit.**\n',
           '| Terme | Fiches (sur %d) | Résumés (sur %d) | Occurrences |' % (len(fiches), len(resumes)), '|:---|---:|---:|---:|']
    out += [f'| {t} | {a} | {b} | {n} |' for t, a, b, n in lignes]
    out += ['', '## Mots-clés déclarés dans les fiches (fréquence en nombre de fiches)', '',
            ', '.join(f'{k} ({n})' for k, n in kw.most_common(60)), '']
    texte = '\n'.join(out)
    if '--ecrire' in sys.argv:
        (RACINE / 'docs/vocabulaire-images-proposition.md').write_text(texte, encoding='utf-8')
    print(texte)


if __name__ == '__main__':
    main()
