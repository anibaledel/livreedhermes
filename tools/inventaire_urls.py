#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
"""
inventaire_urls.py — toutes les URL que le site publie (prompt 331, A), en LECTURE SEULE : rien n'est modifié.

Le site est servi par GitHub Pages depuis ce dépôt, avec .nojekyll : chaque fichier suivi par git (hors le dossier .git) est une URL.
L'inventaire part de `git ls-files`, y ajoute les URL du sitemap.xml et du sitemap-pdf.xml, regroupe par type, et rend pour chaque type :
le nombre d'URL, 5 exemples, le nombre dans le sitemap, et la part du texte commune entre pages d'un même gabarit (quasi-doublons).

  python3 -I tools/inventaire_urls.py [--json] [--md]

« Quasi-doublon » : pour un groupe de pages HTML engendrées par le même gabarit, la part moyenne des mots de chaque page qui figurent dans
au moins 80 % des pages du groupe (le gabarit, l'en-tête, le pied, les phrases communes). Plus elle est haute, plus le contenu propre à la page est mince.
"""
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path
from random import Random

RACINE = Path(__file__).resolve().parent.parent
SITE = 'https://anibal-amiot.com'

IMAGES = {'.svg', '.webp', '.png', '.avif', '.jpg', '.jpeg', '.gif', '.ico'}
CODE = {'.py', '.mjs', '.js', '.css', '.sh', '.yml', '.yaml', '.cff', '.webmanifest'}
TEXTE = {'.md', '.txt', '.log', '.tex', '.bib'}
MEDIA = {'.mp3', '.mp4', '.webm', '.wav', '.ogg', '.m4a', '.mov'}
DONNEES = {'.json', '.csv', '.tsv', '.jsonl'}

# gabarits : les pages HTML engendrées par un script, d'après leurs dossiers (voir scripts/generate-*.js, scripts/build-*.js)
GABARITS = [
    ('motifs (256 pages de motifs, français)', r'^motifs/'),
    ('motifs traduits (fr/motifs/…)', r'^fr/motifs/'),
    ('formes à quatre axes (forms/)', r'^forms/'),
    ('formes à quatre axes (fr/formes/)', r'^fr/formes/'),
    ('hexagrammes (fr)', r'^hexagrammes/'),
    ('hexagrammes traduits', r'^(en/hexagrams|es/hexagramas|th/hexagrams|ja/hexagrams|it/esagrammi|de/hexagramme)/'),
    ('pages des dépôts (travaux/<slug>/)', r'^travaux/[^/]+/'),
    ('fragments partagés (includes/)', r'^includes/'),
]


def fichiers():
    sortie = subprocess.run(['git', 'ls-files', '-z'], cwd=RACINE, capture_output=True, check=True).stdout.decode('utf-8')
    return [f for f in sortie.split('\0') if f]


def url_de(chemin):
    if chemin.endswith('/index.html'):
        return f'{SITE}/{chemin[:-len("index.html")]}'
    if chemin == 'index.html':
        return f'{SITE}/'
    return f'{SITE}/{chemin}'


def type_de(chemin):
    ext = Path(chemin).suffix.lower()
    if chemin.startswith('pagefind/'):
        return ('autres', "index de recherche (pagefind)")
    if chemin.startswith('.'):
        return ('autres', 'configuration (dossiers cachés : .github, …)')
    if ext in ('.html', '.htm'):
        for nom, motif in GABARITS:
            if re.search(motif, chemin):
                return ('pages générées', nom)
        return ('pages HTML éditoriales', 'pages écrites (accueil, outils, articles, traductions)')
    if ext == '.pdf':
        return ('PDF', 'PDF')
    if ext == '.docx':
        return ('DOCX', 'DOCX')
    if ext in DONNEES:
        return ('JSON / CSV', 'données')
    if ext in IMAGES:
        return ('images', f'images {ext[1:]}')
    if ext in CODE:
        return ('autres', 'code source (py, mjs, js, css, yml)')
    if ext in TEXTE:
        return ('autres', 'texte brut, journaux, notes (md, txt, log)')
    if ext in MEDIA:
        return ('autres', 'audio et vidéo')
    return ('autres', f'autres ({ext or "sans extension"})')


def sitemap(chemin):
    p = RACINE / chemin
    if not p.exists():
        return set(), 0
    t = p.read_text(encoding='utf-8')
    pages = set(re.findall(r'<loc>([^<]+)</loc>', t))
    images = len(re.findall(r'<image:loc>', t))
    return pages, images


def texte_mots(chemin):
    t = (RACINE / chemin).read_text(encoding='utf-8', errors='ignore')
    t = re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>|<!--[\s\S]*?-->', ' ', t)
    t = re.sub(r'<[^>]+>', ' ', t)
    return set(re.findall(r'[^\W\d_]{3,}', t.lower()))


def part_commune(chemins, graine=331):
    """La part moyenne des mots de chaque page présents dans au moins 80 % des pages du groupe (échantillon de 60 pages au plus)."""
    if len(chemins) < 5:
        return None
    ech = sorted(Random(graine).sample(chemins, min(60, len(chemins))))
    mots = [texte_mots(c) for c in ech]
    compte = Counter(m for s in mots for m in s)
    commun = {m for m, n in compte.items() if n >= 0.8 * len(ech)}
    parts = [len(s & commun) / len(s) for s in mots if s]
    return round(sum(parts) / len(parts), 3) if parts else None


def main():
    fichiers_ = fichiers()
    map_pages, map_images = sitemap('sitemap.xml')
    pdf_pages, _ = sitemap('sitemap-pdf.xml')
    toutes_map = map_pages | pdf_pages
    par_type, par_sous = defaultdict(list), defaultdict(list)
    for f in fichiers_:
        t, s = type_de(f)
        par_type[t].append(f)
        par_sous[(t, s)].append(f)
    urls_fichiers = {url_de(f) for f in fichiers_}
    hors_fichiers = sorted(u for u in toutes_map if u not in urls_fichiers and not any(u == url_de(f) or u == url_de(f).rstrip('/') for f in fichiers_))
    rapport = {'site': SITE, 'fichiers_suivis': len(fichiers_), 'urls_sitemap_xml': len(map_pages), 'urls_sitemap_pdf': len(pdf_pages), 'images_dans_sitemap_xml': map_images, 'types': [], 'sitemap_sans_fichier': hors_fichiers[:20]}
    for t in ['pages HTML éditoriales', 'pages générées', 'PDF', 'DOCX', 'JSON / CSV', 'images', 'autres']:
        sous = [(s, fs) for (tt, s), fs in sorted(par_sous.items(), key=lambda kv: -len(kv[1])) if tt == t]
        ligne = {'type': t, 'nombre': len(par_type[t]), 'dans_le_sitemap': sum(1 for f in par_type[t] if url_de(f) in toutes_map), 'sous_types': []}
        for s, fs in sous:
            ex = [url_de(f) for f in sorted(fs)[:5]]
            sub = {'sous_type': s, 'nombre': len(fs), 'dans_le_sitemap': sum(1 for f in fs if url_de(f) in toutes_map), 'exemples': ex}
            if t == 'pages générées':
                html = [f for f in fs if f.endswith('.html')]
                par_langue = defaultdict(list) # un groupe par dossier de langue : des mots de langues différentes ne se recoupent pas
                for f in html:
                    par_langue[f.split('/')[0] if re.match(r'^(en|es|th|ja|it|de|zh|ru|pt|hi|fr)/', f) else '.'].append(f)
                parts = {k: part_commune(v) for k, v in par_langue.items()}
                valeurs = [v for v in parts.values() if v is not None]
                sub['part_du_texte_commune_au_gabarit'] = round(sum(valeurs) / len(valeurs), 3) if valeurs else None
                sub['part_par_langue'] = parts
            ligne['sous_types'].append(sub)
        rapport['types'].append(ligne)
    if '--json' in sys.argv:
        print(json.dumps(rapport, ensure_ascii=False, indent=1)); return
    print(f"Le site publie {rapport['fichiers_suivis']} fichiers suivis par git (donc autant d'URL servies par GitHub Pages, .nojekyll).")
    print(f"sitemap.xml : {rapport['urls_sitemap_xml']} pages et {rapport['images_dans_sitemap_xml']} images ; sitemap-pdf.xml : {rapport['urls_sitemap_pdf']} PDF.")
    print()
    print('| Type | URL | dans le sitemap | exemples |')
    print('|:---|---:|---:|:---|')
    for t in rapport['types']:
        print(f"| **{t['type']}** | {t['nombre']} | {t['dans_le_sitemap']} | |")
        for s in t['sous_types']:
            part = s.get('part_du_texte_commune_au_gabarit')
            note = f" ; texte commun au gabarit : {round(part * 100)} %" if part is not None else ''
            print(f"| &nbsp;&nbsp;{s['sous_type']} | {s['nombre']} | {s['dans_le_sitemap']} | {'<br>'.join(s['exemples'][:5])}{note} |")
    if hors_fichiers:
        print(f"\nDans le sitemap sans fichier du même nom ({len(hors_fichiers)}) : {', '.join(hors_fichiers[:5])}")


if __name__ == '__main__':
    main()
