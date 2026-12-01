#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
"""
generer_alt.py — l'état des textes alternatifs du site (prompt 332), en LECTURE SEULE : rien n'est écrit dans les pages.

  python3 -I tools/generer_alt.py --audit [--json]

Compte, sur toutes les pages HTML du dépôt, ce que le lecteur d'écran et le robot reçoivent pour chaque « image » :
  - les <img> : alt descriptif / alt générique « La Livrée d'Hermès » / alt vide (décoratif), classés par RÔLE d'après le fichier (logo, icône de navigation, image de contenu) ;
  - les <canvas role="img"> et les <svg> de contenu : leur aria-label ou leur <title>, qui jouent le rôle de l'alt ;
  - 20 exemples tirés au hasard (graine fixe) parmi les images de contenu, et la liste des familles de pages sans donnée suffisante.

Constat qui oriente la suite : sur les pages engendrées de motifs, de formes et d'hexagrammes, les 6 <img> sont le logo (alt « La Livrée d'Hermès », juste pour un logo),
les icônes de navigation (alt vide, juste pour du décor) ; la figure elle-même est un <canvas role="img"> (motifs) ou un <svg> (formes) dont le nom accessible est
générique. C'est donc le nom accessible de la figure, rempli par le générateur de la page à partir de ses données (famille, hexagramme, couple), qu'il faut enrichir ;
les logos et les icônes gardent leur alt. Les pages étant engendrées par scripts/generate-*.js (contrôlées par --verifie), le changement se fait dans le générateur, pas ici.
"""
import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
GENERIQUE = {"La Livrée d'Hermès", 'La Livrée d&#39;Hermès', 'La Livrée d’Hermès'}


def famille(p):
    s = str(p)
    for nom, rx in [('motifs (256 + 257)', r'^(fr/)?motifs/'), ('formes (129 + 129)', r'^(forms|fr/formes)/'),
                    ('hexagrammes (65 + 390)', r'^(hexagrammes|(en|es|th|ja|it|de)/(hexagrams|hexagramas|esagrammi|hexagramme))/'),
                    ('pages des dépôts', r'^travaux/'), ('articles', r'^(en/)?articles/')]:
        if re.search(rx, s):
            return nom
    return 'autres pages'


def role(src):
    s = src.lower()
    if 'title-logo' in s or '/logo-' in s or s.startswith('logo-') or 'caducee' in s:
        return 'logo'
    if 'nav-icons/' in s or 'nav-tile' in s:
        return 'icône de navigation'
    return 'image de contenu'


def main():
    graine = random.Random(332)
    img = defaultdict(Counter)
    contenu = []
    canvas = Counter(); svg = Counter()
    for f in sorted(RACINE.glob('**/*.html')):
        s = str(f.relative_to(RACINE))
        if s.startswith(('node_modules', 'pagefind', 'includes/')):
            continue
        t = f.read_text(encoding='utf-8', errors='ignore')
        fam = famille(s)
        for m in re.finditer(r'<img\b[^>]*>', t):
            tag = m.group(0)
            src = (re.search(r'\bsrc="([^"]*)"', tag) or [None, ''])[1]
            a = re.search(r'\balt="([^"]*)"', tag)
            etat = 'alt absent' if not a else ('alt vide (décoratif)' if not a.group(1).strip() else 'alt générique « La Livrée d\'Hermès »' if a.group(1).strip() in GENERIQUE else 'alt descriptif')
            r = role(src)
            img[(fam, r)][etat] += 1
            if r == 'image de contenu' and etat != 'alt vide (décoratif)':
                contenu.append((s, src, a.group(1) if a else None))
        for m in re.finditer(r'<canvas\b[^>]*>', t):
            tag = m.group(0)
            lab = re.search(r'aria-label="([^"]*)"', tag)
            canvas[(fam, 'canvas role=img avec aria-label' if ('role="img"' in tag and lab) else 'canvas sans nom accessible')] += 1
        for m in re.finditer(r'<svg\b[^>]*>', t):
            tag = m.group(0)
            if 'aria-hidden="true"' in tag:
                continue
            svg[(fam, 'svg avec nom (aria-label ou role=img)' if ('aria-label' in tag or 'role="img"' in tag) else 'svg sans nom accessible')] += 1
    rapport = {'img': {f'{k[0]} / {k[1]}': dict(v) for k, v in sorted(img.items())}, 'canvas': {f'{k[0]} / {k[1]}': n for k, n in sorted(canvas.items())}, 'svg': {f'{k[0]} / {k[1]}': n for k, n in sorted(svg.items())},
               'exemples_images_de_contenu': graine.sample(contenu, min(20, len(contenu)))}
    if '--json' in sys.argv:
        print(json.dumps(rapport, ensure_ascii=False, indent=1)); return
    tot = Counter()
    for (fam, r), c in img.items():
        tot.update(c)
    print('<img> : ' + ' ; '.join(f'{k} : {v}' for k, v in tot.most_common()) + f' (total {sum(tot.values())})')
    print('\nPar famille de pages et rôle de l\'image :')
    for k, v in rapport['img'].items():
        print(f'  {k} : {v}')
    print('\n<canvas> :'); [print(f'  {k} : {n}') for k, n in rapport['canvas'].items()]
    print('\n<svg> (hors décor) :'); [print(f'  {k} : {n}') for k, n in rapport['svg'].items()]
    print('\n20 exemples d\'images de contenu (page, fichier, alt) :')
    for e in rapport['exemples_images_de_contenu']:
        print('  ', e)


if __name__ == '__main__':
    main()
