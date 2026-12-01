#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
"""
test_alt_doublons.py — les textes alternatifs des images engendrées (prompt 332), en LECTURE SEULE.

  python3 -I tools/test_alt_doublons.py [--liste]

Contrôle, sur les pages de motifs, de formes et d'hexagrammes :
  (1) aucun alt (ou aria-label d'image) n'est identique sur plus de 2 images d'une même page — hors logos et icônes (alt « La Livrée d'Hermès » ou vide) ;
  (2) chaque terme de la queue d'un alt (« … : t1, t2, … » ou « … — t1, t2, … ») est une variante déclarée dans data/synonymes.json : aucun terme qui n'est pas dans la liste validée ;
  (3) la liste des alt en doublon sur tout le site (avec --liste, toutes ; sinon le nombre et 5 exemples) : une description d'image qui revient d'une page à l'autre est signalée, pas corrigée.
Code de sortie 1 si (1) ou (2) échouent.
"""
import html
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SYN = json.loads((RACINE / 'data/synonymes.json').read_text(encoding='utf-8'))
VARIANTES = {v for langs in SYN['concepts'].values() for liste in langs.values() for v in liste}
PAGES = [p for pat in ('motifs/*.html', 'fr/motifs/*.html', 'forms/*.html', 'fr/formes/*.html', 'hexagrammes/*.html', '*/hexagrams/*.html', '*/hexagramas/*.html', '*/esagrammi/*.html', 'ja/hexagrams/*.html', 'de/hexagramme/*.html')
         for p in sorted(RACINE.glob(pat)) if not p.name.startswith('index')]
GENERIQUES = {"La Livrée d'Hermès", "La Livrée d’Hermès", ''}


def alts(t):
    r = []
    for m in re.finditer(r'<(?:img|canvas|svg)\b[^>]*>', t):
        tag = m.group(0)
        a = re.search(r'\b(?:alt|aria-label)="([^"]*)"', tag)
        if a and 'role="img"' in tag or (a and tag.startswith('<img')):
            r.append(html.unescape(a.group(1)).strip())
    return [x for x in r if x not in GENERIQUES]


def queue(a):
    m = re.search(r'(?: : | — )([^:—]+)$', a)
    return [x.strip() for x in re.split(r'[,、]', m.group(1))] if m else []


def main():
    ecarts, global_ = [], defaultdict(set)
    for f in PAGES:
        t = f.read_text(encoding='utf-8')
        liste = alts(t)
        for a, n in Counter(liste).items():
            if n > 2:
                ecarts.append(f'{f.relative_to(RACINE)} : alt identique sur {n} images : « {a[:80]} »')
        for a in set(liste):
            global_[a].add(str(f.relative_to(RACINE)))
            hors = [x for x in queue(a) if x and x not in VARIANTES and not re.fullmatch(r'12×12', x) and ' 12×12' not in x]
            hors = [x for x in hors if not any(x.startswith(v.split(' 12×12')[0]) for v in VARIANTES)]
            if hors and any(v in a for v in VARIANTES):
                ecarts.append(f'{f.relative_to(RACINE)} : terme hors de data/synonymes.json : {hors} dans « {a[:90]} »')
    doubles = {a: p for a, p in global_.items() if len(p) > 1}
    print(f'{len(PAGES)} pages ; {sum(len(v) for v in global_.values())} (alt, page) ; {len(doubles)} alt présents sur plusieurs pages (information).')
    for a, p in list(doubles.items())[: (None if '--liste' in sys.argv else 5)]:
        print(f'   {len(p):>4} pages : « {a[:110]} »')
    for e in ecarts[:20]:
        print('ÉCART', e)
    print(f'{len(ecarts)} écart(s).')
    sys.exit(1 if ecarts else 0)


if __name__ == '__main__':
    main()
