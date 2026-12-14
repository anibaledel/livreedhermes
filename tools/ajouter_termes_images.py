#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
"""
ajouter_termes_images.py — ajoute à l'alt des images de carrés et de grilles écrites à la main (ou des planches du livre) la queue « carré magique, stéganographie, cryptologie »
dans la langue de la page (prompt 332 ; décision de l'auteur, 2026-12-01 : toutes les images de carrés du site relèvent de ce sujet).

  python3 -I tools/ajouter_termes_images.py [--verifie]

Images visées : (1) les planches du livre (src book-viewer/pages/<fr|en>/…), langue = celle du dossier de la planche ; (2) les autres <img> à alt non vide dont le texte parle de carré,
grille, cases, damier, motif, pavage, hexagramme, plaque ou calque (mots anglais compris), langue = préfixe de la page. Jamais : les pages d'outils traduites (engendrées par scripts/build-outils-langues.js, qui pose la queue dans la langue de la page), logos, icônes, alt vide, pages engendrées de motifs,
formes, hexagrammes et animations (elles ont leur propre gabarit). Idempotent : une image qui porte déjà la queue n'est pas retouchée. --verifie : n'écrit rien, sort en erreur s'il reste une image visée sans la queue.
Les termes viennent de data/synonymes.json (carre, secret_liste) ; zh, ru, pt et hi sont à relire.
"""
import html
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
S = json.loads((RACINE / 'data/synonymes.json').read_text(encoding='utf-8'))['concepts']
LANGUES = ('fr', 'en', 'es', 'th', 'zh', 'ru', 'pt', 'hi', 'de', 'it', 'ja')
RX = re.compile(r'carr[ée]|grille|cases|damier|square|grid|cells|motif|pattern|pavage|tiling|hexagram|plaque|calque|quadrat|cuadrado|cuadrícula|patrón', re.I)
EXCLUS = re.compile(r'^musique-chladni\.html$|^(node_modules|pagefind|includes)/|^(en/)?articles(\.html|/index\.html)$|^gammes\.html$|^(fr/)?motifs/|^(forms|fr/formes)/|^hexagrammes/|/(hexagrams|hexagramas|esagrammi|hexagramme)/|(^|/)(animations|animaciones)/|^galerie-animations\.html$')


def queue(lang):
    return ', '.join([S['carre'][lang][0]] + S['secret_liste'][lang])


def langue_page(rel):
    p = rel.split('/')[0]
    return p if p in LANGUES else 'fr'


def traiter(rel, t):
    n = 0

    def maj(m):
        nonlocal n
        tag = m.group(0)
        a = re.search(r'\balt="([^"]*)"', tag)
        if not a or not a.group(1).strip() or html.unescape(a.group(1)).startswith("La Livrée d"):
            return tag
        src = (re.search(r'\bsrc="([^"]*)"', tag) or [None, ''])[1]
        alt = a.group(1)
        pl = re.search(r'book-viewer/pages/(fr|en)/', src)
        if pl:
            lang = pl.group(1)
        elif RX.search(html.unescape(alt)) and not re.search(r'title-logo|/logo-|nav-icons/|nav-tile|caducee', src):
            lang = langue_page(rel)
        else:
            return tag
        q = queue(lang)
        if q in alt:
            return tag
        n += 1
        return tag.replace(a.group(0), f'alt="{alt} — {q}"', 1)
    return re.sub(r'<img\b[^>]*>', maj, t), n


def main():
    verifie = '--verifie' in sys.argv
    reste = total = 0
    for f in sorted(RACINE.glob('**/*.html')):
        rel = str(f.relative_to(RACINE))
        if EXCLUS.search(rel):
            continue
        t = f.read_text(encoding='utf-8', errors='ignore')
        if 'build-outils-langues' in t:
            continue  # page d'outil TRADUITE : la queue des alt est posée par scripts/build-outils-langues.js d'après la page française, dans la langue de la page
        nouveau, n = traiter(rel, t)
        if n:
            total += n
            if verifie:
                reste += n
                print(f'ÉCART {rel} : {n} image(s) sans la queue « {queue(langue_page(rel))} »', file=sys.stderr)
            else:
                f.write_text(nouveau, encoding='utf-8', newline='')
    print(f"{'écarts' if verifie else 'images modifiées'} : {total}")
    sys.exit(1 if (verifie and reste) else 0)


if __name__ == '__main__':
    main()
