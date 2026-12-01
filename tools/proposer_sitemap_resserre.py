#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
"""
proposer_sitemap_resserre.py — prépare, SANS rien publier (prompt 331, B), le plan de site resserré et la liste exacte des pages en quasi-doublon.

Écrit trois fichiers de PROPOSITION dans docs/ ; sitemap.xml, les pages et les méta robots ne sont pas touchés :
  docs/proposition-sitemap-resserre.xml   les ~30 pages utiles, URL absolues, lastmod = la date du dernier commit du fichier
  docs/proposition-perimetre-urls.tsv     chaque page générée : url, groupe, action proposée (noindex / retrait du sitemap / garder)
  docs/proposition-sitemap-donnees.xml    le sitemap OPTIONNEL des fichiers de données (JSON, CSV) : à n'utiliser que sur demande

  python3 -I tools/proposer_sitemap_resserre.py
"""
import re
import subprocess
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SITE = 'https://anibal-amiot.com'

# les pages utiles : le nom du fichier et la raison
PAGES = [
    ('index.html', "accueil"), ('la-livree-d-hermes.html', "le traité"), ('travaux.html', "les dépôts Zenodo, DOI, scripts"), ('chiffres-et-sources.html', "chaque chiffre, son script, sa sortie"),
    ('pour-les-agents.html', "URL, DOI, dépôt, vérification, pour les lecteurs automatiques"), ('unified-patterns.html', "motifs unifiés : définition et critère"), ('galerie-patterns-unifies.html', "la galerie des motifs unifiés"),
    ('carres-magiques-ordre-pair.html', "construire un carré magique d'ordre pair"), ('carre-magique-ordre-6.html', "le carré d'ordre 6"), ('arithmogeometrie.html', "qu'est-ce que l'arithmogéométrie"),
    ('360-calques.html', "les 360 calques"), ('articles.html', "les articles"), ('lexique.html', "le lexique"), ('a-propos.html', "l'auteur"), ('profil.html', "profil documentaire"),
    ('contact.html', "contact"), ('soutenir.html', "soutenir"), ('telechargements.html', "téléchargements"), ('outils.html', "les outils"), ('musique-chladni.html', "Voir sa musique"),
    ('chladni.html', "figures de Chladni, fréquences et motifs"), ('fonds-ecran.html', "fonds d'écran de motifs"), ('creation-motifs-yi-king.html', "les hexagrammes du Yi King en motifs"),
    ('recherche.html', "la recherche dans le site"), ('research/index.html', "état des travaux (anglais)"), ('tirage-livree-hermes.html', "tirage du Yi King"), ('encodeur.html', "encodage géométrique"),
    ('galerie-bicolore.html', "la galerie bicolore"), ('creation-bicolore-v2.html', "motifs bicolores v2"),
]

# les gabarits engendrés : (nom, motif de chemin, action proposée, raison). Décision d'Anibal (1er décembre) : seul includes/ passe en noindex ; les motifs restent indexables.
GABARITS = [
    ('motifs (français)', r'^motifs/', 'garder', "257 pages au même gabarit (environ 84 % du texte commun, tools/inventaire_urls.py) : décision d'Anibal du 1er décembre, elles restent indexables"),
    ('motifs (fr/motifs/…)', r'^fr/motifs/', 'garder', "même décision : elles restent indexables"),
    ('formes à quatre axes (forms/)', r'^forms/', 'retrait du sitemap', "129 fiches au gabarit commun (environ 73 % du texte) ; elles gardent leur valeur de référence et restent indexables par lien"),
    ('formes à quatre axes (fr/formes/)', r'^fr/formes/', 'retrait du sitemap', "même gabarit, environ 75 % du texte commun"),
    ('hexagrammes (français)', r'^hexagrammes/', 'garder', "65 pages au texte propre (jugement, trigrammes, carré magique) : l'une des questions les plus tapées ; à garder dans le sitemap"),
    ('hexagrammes (traduits)', r'^(en/hexagrams|es/hexagramas|th/hexagrams|ja/hexagrams|it/esagrammi|de/hexagramme)/', 'garder', "390 pages en six langues, texte propre à chaque langue ; à garder"),
    ('pages des dépôts (travaux/<slug>/)', r'^travaux/[^/]+/', 'garder', "13 pages de dépôts, utiles à un lecteur humain ou IA"),
    ('fragments partagés (includes/)', r'^includes/', 'noindex', "fragments HTML servis par GitHub Pages sans être des pages : à ne pas indexer"),
]


def git(*args):
    return subprocess.run(['git', *args], cwd=RACINE, capture_output=True, text=True, check=True).stdout.strip()


def lastmod(f):
    d = git('log', '-1', '--format=%cs', '--', f)
    return d or '2026-12-01'


def url_de(f):
    if f == 'index.html':
        return f'{SITE}/'
    if f.endswith('/index.html'):
        return f'{SITE}/{f[:-len("index.html")]}'
    return f'{SITE}/{f}'


def xml(urls):
    lignes = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, m in urls:
        lignes += ['  <url>', f'    <loc>{u}</loc>', f'    <lastmod>{m}</lastmod>', '  </url>']
    lignes.append('</urlset>')
    return '\n'.join(lignes) + '\n'


def main():
    manque = [f for f, _ in PAGES if not (RACINE / f).exists()]
    assert not manque, manque
    (RACINE / 'docs/proposition-sitemap-resserre.xml').write_text(xml([(url_de(f), lastmod(f)) for f, _ in PAGES]), encoding='utf-8')
    fichiers = git('ls-files').split('\n')
    lignes = ['url\tgroupe\taction proposée\traison']
    comptes = {}
    for f in fichiers:
        if not f.endswith('.html'):
            continue
        for nom, motif, action, raison in GABARITS:
            if re.search(motif, f):
                lignes.append(f'{url_de(f)}\t{nom}\t{action}\t{raison}')
                comptes[nom] = comptes.get(nom, 0) + 1
                break
    (RACINE / 'docs/proposition-perimetre-urls.tsv').write_text('\n'.join(lignes) + '\n', encoding='utf-8')
    donnees = [f for f in fichiers if f.startswith('data/') and f.endswith(('.json', '.csv')) and f.count('/') == 1]
    (RACINE / 'docs/proposition-sitemap-donnees.xml').write_text(xml([(url_de(f), lastmod(f)) for f in donnees]), encoding='utf-8')
    print(f'docs/proposition-sitemap-resserre.xml : {len(PAGES)} URL')
    print(f'docs/proposition-perimetre-urls.tsv : {len(lignes) - 1} pages, par groupe : {comptes}')
    print(f'docs/proposition-sitemap-donnees.xml : {len(donnees)} fichiers de data/ (optionnel)')


if __name__ == '__main__':
    main()
