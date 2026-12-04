#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Anibal Edelberto Amiot
# Date des travaux : 4 décembre 2026
"""check_liens_doi.py — tableau DOI ↔ page du site (prompt 375, phase 1 et phase 4). LECTURE SEULE : aucune écriture sur Zenodo, aucun jeton.

Sources : le relevé des versions de l'auteur sur Zenodo (data/zenodo/brut/<date>/depositions-auteur.json, pris par l'API en lecture),
research/status.json (les DOI du registre, par research_id), data/travaux.json (page dédiée `page`), data/resumes.json (pages /travaux/<id>.html).

Usage : python3 tools/check_liens_doi.py              tableau (Markdown) et écarts ; code de sortie 1 s'il y a un écart
        python3 tools/check_liens_doi.py --en-ligne   répond-il 200 en ligne (adresse du site portée par les enregistrements) ?
        python3 tools/check_liens_doi.py --md FICHIER écrit le tableau
"""
import glob, json, os, re, sys, urllib.request

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://anibal-amiot.com'
lire = lambda f: json.load(open(os.path.join(RACINE, f), encoding='utf-8'))

def dernier_releve():
    fs = sorted(glob.glob(os.path.join(RACINE, 'data/zenodo/brut/*/depositions-auteur.json')))
    if not fs: sys.exit('Aucun relevé data/zenodo/brut/<date>/depositions-auteur.json')
    return json.load(open(fs[-1], encoding='utf-8'))

def canonique(chemin):
    p = os.path.join(RACINE, chemin)
    if not os.path.exists(p): return None
    m = re.search(r'<link rel="canonical" href="([^"]*)"', open(p, encoding='utf-8').read())
    return m.group(1) if m else None

def repond(url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'check_liens_doi'})
        with urllib.request.urlopen(req, timeout=20) as r: return r.status
    except Exception as e:
        return getattr(e, 'code', None) or 0

def ecrire_plan(fichier, a_lier):
    L = ["# Plan de modification des enregistrements Zenodo — liens vers les pages du site (prompt 375, phase 2)", "",
         "**Aucune écriture n'a été faite.** Chaque enregistrement ne sera modifié qu'après un « applique » de l'auteur qui le nomme. Seuls `related_identifiers` et `description` changent ; titre, auteur, ORCID, affiliation, licence, fichiers, mots-clés, autres relations et déclaration d'usage de l'IA restent tels quels. Le DOI ne change pas et aucune version n'est créée.", "",
         "Relation ajoutée : `isDocumentedBy` (schéma `url`, type `other`) vers la page du site ; si Zenodo la refuse, `isDescribedBy`. Les deux lignes de description (FR et EN) ne sont ajoutées que si la description ne cite pas déjà l'adresse d'une page de travail ou de code du site.", ""]
    for w, d, url, deja in a_lier:
        L += [f"## {w['title'][:90]} — version {d['version']} (DOI 10.5281/zenodo.{d['id']}, concept {w['doi'].split('zenodo.')[1]})", "",
              "`related_identifiers` — ajout :", "```diff", f'+ {{"identifier": "{url}", "relation": "isDocumentedBy", "scheme": "url", "resource_type": "other"}}', "```", ""]
        if deja: L += ["`description` : inchangée (elle cite déjà une page du site).", ""]
        else: L += ["`description` — ajout en fin :", "```diff", f"+ <p>Page de présentation sur le site de l'auteur : <a href=\"{url}\">{url}</a></p>", f"+ <p>Presentation page on the author's website: <a href=\"{url}\">{url}</a></p>", "```", ""]
    open(fichier, 'w', encoding='utf-8').write('\n'.join(L) + '\n')

def main():
    en_ligne = '--en-ligne' in sys.argv
    sortie = sys.argv[sys.argv.index('--md') + 1] if '--md' in sys.argv else None
    rel = dernier_releve()
    st = lire('research/status.json')['works']
    trav = {d.get('research_id'): d for d in lire('data/travaux.json')['depots'] if d.get('research_id')}
    res = {t['id']: t for t in lire('data/resumes.json')['travaux']}
    par_doi_res = {}
    for t in res.values():
        for k in ('doi_concept', 'doi_version', 'doi_derniere_version'):
            if t.get(k): par_doi_res.setdefault(t[k].split('zenodo.')[1], t['id'])
    par_concept = {}
    for d in rel['depots']: par_concept.setdefault(d['conceptrecid'], []).append(d)
    ecarts, lignes, a_lier = [], [], []
    vus = set()
    for w in st:
        if not w.get('doi'): continue
        c = w['doi'].split('zenodo.')[1]; vus.add(c)
        versions = par_concept.get(c)
        if w.get('superseded_by'):  # ancienne fiche : renvoie vers la fiche principale, sans page propre
            if not versions: ecarts.append(f"{w['id']} : concept {c} absent du relevé Zenodo")
            lignes.append((w['doi'], w.get('version_doi', ''), w['title'][:70], (versions[-1]['version'] if versions else ''), (versions[-1]['license'] if versions else ''), f"voir {w['superseded_by']}", 'ancienne fiche')); continue
        if not versions:
            ecarts.append(f"{w['id']} : concept {c} absent du relevé Zenodo"); continue
        publiees = sorted((v for v in versions if v['state'] == 'done'), key=lambda v: (v['publication_date'], v['id']))
        derniere = publiees[-1]
        vd = (w.get('version_doi') or '').split('zenodo.')[-1]
        if vd and str(derniere['id']) != vd:
            ecarts.append(f"{w['id']} : registre version {vd}, dernière version publiée sur Zenodo {derniere['id']} ({derniere['version']})")
        rid = w['id']; r = par_doi_res.get(c) or par_doi_res.get(vd)
        page_res = f'travaux/{r}.html' if r and os.path.exists(os.path.join(RACINE, f'travaux/{r}.html')) else None
        page_dediee = trav.get(rid, {}).get('page')
        page_dediee = f'travaux/{page_dediee}/index.html' if page_dediee and os.path.exists(os.path.join(RACINE, f'travaux/{page_dediee}/index.html')) else None
        pages = [p for p in (page_res, page_dediee) if p]
        def cite(page):
            if not page: return None
            u = canonique(page) or f'{SITE}/{page}'
            return u in [x.get('identifier') for x in derniere['related_identifiers']] or u in derniere['description']
        l_res, l_ded = cite(page_res), cite(page_dediee)
        if not pages: etat = 'page manquante'
        elif page_res and not l_res: etat = 'à lier (résumé)' + (' ; page historique liée' if l_ded else '')
        else: etat = 'déjà liée'
        if page_res and not l_res: a_lier.append((w, derniere, canonique(page_res) or f'{SITE}/{page_res}', bool(re.search(r'anibal-amiot\.com/(travaux|code)/', derniere['description']))))
        if pages and en_ligne:
            for p in pages:
                u = canonique(p) or f'{SITE}/{p}'
                s = repond(u)
                if s != 200: ecarts.append(f"{w['id']} : {u} répond {s}")
        lignes.append((w['doi'], w.get('version_doi', ''), w['title'][:70], derniere['version'], derniere['license'], ' ; '.join(f'/{p}' for p in pages) or '—', etat))
        if not page_res: ecarts.append(f"{w['id']} : pas de page /travaux/<id>.html (résumé) pour le concept {c}")
    for c, vs in par_concept.items():
        if c not in vus: ecarts.append(f"concept Zenodo {c} ({vs[0]['title'][:50]}…) : absent de research/status.json")
    out = ['| Concept (toutes versions) | Dernière version | Titre | Version | Licence | Page(s) du site | État |', '|---|---|---|---|---|---|---|']
    out += ['| ' + ' | '.join('' if x is None else str(x) for x in l) + ' |' for l in lignes]
    texte = '\n'.join(out)
    if sortie: open(sortie, 'w', encoding='utf-8').write(texte + '\n')
    print(texte)
    print()
    for e in ecarts: print('ÉCART', e)
    print(f"{len(lignes)} concepts, {len(ecarts)} écart(s).")
    if '--plan' in sys.argv: ecrire_plan(sys.argv[sys.argv.index('--plan') + 1], a_lier)
    sys.exit(1 if ecarts else 0)

main()
