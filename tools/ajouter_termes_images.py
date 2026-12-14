#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
"""
ajouter_termes_images.py — (INVERSÉ le 14 décembre 2026, décision de l'auteur : l'alt décrit l'image et rien d'autre ; l'outil RETIRE désormais la queue et --verifie échoue s'il en reste une) ; il ajoutait à l'alt des images de carrés et de grilles écrites à la main (ou des planches du livre) la queue « carré magique, stéganographie, cryptologie »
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
    """Décision de l'auteur, 14 décembre 2026 : l'alt décrit l'image et rien d'autre. Retire la queue (dans toutes les langues) des alt qui la portent."""
    n = 0
    queues = sorted({queue(l) for l in LANGUES if l in S['carre'] and l in S['secret_liste']}, key=len, reverse=True)

    def maj(m):
        nonlocal n
        tag = m.group(0)
        for q in queues:
            sfx = f' — {q}"'
            if sfx in tag:
                n += 1
                return tag.replace(sfx, '"')
        return tag
    return re.sub(r'<img\b[^>]*>', maj, t), n


def main():
    verifie = '--verifie' in sys.argv
    reste = total = 0
    for f in sorted(RACINE.glob('**/*.html')):
        rel = str(f.relative_to(RACINE))
        if rel.startswith(('node_modules/', 'pagefind/')):
            continue
        t = f.read_text(encoding='utf-8', errors='ignore')
        nouveau, n = traiter(rel, t)
        if n:
            total += n
            if verifie:
                reste += n
                print(f'ÉCART {rel} : {n} image(s) portent encore la queue de mots-clés dans leur alt', file=sys.stderr)
            else:
                f.write_text(nouveau, encoding='utf-8', newline='')
    print(f"{'écarts' if verifie else 'images modifiées'} : {total}")
    sys.exit(1 if (verifie and reste) else 0)


if __name__ == '__main__':
    main()
