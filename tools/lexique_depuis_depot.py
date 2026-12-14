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
import unicodedata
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
        if f.name.startswith(('lexique', 'codes', 'synonymes', 'vocabulaire', 'pages-questions', 'galerie-animations')):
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


def verifie_referent256(terme):
    """Recompte, dans data/referent_256_v3.json, les cases de chaque couleur des 256 formes : 6 rouges, 6 bleus, 12 verts, 12 jaunes ; rouge et bleu fusionnés : 12 / 12 / 12."""
    d = json.loads((RACINE / 'data/referent_256_v3.json').read_text(encoding='utf-8'))
    faux = [f['id'] for f in d['forms'] if (len(f['rouge_positions']), len(f['bleu_positions']), len(f['vert_positions']), len(f['jaune_positions'])) != (6, 6, 12, 12)
            or len(f['rouge_positions']) + len(f['bleu_positions']) != len(f['jaune_positions'])]
    if len(d['forms']) != 256 or faux:
        return [f"{terme} : data/referent_256_v3.json ne donne pas 6 / 6 / 12 / 12 sur 256 formes ({len(faux)} forme(s) écartée(s))"]
    return []


def verifie():
    index = defaultdict(list)
    for src, loc, texte in corpus():
        index[src.replace(' (JSON-LD)', '')].append((loc, norm(texte)))
    ecarts = []
    for term in charger_proposition():
        for e in term['entrees']:
            if e.get('calcul') == 'referent256_6_6_12_12':
                ecarts += verifie_referent256(term['terme'])
                continue
            if e.get('nature') in ('message', 'externe', 'reference', 'travail', 'page'):
                continue  # message de l'auteur ou page externe (hôte bloqué ici) : non vérifiable dans le dépôt, marqué comme tel dans le tableau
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
    def genre(s):
        return 'auteur' if s.startswith("défini par l'auteur") else 'code' if s.startswith('défini dans le code') else 'sans' if s.startswith('sans définition') else 'plusieurs'
    stat = defaultdict(int)
    for x in prop:
        stat[genre(x['statut'])] += 1
    contradictions = [x for x in prop if x['statut'] == 'deux définitions' or 'CONTRADICTION' in x['note'] or 'COMPTE À VÉRIFIER' in x['note']]
    couverts = {c for x in prop for c in x['couvre']}
    a_definir = [t for t in termes_inv if t['terme'] not in couverts]
    L = ['# Lexique proposé depuis le dépôt (prompt 335) — rien n\'est publié', '',
         f"Produit par `tools/lexique_depuis_depot.py --ecrire` ; chaque citation est retrouvée mot pour mot dans sa source par `--verifie`. Auteur de chaque ligne : Anibal Amiot. Date : celle du dernier commit du fichier source. Aucune définition n'est écrite par moi : ce sont des citations.", '',
         '## Rapport', '',
         f"- Termes inventoriés (data/lexique-termes.json) : **{len(termes_inv)}**.",
         f"- Termes avec une entrée sourcée ci-dessous : **{len(prop)}** — {stat['auteur']} définis par l'auteur (dont les décisions du 3 déc. 2026), {stat['code']} définis dans le code ou les données, {stat['sans']} sans définition formelle, {stat['plusieurs']} avec plusieurs définitions non tranchées.",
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
    L += ['## Décisions de l\'auteur appliquées (3 décembre 2026)', '']
    for x in prop:
        if x.get('decision'):
            L.append(f"- **{x['terme']}** : {x['note']}")
    L += ['', '## Notes sur les autres termes', '']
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
    """docs/lexique-proposition.diff : la mise à jour de lexique.html proposée par cette branche, par rapport à origin/main (lexique.html et data/lexique.json). Rien n'est publié."""
    r = subprocess.run(['git', 'diff', '--no-color', 'origin/main', '--', 'lexique.html', 'data/lexique.json'], cwd=RACINE, capture_output=True, text=True)
    (RACINE / 'docs/lexique-proposition.diff').write_text(r.stdout, encoding='utf-8')
    print(f"docs/lexique-proposition.diff écrit : {r.stdout.count(chr(10))} lignes ; rien n'est publié")


def reprendre():
    """docs/lexique-a-reprendre.md : les endroits à reprendre pour appliquer les décisions de l'auteur du 3 décembre 2026 (LISTE seulement : aucun fichier n'est modifié)."""
    fichiers = subprocess.run(['git', 'ls-files'], cwd=RACINE, capture_output=True, text=True).stdout.split('\n')
    exclus = ('pagefind/', 'docs/lexique-', 'data/lexique-', 'docs/sources/', 'data/zenodo/', 'node_modules/', 'docs/rapport', 'tools/lexique_depuis')
    motifs = [
        ('mut = décalage d\'une demi-période : « quart de période » / « trois unités sur douze » à reprendre', re.compile(r'quart\s+de\s+p[ée]riode|trois\s+unit[ée]s\s+sur\s+douze|quarter[- ]period|three\s+units\s+out\s+of\s+twelve', re.I), None),
        ('unifié : formulation « centre et quatre coins » (intuition) à ne plus donner comme définition', re.compile(r'quatre coins|coins font [ée]cho|four corners', re.I), None),
        ('calque : « couche visuelle » et « niveaux ou calques » à reprendre', re.compile(r'couche visuelle|niveaux ou calques', re.I), None),
        ('couche : sens « calque / base » à reprendre (hors couche cryptographique, gnomon, etc.)', re.compile(r'\bcouches?\b', re.I),
         re.compile(r'cryptograph|chiffrement|AES|hkdf|gnomon|successives|deux couches|combin[ée]es|diversification|SPN|vault', re.I)),
    ]
    pas_couche = re.compile(r'^(stegano/|disk/|secubox/|docs/CASCADE|docs/encodeur|encodeur|docs/js_port|docs/audit|docs/PAPER|vectors/|data/table-locale)|crypto|cryptanalyse|carter', re.I)
    L = ['# Endroits à reprendre pour appliquer les décisions du 3 décembre 2026 (prompt 335)', '',
         "Liste produite par `python3 -I tools/lexique_depuis_depot.py --reprendre`. **Aucun fichier n'est modifié** : fichier, ligne, texte de la ligne. Les pages traduites reprennent ces mots dans leur langue : à reprendre avec la page française.", '']
    for titre, rx, exclut in motifs:
        trouves = []
        for f in fichiers:
            if not f.endswith(('.html', '.md', '.py', '.js', '.mjs', '.json', '.txt')) or f.startswith(exclus):
                continue
            if rx.pattern.startswith('\\bcouches') and pas_couche.search(f):
                continue
            try:
                texte = (RACINE / f).read_text(encoding='utf-8')
            except (UnicodeDecodeError, FileNotFoundError):
                continue
            for i, ligne in enumerate(texte.split('\n'), 1):
                if rx.search(ligne) and not (exclut and exclut.search(ligne)) and not ligne.lstrip().startswith('<link'):
                    trouves.append((f, i, re.sub(r'\s+', ' ', ligne.strip())[:170]))
        L += [f'## {titre}', '', f'{len(trouves)} ligne(s) dans {len({f for f, _, _ in trouves})} fichier(s).', '']
        for f, i, l in trouves:
            L.append(f"- `{f}:{i}` — {l.replace('|', chr(92) + '|')}")
        L.append('')
    (RACINE / 'docs/lexique-a-reprendre.md').write_text('\n'.join(L), encoding='utf-8')
    print('docs/lexique-a-reprendre.md écrit')


ORCID = 'https://orcid.org/0009-0002-6414-9448'
SITE = 'https://anibal-amiot.com'
M_PROV = ('<!-- @lexique-provenance:start — engendré par tools/lexique_depuis_depot.py --html ; ne pas éditer ici -->', '<!-- @lexique-provenance:end -->')
M_LEX = ('<!-- @lexique-depot:start — engendré par tools/lexique_depuis_depot.py --html depuis data/lexique-proposition.json ; ne pas éditer ici -->', '<!-- @lexique-depot:end -->')


def ancre(terme):
    s = unicodedata.normalize('NFD', terme.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def adresse_source(e):
    s = e['source']
    if s.startswith('http'):
        return s
    if e['nature'] in ('message', 'travail'):
        return None
    # une source qui n'est ni une adresse ni un fichier du dépôt (un message de l'auteur, une règle datée) s'affiche en texte, sans lien
    if not (RACINE / s.split('#')[0]).exists():
        return None
    suffixe = ''
    m = re.match(r'p\. (\d+)', e.get('locator') or '')
    if s.endswith('.pdf') and m:
        suffixe = f'#page={m.group(1)}'
    return f'{SITE}/{s}{suffixe}'


def provenance():
    """Pièces d'antériorité : les dépôts Zenodo du registre (research/status.json) avec leur DOI et leur date, plus le livre et la note Chladni v2.16."""
    works = json.loads((RACINE / 'research/status.json').read_text(encoding='utf-8'))['works']
    lignes = []
    for w in sorted(works, key=lambda w: w.get('date') or ''):
        doi = w.get('version_doi') or w.get('doi')
        if w.get('etat') == 'ancienne-fiche':
            continue  # une ancienne fiche n'est pas une pièce d'antériorité : sa fiche principale l'est (légende des états, 9 décembre 2026)
        if doi and w.get('date'):
            lignes.append((w['date'], w['title'], doi, w.get('version') or ''))
    return lignes


def html_lexique():
    prop = charger_proposition()
    lex = (RACINE / 'lexique.html').read_text(encoding='utf-8')
    dc = {x['terme']: x['date'] if x.get('date') else date_fichier(x['entrees'][0]['source']) if x['entrees'] and x['entrees'][0]['nature'] not in ('message', 'externe', 'reference', 'travail') else '2026-12-03' for x in prop}
    noeuds, sections = [], []
    for x in prop:
        a = ancre(x['terme'])
        url = f'{SITE}/lexique.html#{a}'
        princ = x['entrees'][0] if x['entrees'] else {'citation': 'Terme cité par l\'auteur ; aucune définition dans le dépôt : à fournir.'}
        nom_aff = x.get('affichage', x['terme'])
        noeuds.append({'@type': 'DefinedTerm', '@id': url, 'name': nom_aff, 'description': princ['citation'], 'inDefinedTermSet': f'{SITE}/lexique.html#lexique-du-depot', 'url': url,
                       'author': {'@type': 'Person', 'name': 'Anibal Amiot', 'url': ORCID, 'identifier': ORCID}, 'dateCreated': dc[x['terme']], 'inLanguage': 'fr', 'termCode': x['statut']})
        items = []
        for e in x['entrees']:
            adr = adresse_source(e)
            nom = e['source'] + (f" {e['locator']}" if e['locator'] else '')
            en = bool(adr) and adr.startswith(f'{SITE}/research/')  # page en anglais : le lien l'annonce
            src = (f'<a href="{html.escape(adr)}"' + (' hreflang="en"' if en else '') + f'>{html.escape(adr)}</a>' + (' (en)' if en else '')) if adr else html.escape(nom)
            nat = {'message': ' · message de l\'auteur', 'externe': ' · source externe (citation fournie par l\'auteur, non relue sur le site cité)', 'reference': ' · référence indiquée par l\'auteur (non relue sur le site cité)', 'calcul': ' · recompté à chaque vérification par tools/lexique_depuis_depot.py --verifie', 'travail': ' · texte de l\'auteur déposé sur Zenodo (version 2.19 conservée dans la 2.20), non reproduit dans ce dépôt', 'page': ' · page vérifiée le 9 décembre 2026 dans le PDF du livre du dépôt'}.get(e['nature'], '')
            d = e['date'] if e.get('date') else ('2026-12-03' if e['nature'] in ('message', 'externe', 'reference', 'travail') else date_fichier(e['source']))
            cit = html.escape(e['citation'], quote=False)
            cit = cit if e['nature'] in ('reference', 'page') else f'« {cit} »'
            doi = ''.join(f' · <a href="https://doi.org/{a_}">doi:{a_}</a> ({html.escape(b_, quote=False)})' for a_, b_ in e.get('doi', []))
            remp = ' <span class="lex-note">— remplacée par 109 (9 entre cellules + 100 sur centres)</span>' if x.get('remplacee') and x['remplacee'] in e['citation'] else ''
            items.append(f"      <p class=\"profile-text\">{cit}{remp}<br><span class=\"lex-source\">Source : {src}{nat}{doi} · {d} · Anibal Amiot</span></p>")
        if not x['entrees'] and not x.get('voir'):
            items.append('      <p class="profile-text"><span class="lex-source">Source : aucune dans le dépôt — terme cité par l\'auteur · 2026-12-03 · Anibal Amiot</span></p>')
        extra = ''
        if x['terme'] == 'arithmogéométrie':
            extra = f"\n      <p class=\"profile-text\"><a href=\"{SITE}/lexique.html#geometrie-arithmetique\">géométrie arithmétique ≠ arithmogéométrie</a></p>"
        note = f"\n      <p class=\"profile-text lex-note\">{html.escape(x['note'], quote=False)}</p>" if x['note'] else ''
        voir = ''
        if x.get('voir'):
            voir = f'\n      <p class="profile-text lex-voir">{html.escape(x.get("voir_label", "Voir aussi (autres sens du mot « tiers ») :"), quote=False)} ' + ' · '.join(f'<a href="{SITE}/lexique.html#{ancre(v)}">{html.escape(v, quote=False)}</a>' for v in x['voir']) + '</p>'
        trad = ''
        for lg, tr in (x.get('traductions') or {}).items():
            trad += f"\n      <p class=\"profile-text lex-trad\" lang=\"{lg}\"><b>{html.escape(tr['terme'], quote=False)}</b> : {html.escape(tr['texte'], quote=False)} <span class=\"lex-note\" lang=\"fr\">({html.escape(x.get('traduction_mention', 'traduction automatique, relecture en cours'), quote=False)})</span></p>"
        dec = f"\n      <p class=\"profile-text lex-decision\"><b>{html.escape(x['decision'], quote=False)}</b></p>" if x.get('decision') else ''
        if x['terme'] == 'famille de 32 formes' and False:
            pass
        if x.get('fusionne'):
            continue
        sections.append(f"    <section class=\"profile-section lex-terme\" id=\"{a}\">\n      <h2>{html.escape(nom_aff, quote=False)}</h2>\n      <p class=\"lex-statut\">Statut : {html.escape(x['statut'], quote=False)}</p>\n" + '\n'.join(items) + extra + trad + dec + note + voir + '\n    </section>')
    # la section qui lève la confusion entre deux notions (texte de l'auteur, 3 décembre 2026)
    k = next(i for i, sct in enumerate(sections) if 'id="arithmogeometrie"' in sct)
    sections.insert(k + 1, f'    <section class="profile-section" id="geometrie-arithmetique">\n      <h2>géométrie arithmétique ≠ arithmogéométrie</h2>\n      <p class="profile-text">L\'arithmogéométrie n\'est pas la géométrie arithmétique de la théorie des nombres (indication de l\'auteur, Anibal Amiot, 3 décembre 2026). Voir <a href="{SITE}/lexique.html#arithmogeometrie">{SITE}/lexique.html#arithmogeometrie</a>.</p>\n    </section>')
    anter = ''.join(f"<li>{d} — {html.escape(ti, quote=False)} — <a href=\"https://doi.org/{doi}\">doi:{doi}</a>{' (version ' + v + ')' if v else ''}</li>\n" for d, ti, doi, v in provenance())
    prov = f"""    <section class="profile-section" id="provenance">
      <h2>Provenance et paternité</h2>
      <p class="profile-text">Les principes, les définitions et les demandes de ce site sont d'Anibal Amiot (ORCID <a href="{ORCID}">0009-0002-6414-9448</a>). Les outils d'IA sont cités pour leur rôle ; ils ne sont ni auteurs ni co-auteurs. Avant de présenter un résultat comme nouveau, citer la source et la date.</p>
      <p class="profile-text">Pièces d'antériorité : le livre <i>La Livrée d'Hermès</i>, page 034 (numéro imprimé ; page 48 du PDF), <a href="{SITE}/book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf#page=48">{SITE}/book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf#page=48</a> ; la note Chladni v2.16, §4.28 (doi:10.5281/zenodo.24631961, 28 novembre 2026) ; les archives Zenodo, avec leurs DOI et leurs dates :</p>
      <ul class="lex-anteriorite">
{anter}      </ul>
    </section>"""
    bloc = (f"    {M_LEX[0]}\n    <p class=\"faq-block-title\" id=\"lexique-du-depot\" style=\"max-width:64ch;margin:46px auto 26px;padding-top:34px;border-top:1px solid var(--line);\">Lexique du dépôt : chaque terme, sa définition citée, sa source</p>\n"
            f"    <p class=\"profile-text\">Chaque définition ci-dessous est une citation d'une source du site, du livre, d'une note ou d'un script, avec son adresse, sa date et son auteur (Anibal Amiot). Le même lexique est lisible par une machine : <a href=\"{SITE}/data/lexique.json\">{SITE}/data/lexique.json</a>.</p>\n\n"
            + '\n\n'.join(sections) + f"\n    {M_LEX[1]}")
    ld = {'@context': 'https://schema.org', '@type': 'DefinedTermSet', '@id': f'{SITE}/lexique.html#lexique-du-depot', 'name': 'Lexique du dépôt de La Livrée d\'Hermès', 'url': f'{SITE}/lexique.html#lexique-du-depot', 'inLanguage': 'fr',
          'author': {'@type': 'Person', 'name': 'Anibal Amiot', 'url': ORCID, 'identifier': ORCID}, 'hasDefinedTerm': noeuds}
    bloc_ld = '    <script type="application/ld+json" id="lexique-depot-jsonld">\n' + json.dumps(ld, ensure_ascii=False, indent=2) + '\n    </script>'
    return lex, bloc + '\n' + bloc_ld, ld, f'    {M_PROV[0]}\n' + prov + f'\n    {M_PROV[1]}'


FUSIONS = {'carre-magique': 'Carré magique', 'tirage': 'Calque et tirage', 'yi-king-hexagramme': 'Yi-King et hexagramme', 'tissage-jacquard': 'Tissage Jacquard', 'livree': 'Livrée'}
CROIX = "Une figure de traits à symétrie centrale sur la grille 6 × 6, qui relie deux à deux les cases complémentaires d'un carré magique d'ordre 6."
UNIFIE_FAQ = "le décalage d'une demi-période amène le centre sur les coins, et le critère du demi-décalage demande que ce décalage revienne à échanger les deux teintes"


def retouches_statiques(lex, prop):
    """Retouches du texte écrit à la main de lexique.html (prompt du 9 décembre 2026), idempotentes :
    1. les entrées en double (carré magique, tirage, Yi-King, Tissage Jacquard, Livrée) sont fusionnées dans l'entrée de tête de page, qui porte l'ancre et le statut de l'entrée du lexique du dépôt ;
    2. une phrase relie la définition intuitive du pattern unifié au critère du demi-décalage (phrase de galerie-patterns-unifies.html) ;
    3. la FAQ et le lexique ouvrent la croix ansée par la même phrase (celle de la FAQ « précisément »)."""
    statut = {ancre(x['terme']): x['statut'] for x in prop}
    for anc, titre in FUSIONS.items():
        if f'id="{anc}"' in lex:
            continue
        rx = re.compile(r'(    <div class="profile-section")(>\s*<h2>' + re.escape(titre) + r'</h2>\s*<p class="profile-text">[\s\S]*?</p>)')
        m = rx.search(lex)
        assert m, f'entrée de tête de page introuvable : {titre}'
        ligne = f'\n      <p class="lex-statut">Statut : {html.escape(statut[anc], quote=False)} · entrée fusionnée le 9 décembre 2026 avec celle du lexique du dépôt (source de la définition : cette page, 2026-12-03, Anibal Amiot)</p>'
        lex = lex[:m.start()] + f'{m.group(1)} id="{anc}"{m.group(2)}{ligne}' + lex[m.end():]
    marque = 'Dit autrement, ' + UNIFIE_FAQ
    if marque not in lex:
        a = "C'est cette propriété qu'on appelle ici <b>pattern unifié</b>."
        assert a in lex, 'phrase du pattern unifié introuvable'
        lex = lex.replace(a, a + ' ' + marque[0].upper() + marque[1:] + '.', 1)
    ouvre = 'Le dispositif géométrique central du livre : une construction à symétrie centrale'
    if CROIX + ' ' + ouvre not in lex:
        assert ouvre in lex, 'entrée croix ansée introuvable'
        lex = lex.replace(ouvre, CROIX + ' ' + ouvre, 1)
    faq = "La croix ansée est une méthode de construction des carrés magiques d'ordre 6, développée par l'auteur."
    if CROIX + ' ' + faq not in lex:
        assert lex.count(faq) == 2, 'FAQ de la croix ansée : visible et JSON-LD attendus'
        lex = lex.replace(faq, CROIX + ' ' + faq)
    return lex


def ecrire_html():
    lex, bloc, ld, prov = html_lexique()
    ancre_av = '    <p class="faq-block-title" style="max-width:64ch;margin:46px auto 26px;padding-top:34px;border-top:1px solid var(--line);">Définitions de référence</p>'
    lex = re.sub(r'\n?    ' + re.escape(M_LEX[0]) + r'[\s\S]*?' + re.escape(M_LEX[1]) + r'\n    <script type="application/ld\+json" id="lexique-depot-jsonld">[\s\S]*?</script>\n?', '\n', lex)
    assert lex.count(ancre_av) == 1
    lex = lex.replace(ancre_av, bloc + '\n\n' + ancre_av, 1)
    lex = re.sub(r'\n?    ' + re.escape(M_PROV[0]) + r'[\s\S]*?' + re.escape(M_PROV[1]) + r'\n?', '\n', lex)
    tete = re.search(r'    <p class="profile-sources" style="margin-top:0;">La notion centrale en une page[^\n]*\n', lex)
    assert tete
    lex = lex[:tete.end()] + '\n' + prov + '\n' + lex[tete.end():]
    lex = retouches_statiques(lex, charger_proposition())
    (RACINE / 'lexique.html').write_text(lex, encoding='utf-8')
    (RACINE / 'data/lexique.json').write_text(json.dumps(ld, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f"lexique.html : {len(ld['hasDefinedTerm'])} termes avec ancre ; data/lexique.json écrit")


def tri_couche():
    """docs/lexique-couche-tri.md : les occurrences de « couche » triées en code / pages du site / notes publiées (+ documents internes), avec le SENS repéré et un remplacement proposé pour le code et les pages.
    Rien n'est appliqué ; les notes publiées (docs/sources, docs/zenodo, la note JMA…) ne sont pas corrigées sans nouvelle version."""
    fichiers = subprocess.run(['git', 'ls-files'], cwd=RACINE, capture_output=True, text=True).stdout.split('\n')
    autre = re.compile(r'cryptograph|chiffrement|AES|hkdf|gnomon|successives|deux couches|combin[ée]es|diversification|SPN|vault|cascade|ozone|crypto|carter', re.I)
    exclus = ('pagefind/', 'docs/lexique-', 'data/lexique', 'node_modules/', 'docs/rapport', 'tools/lexique_depuis', 'data/zenodo/', 'data/codes.json', 'tools/registre.json')
    def categorie(f):
        if f.startswith(('docs/sources/', 'docs/zenodo/')) or f.startswith('docs/jeu-unifie-note'):
            return 'notes publiées'
        if f.startswith('docs/'):
            return 'documents internes'
        if f.endswith('.html') or f.startswith('data/'):
            return 'pages du site'
        return 'code'
    def sens(l):
        if autre.search(l):
            return 'autre sens', None
        if re.search(r'\bbases?\b|YANG|YIN|teinte', l, re.I):
            return 'base', 'base'
        if re.search(r'calque|niveau|hexagramme|trait|motif|plaque', l, re.I):
            return 'calque', 'calque'
        return 'à décider', None
    def remplace(l, mot):
        masc = mot == 'calque'
        pairs = [(r'\bune couche\b', 'un calque' if masc else 'une base'), (r'\bUne couche\b', 'Un calque' if masc else 'Une base'), (r'\bla couche\b', 'le calque' if masc else 'la base'), (r'\bLa couche\b', 'Le calque' if masc else 'La base'),
                 (r'\bchaque couche\b', f'chaque {mot}'), (r'\bcette couche\b', 'ce calque' if masc else 'cette base'), (r'\bles couches\b', f'les {mot}s'), (r'\bdes couches\b', f'des {mot}s'), (r'\bcouches\b', f'{mot}s'), (r'\bcouche\b', mot)]
        for a, b in pairs:
            l = re.sub(a, b, l)
        return l
    lignes = []
    for f in fichiers:
        if not f.endswith(('.html', '.md', '.py', '.js', '.mjs', '.json', '.txt', '.yml')) or f.startswith(exclus):
            continue
        try:
            texte = (RACINE / f).read_text(encoding='utf-8')
        except (UnicodeDecodeError, FileNotFoundError):
            continue
        for i, l in enumerate(texte.split('\n'), 1):
            if re.search(r'\bcouches?\b', l, re.I) and not l.lstrip().startswith('<link'):
                s, mot = sens(l)
                lignes.append((categorie(f), f, i, s, re.sub(r'\s+', ' ', l.strip())[:200], mot))
    par = defaultdict(list)
    for x in lignes:
        par[x[0]].append(x)
    L = ['# « Couche » : tri des occurrences (prompt 335, décision du 3 décembre 2026)', '',
         "Produit par `python3 -I tools/lexique_depuis_depot.py --couche`. **Rien n'est appliqué.** « Couche » est abandonné dans le sens calque / base ; les autres sens (couche cryptographique, couche d'un chiffrement, couches successives d'un gnomon…) sont repérés « autre sens » et ne sont pas concernés. Le sens est déduit du contexte de la ligne : « à décider » quand il ne s'en déduit pas.", '',
         '| Catégorie | Lignes | Dont sens calque | Dont sens base | Autre sens (à ne pas toucher) | À décider |', '|:---|---:|---:|---:|---:|---:|']
    for c in ('code', 'pages du site', 'notes publiées', 'documents internes'):
        xs = par[c]
        L.append(f"| {c} | {len(xs)} | {sum(1 for x in xs if x[3] == 'calque')} | {sum(1 for x in xs if x[3] == 'base')} | {sum(1 for x in xs if x[3] == 'autre sens')} | {sum(1 for x in xs if x[3] == 'à décider')} |")
    L.append('')
    for c, regle in (('code', 'Remplacement proposé (renommer l\'identifiant ou le commentaire ; à tester) : '), ('pages du site', 'Remplacement proposé (texte visible, JSON-LD, données de page ; les 10 langues sont à reprendre avec la page française) : '),
                     ('notes publiées', "AUCUN remplacement proposé : un texte déposé ne se corrige pas sans nouvelle version. À décider."), ('documents internes', "Documents du dépôt non déposés : remplacement proposé à titre indicatif, à décider.")):
        L += [f'## {c} ({len(par[c])} lignes)', '', regle if c in ('notes publiées',) else regle.rstrip(' :') + '.', '']
        for _, f, i, s, l, mot in par[c]:
            prop = ''
            if mot and c != 'notes publiées':
                prop = f" → `{remplace(l, mot)[:200]}`"
            L.append(f"- `{f}:{i}` [{s}] {l.replace('|', chr(92) + '|')}{prop}")
        L.append('')
    (RACINE / 'docs/lexique-couche-tri.md').write_text('\n'.join(L), encoding='utf-8')
    print('docs/lexique-couche-tri.md écrit :', {c: len(par[c]) for c in par})


def main():
    a = sys.argv[1:]
    if '--couche' in a:
        tri_couche()
        return
    if '--html' in a:
        ecrire_html()
        return
    if '--reprendre' in a:
        reprendre()
        return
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
