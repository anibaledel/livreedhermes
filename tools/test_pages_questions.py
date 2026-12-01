#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
"""
test_pages_questions.py — les pages ciblées répondent-elles à une question dès leur titre (prompt 332), VUES COMME UN LECTEUR SANS JAVASCRIPT ?

Pour chaque page ciblée, un simple GET du HTML (celui du dépôt, ou --base URL) doit montrer :
  (1) un <title> et un <h1> ; (2) une première phrase-réponse (le premier paragraphe visible après le <h1>, d'au moins 40 caractères) ;
  (3) au moins 3 sous-titres formulés en question (<h2> ou <h3> qui finissent par « ? ») ; (4) un bloc FAQ visible (<details> de questions ou <section> « FAQ »),
  (5) un JSON-LD FAQPage dont chaque question et chaque réponse figure, à la lettre, dans le texte visible.
Rapport par page : ce qui est trouvé et ce qui manque. Avant / après : lancer avant et après les modifications des pages.

  python3 -I tools/test_pages_questions.py [--base https://anibal-amiot.com] [--json]
Code de sortie 0 si toutes les pages ciblées satisfont les cinq points, 1 sinon.
"""
import html
import json
import re
import sys
import urllib.request
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
CIBLES = [  # (page, question cible)
    ('carres-magiques-ordre-pair.html', "Comment construire un carré magique d'ordre pair (6, 12) ?"),
    ('la-livree-d-hermes.html', "Qu'est-ce qu'un carré magique solaire et comment le construire ?"),
    ('unified-patterns.html', "Comment faire un motif symétrique à partir d'une grille 12×12 ?"),
    ('galerie-patterns-unifies.html', "À quoi ressemblent les motifs unifiés d'une grille 12×12 ?"),
    ('360-calques.html', "Comment faire des tuiles et des motifs à partir d'un carré magique ?"),
    ('creation-motifs-yi-king.html', "Comment transcrire les 64 hexagrammes du Yi King en motifs ?"),
    ('telechargements.html', "Liste des 64 hexagrammes du Yi King et leur sens (page des fichiers .docx)"),
    ('lexique.html', "Chaque terme avec sa définition en une phrase"),
    ('fonds-ecran.html', "Fonds d'écran de motifs de carrés magiques"),
]


def lire(page, base):
    if base:
        with urllib.request.urlopen(f'{base.rstrip("/")}/{page}', timeout=30) as r:
            return r.read().decode('utf-8', 'replace')
    return (RACINE / page).read_text(encoding='utf-8')


def nettoie(s):
    s = re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>|<!--[\s\S]*?-->', ' ', s)
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(s)).replace(' ', ' ').replace(' ', ' ').strip()


def analyse(page, texte):
    r = {}
    m = re.search(r'<title>([\s\S]*?)</title>', texte)
    r['title'] = nettoie(m.group(1)) if m else ''
    h1 = re.search(r'<h1[^>]*>([\s\S]*?)</h1>', texte)
    r['h1'] = nettoie(h1.group(1)) if h1 else ''
    apres = texte[h1.end():] if h1 else ''
    paragraphes = [nettoie(p) for p in re.findall(r'<p[^>]*>([\s\S]*?)</p>', apres)]
    r['premiere_phrase'] = next((p for p in paragraphes if len(p) >= 40), '')
    titres = [nettoie(t) for t in re.findall(r'<h[23][^>]*>([\s\S]*?)</h[23]>', texte)]
    r['questions_en_sous_titres'] = [t for t in titres if t.endswith('?')]
    r['bloc_faq_visible'] = bool(re.search(r'<details[\s\S]*?<summary[^>]*>[^<]*\?', texte)) or bool(re.search(r'<(section|div)[^>]*(faq)[^>]*>', texte, re.I))
    visible = nettoie(texte)
    faq = []
    for bloc in re.findall(r'<script type="application/ld\+json">([\s\S]*?)</script>', texte):
        try:
            d = json.loads(bloc)
        except ValueError:
            continue
        noeuds = d.get('@graph', [d]) if isinstance(d, dict) else d
        for n in noeuds:
            if isinstance(n, dict) and n.get('@type') == 'FAQPage':
                faq += [(q.get('name', ''), (q.get('acceptedAnswer') or {}).get('text', '')) for q in n.get('mainEntity', [])]
    r['faqpage_questions'] = len(faq)
    r['faqpage_identique_au_visible'] = bool(faq) and all(nettoie(q) in visible and nettoie(a) in visible for q, a in faq)
    r['faqpage_absentes_du_visible'] = [q for q, a in faq if nettoie(q) not in visible or nettoie(a) not in visible][:3]
    return r


def main():
    base = sys.argv[sys.argv.index('--base') + 1] if '--base' in sys.argv else None
    rapport, echecs = [], 0
    for page, question in CIBLES:
        r = analyse(page, lire(page, base))
        manque = []
        if not r['title']: manque.append('title')
        if not r['h1']: manque.append('h1')
        if not r['premiere_phrase']: manque.append('première phrase')
        if len(r['questions_en_sous_titres']) < 3: manque.append(f"{len(r['questions_en_sous_titres'])} question(s) en sous-titres sur 3")
        if not r['bloc_faq_visible']: manque.append('bloc FAQ visible')
        if not r['faqpage_questions']: manque.append('JSON-LD FAQPage absent')
        elif not r['faqpage_identique_au_visible']: manque.append('JSON-LD FAQPage différent du texte visible')
        rapport.append({'page': page, 'question_cible': question, **r, 'manque': manque})
        echecs += bool(manque)
    if '--json' in sys.argv:
        print(json.dumps(rapport, ensure_ascii=False, indent=1))
    else:
        for x in rapport:
            print(f"{'OK    ' if not x['manque'] else 'ÉCART '} {x['page']}")
            print(f"        title : {x['title'][:110]}")
            print(f"        h1    : {x['h1'][:110]}")
            print(f"        1re phrase : {x['premiere_phrase'][:140]}")
            print(f"        questions en sous-titres : {len(x['questions_en_sous_titres'])} ; FAQ visible : {'oui' if x['bloc_faq_visible'] else 'non'} ; FAQPage JSON-LD : {x['faqpage_questions']} question(s), identique au visible : {'oui' if x['faqpage_identique_au_visible'] else 'non'}")
            if x['manque']:
                print(f"        manque : {' ; '.join(x['manque'])}")
        print(f"\n{len(rapport) - echecs} page(s) conformes sur {len(rapport)}.")
    sys.exit(1 if echecs else 0)


if __name__ == '__main__':
    main()
