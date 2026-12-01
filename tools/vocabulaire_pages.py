#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
"""
vocabulaire_pages.py — le vocabulaire thématique de chaque page ciblée (prompt 332) : proposition à valider, puis test.

  python3 -I tools/vocabulaire_pages.py --proposer    écrit data/vocabulaire-par-page.json : pour chaque page, les termes PRÉSENTS dans son texte visible
                                                      (proposition : « termes » = ce que la page dit déjà vraiment) et les termes ABSENTS (« a_decider » :
                                                      à vous de dire lesquels concernent vraiment la page ; ils ne sont PAS ajoutés tant que vous n'avez pas validé)
  python3 -I tools/vocabulaire_pages.py               le test : par page, termes présents / absents par rapport à data/vocabulaire-par-page.json ;
                                                      échoue si un terme annoncé (« termes ») manque au texte visible, ou si la meta description, les
                                                      mots-clés ou le JSON-LD (keywords, about) annoncent un terme du vocabulaire absent du texte visible

Aucun bloc de mots-clés caché, aucune répétition forcée : un terme est « présent » s'il apparaît, tel quel ou dans une de ses formes courantes, dans le texte visible.
"""
import html
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
FICHIER = RACINE / 'data/vocabulaire-par-page.json'
PAGES = ['carres-magiques-ordre-pair.html', 'la-livree-d-hermes.html', 'unified-patterns.html', 'galerie-patterns-unifies.html', '360-calques.html',
         'creation-motifs-yi-king.html', 'telechargements.html', 'lexique.html', 'fonds-ecran.html']

# le vocabulaire du prompt 332 : clé -> expression régulière des formes courantes (français) ; les autres langues viendront avec leur traduction validée
VOCAB = {
    'mathématiques': r'math[ée]matiq|arithm[ée]tique|arithmog[ée]om[ée]tri',
    'design': r'\bdesign\b|designer|conception',
    'codage': r'\bcod(?:age|er|e)\b|\bscript|programm|binaire',
    'art génératif': r'art g[ée]n[ée]ratif|g[ée]n[ée]ratif|g[ée]n[ér]+ [àa] partir d.une r[èe]gle|g[ée]n[ée]r[ée]s? par (?:code|script)',
    'motifs': r'\bmotifs?\b',
    'pattern équilibré / unifié': r'patterns? unifi|motifs? unifi|patterns? [ée]quilibr|grilles? [ée]quilibr|unified pattern',
    'symétrie': r'sym[ée]tri',
    'tissage': r'tissage|tisser|tiss[ée]',
    'tuilage / pavage': r'tuilage|pavage|pav[ée]|tessell?ation|tessellation',
    'tuiles': r'\btuiles?\b',
    'applications': r'\bapplications?\b|\boutils?\b',
    'Yi King': r'yi[ -]?king|i ching',
    'Chladni': r'chladni',
    'cymatique': r'cymati',
    'carrés magiques': r'carr[ée]s? magiques?',
    'grille 12×12': r'12\s?[×x]\s?12|ordre 12',
    'hexagrammes': r'hexagramm',
    'couleur / tintes': r'couleur|teinte|tricolor|bicolor|monochrom',
    'son et fréquences': r'\bson\b|sons\b|fr[ée]quenc|musique|sonor',
}


def nettoie(s):
    s = re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>|<!--[\s\S]*?-->', ' ', s)
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(s)).replace(' ', ' ').replace(' ', ' ').lower()


def contenu(page_html):
    """Le texte visible PROPRE à la page : le contenu de <main> ; l'en-tête, le pied et les tuiles de navigation, communs à toutes les pages, n'en font pas partie."""
    m = re.search(r'<main[\s\S]*?</main>', page_html)
    return m.group(0) if m else page_html


def presents(texte):
    return {k: len(re.findall(rx, texte, re.I)) for k, rx in VOCAB.items()}


def annonces(page_html):
    """Les termes que la page ANNONCE hors du texte visible : meta description, meta keywords, JSON-LD keywords / about."""
    out = []
    m = re.search(r'<meta name="description" content="([^"]*)"', page_html)
    if m: out.append(html.unescape(m.group(1)))
    m = re.search(r'<meta name="keywords" content="([^"]*)"', page_html)
    if m: out.append(html.unescape(m.group(1)))
    for bloc in re.findall(r'<script type="application/ld\+json">([\s\S]*?)</script>', page_html):
        for k in re.findall(r'"keywords"\s*:\s*(\[[^\]]*\]|"[^"]*")', bloc):
            out.append(k)
        for k in re.findall(r'"about"\s*:\s*(\{[^}]*\}|\[[^\]]*\]|"[^"]*")', bloc):
            out.append(k)
    return ' '.join(out).lower()


def main():
    proposer = '--proposer' in sys.argv
    sortie, echecs = {}, 0
    ref = json.loads(FICHIER.read_text(encoding='utf-8')) if FICHIER.exists() and not proposer else None
    for page in PAGES:
        brut = (RACINE / page).read_text(encoding='utf-8')
        pres = presents(nettoie(contenu(brut)))
        termes = [k for k, n in pres.items() if n]
        absents = [k for k, n in pres.items() if not n]
        if proposer:
            sortie[page] = {'termes': termes, 'a_decider': absents, 'occurrences': {k: pres[k] for k in termes}}
            continue
        voulus = ref['pages'][page]['termes']
        manque = [t for t in voulus if not pres.get(t)]
        # un terme du vocabulaire annoncé hors du texte visible (meta, JSON-LD) mais absent du texte visible
        ann = annonces(brut)
        annonce_absent = [k for k, rx in VOCAB.items() if re.search(rx, ann, re.I) and not pres[k]]
        print(f"{'OK    ' if not (manque or annonce_absent) else 'ÉCART '} {page}")
        print(f"        présents ({len(termes)}) : {', '.join(termes)}")
        print(f"        absents ({len(absents)}) : {', '.join(absents)}")
        if manque: print(f"        annoncés par {FICHIER.name} mais absents du texte visible : {', '.join(manque)}")
        if annonce_absent: print(f"        annoncés par la meta ou le JSON-LD mais absents du texte visible : {', '.join(annonce_absent)}")
        echecs += bool(manque or annonce_absent)
    if proposer:
        doc = {'_doc': "Proposition du prompt 332 à VALIDER. « termes » : les termes du vocabulaire que la page emploie déjà dans son texte visible (compté par tools/vocabulaire_pages.py, formes courantes en français). "
               "« a_decider » : les termes absents ; c'est à Anibal de dire lesquels concernent vraiment la page ; un terme validé doit ensuite être écrit naturellement dans le texte (description, titre, h1, introduction, alt, JSON-LD), jamais en bloc de mots-clés. "
               "Les autres langues suivront avec leur traduction.", 'vocabulaire': list(VOCAB), 'pages': sortie}
        FICHIER.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        print(f'{FICHIER.relative_to(RACINE)} écrit : {len(sortie)} pages')
        return
    print(f"\n{len(PAGES) - echecs} page(s) conformes sur {len(PAGES)}.")
    sys.exit(1 if echecs else 0)


if __name__ == '__main__':
    main()
