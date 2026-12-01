#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
"""
appliquer_pages_questions.py — écrit, dans les pages ciblées du prompt 332, le titre, la description, la phrase-réponse sous le <h1>, le bloc de questions
et le JSON-LD FAQPage, d'après data/pages-questions.json. Les textes scientifiques des pages ne sont pas touchés : on remplace seulement <title> et les meta
description, et on ajoute des blocs entre des marqueurs (<!-- @reponse:start --> … et <!-- @faq:start --> …), de sorte que relancer l'outil donne le même fichier.

  python3 -I tools/appliquer_pages_questions.py [--verifie]

  --verifie : n'écrit rien ; sort en erreur si une page diffère de ce que l'outil écrirait.
Pages qui ont déjà leur bloc visible (« faq: null » avec un FAQPage ou des <details> de questions) : le JSON-LD FAQPage est RECOPIÉ du texte visible (question et
réponse à la lettre), et les questions des <summary> passent en <h3> pour être de vrais sous-titres.
"""
import html
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DONNEES = json.loads((RACINE / 'data/pages-questions.json').read_text(encoding='utf-8'))['pages']
BASE = 'https://anibal-amiot.com/'
M_REP = ('<!-- @reponse:start — engendré par tools/appliquer_pages_questions.py -->', '<!-- @reponse:end -->')
M_FAQ = ('<!-- @faq:start — engendré par tools/appliquer_pages_questions.py -->', '<!-- @faq:end -->')


def nettoie(s):
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(s)).replace(' ', ' ').strip()


def esc(s):
    return html.escape(s, quote=False)


def retire(t, m):
    return re.sub(r'(?:\n[ \t]*)?' + re.escape(m[0]) + r'[\s\S]*?' + re.escape(m[1]), '', t)


def lien(href, lib):
    h = href if href.startswith('http') else BASE + href
    return f'<a href="{h}">{esc(lib)}</a>'


def bloc_faq(faq):
    items, jl = [], []
    for e in faq:
        pr = ''.join(f'<li>{lien(h, l)}</li>' for h, l in e['preuve'])
        items.append(f'    <h3>{esc(e["q"])}</h3>\n    <p>{esc(e["a"])}</p>' + (f'\n    <ul class="preuve">{pr}</ul>' if pr else ''))
        jl.append({'@type': 'Question', 'name': nettoie(e['q']), 'acceptedAnswer': {'@type': 'Answer', 'text': nettoie(e['a'])}})
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': jl}, ensure_ascii=False, indent=2)
    return (f'\n{M_FAQ[0]}\n<section class="faq-questions" id="faq">\n    <h2>Questions fréquentes</h2>\n' + '\n'.join(items) + f'\n</section>\n<script type="application/ld+json">\n{ld}\n</script>\n{M_FAQ[1]}')


def visibles_existantes(t):
    """Questions-réponses déjà visibles : <summary>Q?<span q-mark> + <p>, ou <h2>Q?</h2> + <p>. Renvoie [(q, a_html)]."""
    r = []
    for m in re.finditer(r'<details[^>]*>\s*<summary[^>]*>(?:<h3[^>]*>)?([\s\S]*?\?)(?:</h3>)?\s*<span class="q-mark">[^<]*</span>\s*</summary>\s*<p>([\s\S]*?)</p>', t):
        r.append((nettoie(m.group(1)), m.group(2)))
    if r:
        return r
    i = t.find('Questions fréquentes')
    if i >= 0:
        for m in re.finditer(r'<h[23]>([^<]*\?)</h[23]>\s*<p>([\s\S]*?)</p>', t[i:]):
            r.append((nettoie(m.group(1)), m.group(2)))
    return r


def synchronise_faqpage(t):
    qa = visibles_existantes(t)
    if not qa:
        return t
    mains = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': nettoie(a)}} for q, a in qa]

    def maj(m):
        d = json.loads(m.group(1))
        noeuds = d['@graph'] if isinstance(d, dict) and '@graph' in d else [d]
        ok = False
        for n in noeuds:
            if isinstance(n, dict) and n.get('@type') == 'FAQPage':
                n['mainEntity'] = mains; ok = True
        if not ok:
            return m.group(0)
        return '<script type="application/ld+json">\n' + json.dumps(d, ensure_ascii=False, indent=2) + '\n</script>'
    return re.sub(r'<script type="application/ld\+json">([\s\S]*?)</script>', maj, t)


def appliquer(page, d, t):
    if d.get('titre'):
        m = re.search(r'<title>([\s\S]*?)</title>', t)
        ancien = m.group(1)
        t = t.replace(f'<title>{ancien}</title>', f'<title>{esc(d["titre"])}</title>', 1)
        for prop in ('og:title', 'twitter:title'):
            t = re.sub(r'(<meta (?:property|name)="%s" content=")[^"]*(")' % re.escape(prop), lambda x: x.group(1) + html.escape(d['titre']) + x.group(2), t, count=1)
    if d.get('description'):
        for prop in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
            t = re.sub(r'(<meta %s content=")[^"]*(")' % prop, lambda x: x.group(1) + html.escape(d['description']) + x.group(2), t, count=1)
    t = retire(t, M_REP)
    if d.get('reponse'):
        h1 = re.search(r'<h1[^>]*>[\s\S]*?</h1>', t)
        t = t[:h1.end()] + f'\n    {M_REP[0]}\n    <p class="reponse-directe">{esc(d["reponse"])}</p>\n    {M_REP[1]}' + t[h1.end():]
    t = retire(t, M_FAQ)
    if d.get('faq'):
        i = len(t[:t.rindex('</main>')].rstrip())
        t = t[:i] + bloc_faq(d['faq']) + t[i:]
    else:
        # bloc visible déjà présent : questions des <summary> en vrais sous-titres, section repérable, JSON-LD recopié du visible
        t = re.sub(r'<summary>((?:(?!</summary>)[\s\S])*?\?)<span class="q-mark">', r'<summary><h3 class="faq-q">\1</h3><span class="q-mark">', t)
        t = re.sub(r'(<(?:section|div) class="profile-section")(>\s*<h2>Questions fréquentes</h2>)', r'\1 id="faq"\2', t)
        t = synchronise_faqpage(t)
    return t


def main():
    verifie = '--verifie' in sys.argv
    ecarts = 0
    for page, d in DONNEES.items():
        f = RACINE / page
        t = f.read_text(encoding='utf-8')
        n = appliquer(page, d, t)
        if n != t:
            ecarts += 1
            if verifie:
                print(f'ÉCART {page} : différent de ce que data/pages-questions.json donnerait', file=sys.stderr)
            else:
                f.write_text(n, encoding='utf-8', newline='')
                print(f'ÉCRIT {page}')
        else:
            print(f'OK    {page}')
    sys.exit(1 if (verifie and ecarts) else 0)


if __name__ == '__main__':
    main()
