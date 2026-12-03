#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
"""
lexique_depuis_depot.py — le lexique du site construit depuis ce que le dépôt contient vraiment (prompt 335). LECTURE SEULE sur le site ; n'écrit que docs/lexique-proposition.md.

  python3 -I tools/lexique_depuis_depot.py --inventaire          compte, pour chaque terme de data/lexique-termes.json, ses occurrences et ses pages
  python3 -I tools/lexique_depuis_depot.py --candidats "terme"    les phrases de définition candidates (avec source et date), pour que l'auteur ou moi choisissions
  python3 -I tools/lexique_depuis_depot.py --verifie              chaque citation de data/lexique-proposition.json figure MOT POUR MOT dans sa source (échoue sinon)
  python3 -I tools/lexique_depuis_depot.py --ecrire               écrit docs/lexique-proposition.md (tableau, contradictions, « à définir avec l'auteur »)
  python3 -I tools/lexique_depuis_depot.py --diff                 écrit docs/lexique-proposition.diff : la mise à jour proposée de lexique.html (non appliquée)

Corpus : le texte visible de toutes les pages HTML du dépôt (lexique, motifs, galeries, animations, creation-*, travaux/, articles/…), le livre français (book-viewer/*-fr.pdf, page par page),
les notes déposées et documents (docs/**/*.md, docs/sources/**), et les chaînes de data/*.json. Aucune définition n'est écrite ici : une définition est une citation d'une source du dépôt,
avec son nom de fichier (et la page du livre) et la date du dernier commit qui touche ce fichier. Statuts : « défini par l'auteur » (texte de l'auteur) / « défini dans le code ou les données »
(comportement du script) / « sans définition formelle » (le mot est employé, jamais défini) / « deux définitions » (les citer, ne pas trancher).
"""
import html
import json
import re
import subprocess
import sys
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
EXCLUS = re.compile(r'^(node_modules|pagefind|includes|\.git|\.github)/|^(fr/)?motifs/|^(forms|fr/formes)/|(hexagrams|hexagramas|esagrammi|hexagramme)/|^(en|es|th|zh|ru|pt|hi|de|it|ja)/')


def date_fichier(rel):
    r = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', rel], cwd=RACINE, capture_output=True, text=True)
    return r.stdout.strip() or 'non commité'


def texte_html(t):
    m = re.search(r'<main[^>]*>([\s\S]*?)</main>', t)
    b = m.group(1) if m else t
    b = re.sub(r'<(script|style|svg|canvas)[\s\S]*?</\1>', ' ', b)
    b = re.sub(r'</(p|li|h[1-6]|div|section|tr|dd|dt|figcaption|summary)>', '\n', b)
    b = re.sub(r'<[^>]+>', ' ', b)
    b = html.unescape(b).replace('\u00a0', ' ').replace('\u202f', ' ')
    return re.sub(r'[ \t]+', ' ', b)


def ld_textes(t):
    """Les chaînes des blocs JSON-LD (description des DefinedTerm, réponses des FAQ) : texte de l'auteur aussi, mais non visible dans <main>."""
    out = []
    for b in re.findall(r'<script type="application/ld\+json">([\s\S]*?)</script>', t):
        try:
            d = json.loads(b)
        except ValueError:
            continue

        def parcours(x):
            if isinstance(x, dict):
                for k, v in x.items():
                    if k in ('description', 'text') and isinstance(v, str) and len(v) > 40:
                        out.append(v)
                    else:
                        parcours(v)
            elif isinstance(x, list):
                for v in x:
                    parcours(v)
        parcours(d)
    return '\n'.join(out)


@lru_cache(maxsize=1)
def corpus():
    """[(source, locator, texte)] ; locator = '' ou « p. N » pour le livre."""
    c = []
    for f in sorted(RACINE.glob('**/*.html')):
        rel = str(f.relative_to(RACINE))
        if EXCLUS.search(rel) or rel in ('pour-les-agents.html', 'travaux.html', 'chiffres-et-sources.html'):
            continue  # pages ENGENDRÉES depuis des données (elles ne définissent rien) ou recopiant d'autres pages
        t = f.read_text(encoding='utf-8', errors='ignore')
        c.append((rel, '', texte_html(t)))
        ld = ld_textes(t)
        if ld:
            c.append((rel + ' (JSON-LD)', '', ld))
    # pages engendrées : UNE page représentative de chaque gabarit (leur texte d'auteur vient de scripts/generate-*.js, identique d'une page à l'autre)
    for rel in ('fr/motifs/bases-yang-h0.html', 'fr/formes/forme-001.html', 'hexagrammes/0-kun-le-receptif.html'):
        f = RACINE / rel
        if f.exists():
            c.append((rel, '', texte_html(f.read_text(encoding='utf-8', errors='ignore'))))
    # le code : l'en-tête (docstring) des scripts, où un terme est défini par ce que le script calcule
    for pat in ('tools/*.py', 'tools/*.mjs', 'docs/sources/**/scripts-article/tools/*.py', 'docs/sources/**/scripts-article/tools/*.mjs'):
        for f in sorted(RACINE.glob(pat)):
            c.append((str(f.relative_to(RACINE)), '', f.read_text(encoding='utf-8', errors='ignore')[:5000]))
    for rel in ('content-fr-source.md',):
        f = RACINE / rel
        if f.exists():
            c.append((rel, '', f.read_text(encoding='utf-8', errors='ignore')))
    pdf = RACINE / 'book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf'
    if pdf.exists():
        brut = subprocess.run(['pdftotext', str(pdf), '-'], capture_output=True, text=True).stdout
        for i, p in enumerate(brut.split('\f'), 1):
            if p.strip():
                c.append((str(pdf.relative_to(RACINE)), f'p. {i}', re.sub(r'[ \t]+', ' ', p)))
    for pat in ('docs/**/*.md', 'README.md', 'TODO-RELECTURE.md'):
        for f in sorted(RACINE.glob(pat)):
            rel = str(f.relative_to(RACINE))
            if rel.startswith(('docs/journaux', 'docs/i18n')) or 'proposition' in rel or 'rapport-alt' in rel or 'vocabulaire-images' in rel:
                continue
            c.append((rel, '', f.read_text(encoding='utf-8', errors='ignore')))
    for f in sorted((RACINE / 'data').glob('*.json')):
        if f.name.startswith(('lexique', 'resultats', 'codes', 'synonymes', 'vocabulaire', 'pages-questions', 'galerie-animations')):
            continue
        try:
            d = json.loads(f.read_text(encoding='utf-8'))
        except ValueError:
            continue
        chaines = []

        def parc(x):
            if isinstance(x, str) and len(x) > 40:
                chaines.append(x)
            elif isinstance(x, dict):
                [parc(v) for v in x.values()]
            elif isinstance(x, list):
                [parc(v) for v in x]
        parc(d)
        if chaines:
            c.append((f'data/{f.name}', '', '\n'.join(chaines)))
    return c


def termes():
    return json.loads((RACINE / 'data/lexique-termes.json').read_text(encoding='utf-8'))['termes']


def phrases(texte):
    return [p.strip() for p in re.split(r'(?<=[.!?»])\s+|\n+', texte) if len(p.strip()) > 20]


MARQUEURS = re.compile(r"\b(est|sont|désigne|désignent|appelle|appelons|appelée|appelé|nomme|nommée|signifie|définit|défini|définie|consiste|correspond|=)\b|\s:\s|\s—\s", re.I)


def inventaire(t):
    rx = re.compile('|'.join(t['motifs']), re.I)
    n = 0
    pages = defaultdict(int)
    for src, loc, texte in corpus():
        k = len(rx.findall(texte))
        if k:
            n += k
            pages[src.replace(' (JSON-LD)', '')] += k
    return n, dict(pages)


def rang(src):
    if src.startswith('lexique.html'): return 0
    if src.endswith('.pdf'): return 1
    if src.startswith('docs/sources') or src.startswith('data/'): return 2
    if src.startswith(('articles/', 'travaux/')): return 3
    return 4


def candidats(motif, limite=9):
    rx = re.compile(motif, re.I)
    out = []
    for src, loc, texte in corpus():
        for p in phrases(texte):
            if rx.search(p) and MARQUEURS.search(p):
                out.append((src, loc, p))
    vus, par_rang = set(), defaultdict(list)
    for s, l, p in out:
        if p not in vus:
            vus.add(p); par_rang[rang(s)].append((s, l, p))
    res = []
    for r in sorted(par_rang):
        res += par_rang[r][:limite if r in (0, 1) else 4]
    return res


def norm(s):
    return re.sub(r'\s+', ' ', s.replace('\u00a0', ' ').replace('\u202f', ' ')).strip()


def charger_proposition():
    return json.loads((RACINE / 'data/lexique-proposition.json').read_text(encoding='utf-8'))['termes']


def verifie():
    index = defaultdict(list)
    for src, loc, texte in corpus():
        index[src.replace(' (JSON-LD)', '')].append((loc, norm(texte)))
    ecarts = []
    for term in charger_proposition():
        for e in term['entrees']:
            blocs = index.get(e['source'], [])
            if e['locator']:
                blocs = [b for b in blocs if b[0] == e['locator']]
            if not blocs:
                ecarts.append(f"{term['terme']} : source introuvable : {e['source']} {e['locator']}")
            elif not any(norm(e['citation']) in b[1] for b in blocs):
                ecarts.append(f"{term['terme']} : citation absente de {e['source']} {e['locator']} : « {e['citation'][:90]} »")
    return ecarts


def ecrire():
    termes_inv = termes()
    prop = charger_proposition()
    stat = defaultdict(int)
    for x in prop:
        stat[x['statut']] += 1
    contradictions = [x for x in prop if x['statut'] == 'deux définitions' or 'CONTRADICTION' in x['note']]
    couverts = {c for x in prop for c in x['couvre']}
    a_definir = [t for t in termes_inv if t['terme'] not in couverts]
    L = ['# Lexique proposé depuis le dépôt (prompt 335) — rien n\'est publié', '',
         f"Produit par `tools/lexique_depuis_depot.py --ecrire` ; chaque citation est retrouvée mot pour mot dans sa source par `--verifie`. Auteur de chaque ligne : Anibal Amiot. Date : celle du dernier commit du fichier source. Aucune définition n'est écrite par moi : ce sont des citations.", '',
         '## Rapport', '',
         f"- Termes inventoriés (data/lexique-termes.json) : **{len(termes_inv)}**.",
         f"- Termes avec une entrée sourcée ci-dessous : **{len(prop)}** — {stat['défini par l\'auteur']} définis par l'auteur, {stat['défini dans le code ou les données']} définis dans le code ou les données, {stat['sans définition formelle']} sans définition formelle, {stat['deux définitions']} avec deux définitions ou plus (contradiction ou emplois différents).",
         f"- Termes inventoriés sans entrée (à définir avec l'auteur) : **{len(a_definir)}**.", '',
         '## Tableau', '', '| Terme | Statut | Définition citée | Source | Date | Auteur |', '|:---|:---|:---|:---|:---|:---|']
    for x in prop:
        for i, e in enumerate(x['entrees']):
            src = e['source'] + (f" {e['locator']}" if e['locator'] else '')
            d = date_fichier(e['source'])
            cit = e['citation'].replace('|', '\\|')
            L.append(f"| {x['terme'] if i == 0 else ''} | {x['statut'] if i == 0 else ''} | « {cit} » | `{src}` | {d} | Anibal Amiot |")
    L += ['', '## Contradictions et définitions multiples (je ne tranche pas)', '']
    for x in contradictions:
        L += [f"### {x['terme']}", '']
        for e in x['entrees']:
            L.append(f"- « {e['citation']} » — `{e['source']}{(' ' + e['locator']) if e['locator'] else ''}`")
        L += ['', x['note'], '']
    L += ['## Notes sur les autres termes', '']
    for x in prop:
        if x not in contradictions and x['note']:
            L.append(f"- **{x['terme']}** ({x['statut']}) : {x['note']}")
    L += ['', '## À définir avec l\'auteur (inventoriés, sans entrée sourcée)', '']
    for t in a_definir:
        n, pages = inventaire(t)
        L.append(f"- {t['terme']} — {n} occurrence(s), {len(pages)} page(s)")
    L += ['', '## Limites', '', "- Le livre (`book-viewer/…-fr.pdf`) est lu par `pdftotext` ; sa mise en page en colonnes peut couper une phrase : seules les citations retrouvées mot pour mot sont retenues.",
          "- Les pages engendrées de motifs, formes et hexagrammes sont représentées par UNE page de chaque gabarit.", "- Pas de calcul nouveau, pas de chiffre nouveau : les nombres renvoient aux scripts existants (Chiffres et sources).",
          "- Les calculs d'autres conversations (par exemple 76 038 144 grilles à l'ordre 18) ne sont pas repris : aucun script du dépôt ne les a reproduits."]
    (RACINE / 'docs/lexique-proposition.md').write_text('\n'.join(L) + '\n', encoding='utf-8')
    print(f"docs/lexique-proposition.md écrit : {len(prop)} entrées, {len(contradictions)} contradictions/multiples, {len(a_definir)} à définir")


AJOUTS = ('niveau', 'bases YANG, YANG-MUT, YIN, YIN-MUT', 'monochrome', 'tricolore', 'quatre miroirs', 'grammaire à six niveaux', 'code à six traits', 'bloc de 3 × 3', 'jeu unifié', 'référent 256 / 360')


def diff():
    """Proposition de mise à jour de lexique.html : un bloc « Termes du dépôt, avec leur source » avant « Définitions de référence ». Seuls les termes À UNE SEULE définition
    sourcée y entrent ; calque, couche, famille, mut, unifié, arithmogéométrie (plusieurs définitions) attendent la décision de l'auteur. lexique.html n'est pas modifié."""
    prop = {x['terme']: x for x in charger_proposition()}
    blocs = []
    for nom in AJOUTS:
        x = prop[nom]
        corps = ''.join(f"<p class=\"profile-text\">« {html.escape(e['citation'], quote=False)} » — <cite>{html.escape(e['source'])}{(' ' + e['locator']) if e['locator'] else ''}</cite>, Anibal Amiot, {date_fichier(e['source'])}.</p>\n      " for e in x['entrees'])
        blocs.append(f"    <section class=\"profile-section\">\n      <h2>{html.escape(x['terme'], quote=False)}</h2>\n      {corps.rstrip()}\n    </section>\n")
    ancre = '    <p class="faq-block-title" style="max-width:64ch;margin:46px auto 26px;padding-top:34px;border-top:1px solid var(--line);">Définitions de référence</p>'
    src = (RACINE / 'lexique.html').read_text(encoding='utf-8')
    assert src.count(ancre) == 1
    nouveau = src.replace(ancre, '    <p class="faq-block-title" style="max-width:64ch;margin:46px auto 26px;padding-top:34px;border-top:1px solid var(--line);">Termes du dépôt, avec leur source</p>\n\n' + '\n'.join(blocs) + '\n' + ancre, 1)
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        a, b = Path(d) / 'a' / 'lexique.html', Path(d) / 'b' / 'lexique.html'
        a.parent.mkdir(); b.parent.mkdir()
        a.write_text(src, encoding='utf-8'); b.write_text(nouveau, encoding='utf-8')
        r = subprocess.run(['git', 'diff', '--no-index', '--no-color', 'a/lexique.html', 'b/lexique.html'], cwd=d, capture_output=True, text=True)
    (RACINE / 'docs/lexique-proposition.diff').write_text(r.stdout.replace('a/lexique.html', 'a/lexique.html').replace('b/lexique.html', 'b/lexique.html'), encoding='utf-8')
    print(f"docs/lexique-proposition.diff écrit : {len(blocs)} termes ajoutés ; lexique.html n'est PAS modifié")


def main():
    a = sys.argv[1:]
    if '--diff' in a:
        diff()
        return
    if '--verifie' in a:
        e = verifie()
        for x in e:
            print('ÉCART', x)
        print(f"{len(e)} écart(s)." if e else 'OK    toutes les citations sont retrouvées mot pour mot dans leur source.')
        sys.exit(1 if e else 0)
    if '--ecrire' in a:
        ecrire()
        return
    if '--inventaire' in a:
        for t in termes():
            n, pages = inventaire(t)
            print(f"{t['terme']:<34} {n:>5} occ. ; {len(pages):>3} pages")
    elif '--candidats' in a:
        for s, l, p in candidats(a[a.index('--candidats') + 1]):
            print(f"[{s}{' ' + l if l else ''} · {date_fichier(s.replace(' (JSON-LD)', ''))}]\n   {p[:330]}")
    else:
        print(__doc__)


if __name__ == '__main__':
    main()
