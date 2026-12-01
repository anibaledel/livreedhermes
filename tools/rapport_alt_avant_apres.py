#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
"""
rapport_alt_avant_apres.py — rapport « alt avant / après » (prompt 332), en LECTURE SEULE.

  python3 -I tools/rapport_alt_avant_apres.py AVANT_DIR APRES_DIR [--exemples 20]

AVANT_DIR et APRES_DIR sont deux copies du dépôt (par exemple deux arbres de travail git). Pour les pages de motifs, formes et hexagrammes, compte les noms
d'images (alt des <img>, aria-label des <canvas role="img"> et des <svg role="img">, hors logos et icônes) et ceux qui portent au moins 3 termes du vocabulaire
validé (data/synonymes.json de APRES_DIR) ; tire 20 exemples au hasard (graine fixe 332) avec le nom avant et après. Écrit le rapport en Markdown sur la sortie.
"""
import html
import json
import random
import re
import sys
from pathlib import Path

FAMILLES = {'motifs (en + fr)': ('motifs/*.html', 'fr/motifs/*.html'), 'formes (en + fr)': ('forms/*.html', 'fr/formes/*.html'),
            'hexagrammes (fr, en, es, th, de, it, ja)': ('hexagrammes/*.html', 'en/hexagrams/*.html', 'es/hexagramas/*.html', 'th/hexagrams/*.html', 'de/hexagramme/*.html', 'it/esagrammi/*.html', 'ja/hexagrams/*.html')}
GENERIQUES = {"La Livrée d'Hermès", "La Livrée d’Hermès", ''}


def noms(t):
    r = []
    for m in re.finditer(r'<(?:img|canvas|svg)\b[^>]*>', t):
        tag = m.group(0)
        if not (tag.startswith('<img') or 'role="img"' in tag):
            continue
        a = re.search(r'\b(?:alt|aria-label)="([^"]*)"', tag)
        n = html.unescape(a.group(1)).strip() if a else ''
        if n not in GENERIQUES:
            r.append(n)
    return r


def main():
    avant, apres = Path(sys.argv[1]), Path(sys.argv[2])
    syn = json.loads((apres / 'data/synonymes.json').read_text(encoding='utf-8'))
    termes = {v for l in syn['concepts'].values() for liste in l.values() for v in liste}
    nb_termes = lambda n: sum(1 for v in termes if v in n)
    paires, out = [], ['# Rapport « alt avant / après » (prompt 332)\n', '| Famille | Pages | Noms d\'images avant (dont ≥ 3 termes) | Noms d\'images après (dont ≥ 3 termes) |', '|:---|---:|---:|---:|']
    for fam, pats in FAMILLES.items():
        pages = [p for pat in pats for p in sorted(apres.glob(pat)) if not p.name.startswith('index')]
        na = nb = ta = tb = 0
        for p in pages:
            rel = p.relative_to(apres)
            fa = avant / rel
            la = noms(fa.read_text(encoding='utf-8')) if fa.exists() else []
            lb = noms(p.read_text(encoding='utf-8'))
            na += len(la); nb += len(lb); ta += sum(1 for n in la if nb_termes(n) >= 3); tb += sum(1 for n in lb if nb_termes(n) >= 3)
            for i in range(min(len(la), len(lb))):
                paires.append((str(rel), la[i], lb[i]))
        out.append(f'| {fam} | {len(pages)} | {na} ({ta}) | {nb} ({tb}) |')
    n = int(sys.argv[sys.argv.index('--exemples') + 1]) if '--exemples' in sys.argv else 20
    out += ['', f'## {n} exemples tirés au hasard (graine 332)', '']
    for rel, a, b in random.Random(332).sample(paires, min(n, len(paires))):
        out += [f'- `{rel}`', f'  - avant : {a or "(aucun nom)"}', f'  - après : {b}']
    print('\n'.join(out))


if __name__ == '__main__':
    main()
