#!/usr/bin/env python3
# balayage_nombres_sans_source.py — quelles pages du site donnent trois nombres ou plus sans lien vers leur source ?
#
# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Anibal Edelberto Amiot
# Date des travaux : 9 décembre 2026
#
# Prompt 384, point 3. Un « nombre » est ici un entier de trois chiffres ou plus (séparateurs de milliers admis), hors années
# (1900–2100), hors DOI et hors numéros de version. Une page est SIGNALÉE quand son texte principal porte au moins trois
# nombres distincts et aucun lien vers une source : chiffres-et-sources, une page /travaux/ ou /code/, un DOI, resultats-etablis.json
# ou un script de tools/. Le balayage ne corrige rien : il écrit docs/seo/nombres-sans-source.md, que l'auteur lit.
# Familles engendrées (hexagrammes, motifs, pages /travaux/ et /code/, galeries) : hors balayage, leurs nombres sont des numéros.
#
# Usage : python3 tools/balayage_nombres_sans_source.py           écrit le rapport
#         python3 tools/balayage_nombres_sans_source.py --liste    imprime seulement le compte
import re
import sys
from pathlib import Path
from html import unescape

RACINE = Path(__file__).resolve().parent.parent
EXCLUS = ('node_modules/', 'assets/', 'docs/', 'tools/', 'scripts/', 'data/', 'hexagrammes/', 'motifs/', 'fr/motifs/', 'en/patterns/', 'es/motivos/',
          'th/', 'zh/', 'ru/', 'pt/', 'hi/', 'de/', 'it/', 'ja/', 'code/', 'travaux/', 'research/', 'carres/', 'fonds/', '.github/')
SOURCE = re.compile(r'chiffres-et-sources|figures-and-sources|cifras-y-fuentes|/travaux/|/code/|doi\.org/|resultats-etablis|/tools/|github\.com/anibaledel', re.I)
NOMBRE = re.compile(r'(?<![\w./-])(\d{1,3}(?:[   ,]\d{3})+|\d{3,})(?![\w/-])')


def texte_principal(h):
    m = re.search(r'<main[^>]*>([\s\S]*?)</main>', h)
    z = m.group(1) if m else h
    z = re.sub(r'<(script|style)[\s\S]*?</\1>', ' ', z)
    z = re.sub(r'<[^>]+>', ' ', z)
    return unescape(z)


def nombres(t):
    t = re.sub(r'10\.\d{4,}/\S+', ' ', t)
    t = re.sub(r'\b[vV]\.?\s?\d+(\.\d+)*', ' ', t)
    out = set()
    for m in NOMBRE.finditer(t):
        s = re.sub(r'[   ,]', '', m.group(1))
        if not s.isdigit() or (1900 <= int(s) <= 2100 and len(s) == 4):
            continue
        out.add(s)
    return out


def main():
    signalees, balayees = [], 0
    for p in sorted(RACINE.rglob('*.html')):
        rel = p.relative_to(RACINE).as_posix()
        if any(rel.startswith(x) for x in EXCLUS) or '/node_modules/' in rel:
            continue
        h = p.read_text(encoding='utf-8', errors='replace')
        balayees += 1
        main_html = re.search(r'<main[^>]*>([\s\S]*?)</main>', h)
        zone = main_html.group(1) if main_html else h
        ns = nombres(texte_principal(h))
        if len(ns) >= 3 and not SOURCE.search(zone):
            signalees.append((rel, sorted(ns, key=int)))
    if '--liste' in sys.argv:
        print(f'{balayees} pages balayées ; {len(signalees)} signalées')
        return
    L = ['# Pages à trois nombres ou plus sans lien vers une source (balayage du 9 décembre 2026)', '',
         f"Écrit par `tools/balayage_nombres_sans_source.py`. {balayees} pages balayées, {len(signalees)} signalées. Rien n'est corrigé : l'auteur décide, page par page, s'il faut un renvoi.", '',
         "Un nombre est ici un entier de trois chiffres ou plus, hors années, DOI et numéros de version. Familles engendrées (hexagrammes, motifs, pages /travaux/ et /code/) et versions linguistiques autres que le français, l'anglais et l'espagnol sont hors balayage.", '',
         '| Page | Nombres relevés |', '|---|---|']
    for rel, ns in signalees:
        L.append(f"| `{rel}` | {', '.join(ns[:12])}{'…' if len(ns) > 12 else ''} |")
    out = RACINE / 'docs' / 'seo' / 'nombres-sans-source.md'
    out.write_text('\n'.join(L) + '\n', encoding='utf-8')
    print(f'{balayees} pages balayées ; {len(signalees)} signalées ; rapport : {out.relative_to(RACINE)}')


if __name__ == '__main__':
    main()
