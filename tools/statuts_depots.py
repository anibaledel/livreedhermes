#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Anibal Edelberto Amiot
# Date des travaux : 4 décembre 2026
"""statuts_depots.py — tableau « dépôt / soumission » de tous les travaux (prompt 383). LECTURE SEULE : rien n'est écrit sur Zenodo.

Sources : data/resumes.json (les travaux), research/status.json (les concepts Zenodo du registre), data/zenodo/depots.json (l'instantané des fiches),
soumissions.json (les soumissions relevées, avec leur source), registre interne tenu hors du dépôt. Un fait absent de ces sources est écrit « inconnu — à demander à Anibal ».
Sortie : statuts-depots-soumissions.md et .csv, dans le dossier du registre interne.
Dossier du registre interne (hors dépôt, non publié) : variable d'environnement REGISTRE_INTERNE, sinon ~/registre-interne/.
Ce dossier doit contenir soumissions.json ; le script s'arrête avec un message s'il est absent.
Usage : python3 tools/statuts_depots.py
"""
import csv, json, os, re

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INTERNE = os.path.expanduser(os.environ.get('REGISTRE_INTERNE') or '~/registre-interne')
lire = lambda f: json.load(open(os.path.join(R, f), encoding='utf-8'))
INCONNU = "inconnu — à demander à Anibal"
SITE = 'https://anibal-amiot.com'

res = lire('data/resumes.json')['travaux']
st = {w['doi'].split('zenodo.')[1]: w for w in lire('research/status.json')['works'] if w.get('doi')}
fiches = {}
for f in sorted(lire('data/zenodo/depots.json')['depots'], key=lambda f: (f.get('publication_date') or '', f.get('id_version') or 0)):
    if f.get('conceptDoi'): fiches[str(f['conceptDoi']).split('zenodo.')[-1]] = f   # la dernière version publiée de chaque concept
# enregistrements dont le lien vers la page du site a été écrit sur Zenodo le 4 déc. 2026 (docs/zenodo/liens-site-APPLIQUE.md, fiche-24808801-APPLIQUE.md, fiche-23184828-APPLIQUE.md)
LIES = {'23189276', '24508470', '24594128', '24689476', '24631961', '23986406', '22986645', '24714921', '24710144', '24808801', '23184828'}
if not os.path.exists(os.path.join(INTERNE, 'soumissions.json')):
    sys.exit(f"registre interne introuvable : {os.path.join(INTERNE, 'soumissions.json')} (définir REGISTRE_INTERNE)")
sou = json.load(open(os.path.join(INTERNE, 'soumissions.json'), encoding='utf-8'))['travaux']

# Prêt à soumettre ? : (valeur, raison en une phrase) — jugement fondé sur les sources du dépôt, « à vérifier » quand elles ne tranchent pas
PRET = {
 'note-jma-demi-decalage': ('déjà resoumis', "version révisée reçue par la revue le 28 nov. 2026 ; en attente de décision."),
 'croix-ansee-mm': ('déjà soumis', "en cours d'évaluation (avec l'éditeur depuis le 17 nov. 2026) ; révision due le 6 déc. 2026."),
 'article-v017': ('à vérifier', "manuscrit v0.30 « prêt à soumettre » d'après l'auteur ; version anonymisée, supplément et lettre à confirmer."),
 'unified-patterns-v219': ('non', "version 2.20 déposée sur Zenodo le 5 nov. 2026 (la 2.19 y est conservée) ; l'article soumis est le v0.30, distinct."),
 'croix-ansee-article': ('non', "version de protocole (révision 223) soumise à la RPM puis retirée ; texte déposé sur Zenodo (CC BY 4.0), typé Preprint ; pas de soumission en cours."),
 'doublement-modulo-n': ('non', "manuscrits V3 ; littérature, harmonisation I à IV et contrôle de la frontière de nouveauté restent à faire (état du 1ᵉʳ oct. 2026)."),
 'log-concavite-hauteur-exacte': ('non', "théorème « pour h assez grand » sans h₀ explicite, non relu par un spécialiste ; deux PDF (29 et 31 pages) à départager."),
 'sous-ensembles-negation-doublement': ('non', "jeu de données et programme ; la suite en ligne associée a été retirée."),
 'axes-lignes-nodales': ('non', "texte sans date ni statut, script de reproduction non fourni, aucune mesure physique."),
 'vocabulaire-des-axes': ('à vérifier', "PDF v1.1 de neuf pages ; statut de publication et scripts de vérification non fournis."),
 'equilibre-regional-dossier-52': ('non', "dossier de travail du 30 oct. 2026 ; modifications non intégrées aux articles."),
 'compte-rendu-septembre-2026': ('non', "rapport d'étape, pas un article."),
 'carter-grids': ('non', "trois refus d'ePrint en septembre 2026 ; pas de dépôt Zenodo."),
 'scripts-unified': ('sans objet', "dépôt de scripts, à citer avec la soumission (v1.1, 10.5281/zenodo.24808801)."),
}
DEFAUT = ('à vérifier', "aucune soumission connue ; texte final anglais, version anonymisée, supplément et lettre : non vérifiés ici.")

def fiche_de(t):
    c = (t.get('doi_concept') or '').split('zenodo.')[-1]
    return fiches.get(c) if c else None

def texte_depose(f):
    if not f: return 'aucun dépôt Zenodo dans l\'instantané' 
    ex = [x['nom'] for x in f.get('fichiers', [])]
    txt = [n for n in ex if re.search(r'\.(pdf|md|docx|tex)$', n, re.I) and not re.search(r'^(README|LISEZMOI)', n, re.I)]
    code = [n for n in ex if re.search(r'\.(py|js|mjs|zip|csv|json|npz)$', n, re.I)]
    if txt: return 'oui : ' + ', '.join(txt[:4]) + (' …' if len(txt) > 4 else '')
    if code: return 'non : seulement code ou données (' + ', '.join(code[:2]) + (' …' if len(code) > 2 else '') + ')'
    return 'non'

def soum(id):
    s = sou.get(id)
    if not s: return INCONNU + " (aucune trace dans le dépôt ni dans la boîte lue)"
    return ' | '.join(f"{x['revue']} — id. {x['identifiant']} — {x['statut']}" for x in s)

def source_soum(id):
    s = sou.get(id)
    if not s: return ''
    return ' | '.join(f"{f['date']} : {f['source']}" for x in s for f in x['faits'])

def page(t):
    u = f"{SITE}/travaux/{t['id']}.html"
    f = fiche_de(t)
    if not f and (t.get('doi_version') or '').split('zenodo.')[-1] in LIES: return u, 'lien en place (écrit sur Zenodo le 4 déc. 2026)'
    if not f: return u, ('sans dépôt Zenodo' if not (t.get('doi_concept')) else 'lien à poser (fiche absente de l\'instantané du 4 déc.)')
    if str(f['versionDoi_reel']).split('zenodo.')[-1] in LIES: return u, 'lien en place (écrit sur Zenodo le 4 déc. 2026)'
    texte = json.dumps(f.get('oeuvres_liees', []), ensure_ascii=False) + f.get('description_html', '')
    return u, ('lien en place (la fiche cite la page du site)' if (u in texte or t['id'] in texte) else 'lien à poser (fiche Zenodo ne cite pas cette page ; non demandé ou non applicable)')


STATIQUE = """
## Les cinq archives du dossier « synthèse » (prompt 383, §2)

Seules les archives que CC a reçues le 4 déc. ont pu être comparées aux fiches Zenodo par empreinte (MD5 de la fiche publique contre le fichier reçu). Les autres sont signalées « non reçue ».

| Archive | Déposée sur Zenodo ? DOI | Contenu identique à la fiche ? | Écart de version ou de licence |
|---|---|---|---|
| 01-Protocole-général-rév220 | **non sous ce numéro** : les versions du concept 23269974 sont 1.0 (9 oct.), 1.1, 1.2, 3.0, 3.3, 3.4, 222 (31 oct.), 223 (5 nov., 10.5281/zenodo.23978781) et 223.1 (1ᵉʳ déc., 10.5281/zenodo.24706412) | non reçue ici : non vérifiable | les versions 1.0 et 223 sont typées **Software** sous CC BY 4.0 ; la 223.1 est typée **Preprint** (CC BY 4.0) |
| Dépôt de code 24706381 | oui : 10.5281/zenodo.24706382 (version 1.0.0, 1ᵉʳ déc. 2026, AGPL-3.0-only) | l'archive publique a été téléchargée et rejouée (audit, v3.5, construction, fibres) ; l'archive locale de l'auteur n'a pas été reçue | `verifie_temoins.py` annonce « fichier de témoins introuvable » dans l'archive publique |
| Note sur le doublement (papiers I à IV) | oui : 10.5281/zenodo.23102045 (version 1.1.1, 2 oct. 2026, CC BY 4.0) ; concept 23088601 | **non** : les PDF et TeX V3 reçus, le README, `references.bib` et `verify_doublement_polynomials.py` ont des empreintes différentes de ceux de la fiche ; identiques : le CSV et `verify_doublement_structure.py` | à vérifier : les manuscrits reçus ne sont pas ceux de la version 1.1.1 déposée |
| Log-concavité (papier V) | oui : 10.5281/zenodo.23102265 (version 1.0.0, 2 oct. 2026) ; concept 23102264 | **oui** pour 11 fichiers sur 12 (le PDF de 31 pages, le TeX, le code, les journaux : mêmes empreintes) ; le README diffère | **licence** : le `.zenodo.json` et le README reçus disent CC BY-NC 4.0 pour le texte, la fiche publiée dit **CC BY 4.0** |
| Sous-ensembles fermés | deux objets : le jeu de données 10.5281/zenodo.22991227 (1.0, 27 sept., CC BY 4.0) ; et le papier IV « Forward-Closed Subsets » dans la note sur le doublement (ligne ci-dessus) | `a400466.py` et le fichier b de la fiche publique ont été téléchargés et rejoués : mêmes termes ; l'archive locale n'a pas été reçue | le programme cite encore une référence de suite en ligne retirée (comparaison : copie du site modifiée) |

## Cas à documenter (prompt 383, §3)

- **« The Ansate Cross: Even-Order Realisation and Singly Even Colour Symmetry »** : concept 23269974, version 24706412 (révision 223.1, 1ᵉʳ déc. 2026), CC BY 4.0, en français et en anglais (PDF et Markdown), typée Preprint. **Soumis à une revue ?** Non actuellement : d'après l'auteur (4 déc. 2026), c'est une version de protocole soumise à la RPM (en portugais) puis retirée (retrait demandé le 23 oct. 2026). Le manuscrit en évaluation à Mathematics Magazine est la v3.5, qui est un autre texte.
- **Version 3.5 de la croix ansée (ordre 6)** : Mathematics Magazine, Ms. No. MATHMAG-D-26-00372R1 (soumission 262890732). Dernière confirmation trouvée : 17 nov. 2026 (« avec l'éditeur ») ; le bureau demande le 18 nov. de continuer sur l'autre fil. Aucun message plus récent. Révision due le 6 déc. 2026 ; l'auteur demande l'examen du 9 déc.
- **Note de la demi-période** : refusée en l'état par le Journal of Mathematics and the Arts le 22 nov. 2026 (éditrice Joy Ko), resoumission bienvenue avant le 21 mai 2027. **Incohérence avec le prompt** : la boîte montre une version révisée reçue le **28 nov. 2026** sous le même identifiant 267148025, et la lettre de réponse point par point envoyée le même jour ; aucune décision lue depuis. Dépôt de code v4.0 = 10.5281/zenodo.24594128 (concept 22862110).
- **Papier V (log-concavité)** : la fiche contient le PDF de **31 pages** (même empreinte que le fichier reçu). Le PDF de 29 pages n'a pas été reçu ; il n'est donc pas celui du dépôt.
- **Note stéganographique (Carter Grids)** : trois soumissions à l'IACR ePrint (xxxx/111584, xxxx/111673, xxxx/111675), toutes refusées (10, 13 et 14 sept. 2026) ; pas de dépôt Zenodo ni de page de résumé au site au-delà de la page `carter-grids`. Le PDF français sans accents est signalé au 380 et n'est pas corrigé.
- **Moiré** : 10.5281/zenodo.22967584, version 1.0.1, prépublication CC BY 4.0, PDF et sources déposés ; aucune soumission connue.
- **One Object** : 10.5281/zenodo.22986529, version 1.4.0, prépublication CC BY 4.0 (texte et code) ; aucune soumission connue.
- **Geo Pad** : note 10.5281/zenodo.24708406 (version 4, CC BY 4.0, typée « Other ») et code 10.5281/zenodo.24708069 (version 1.0.7, AGPL-3.0-only) ; aucune soumission connue.
- **Brouillon Aries** : non soumis, non publié ; aucune page créée.

## Résumé en dix lignes

1. **Déjà soumis** : la note du demi-décalage (JMA, resoumise le 28 nov. 2026) et la croix ansée v3.5 (Mathematics Magazine, avec l'éditeur depuis le 17 nov.).
2. **Prêt à soumettre** : l'article « From Ansate Crosses to Unified Patterns » v0.30, « prêt à soumettre » selon l'auteur, mais version anonymisée, supplément et lettre à confirmer ; aucun autre travail n'est donné comme prêt.
3. **Manquent pour presque tous les autres** : texte final anglais, version anonymisée, supplément et lettre ; aucune soumission connue pour 20 travaux (« inconnu — à demander à Anibal »).
4. **Précision de l'auteur (4 déc. 2026)** : seule la croix ansée v3.5 est soumise (Mathematics Magazine) ; la révision 223 est un protocole soumis à la RPM puis retiré, donc non soumis.
5. **Incohérence 2** : le prompt dit la note JMA refusée ; la boîte montre une version révisée reçue le 28 nov.
6. **Incohérence 3** : papier V : la fiche est en CC BY 4.0, ses fichiers sources disent CC BY-NC 4.0.
7. **Incohérence 4** : les manuscrits V3 du doublement reçus ne sont pas ceux de la version 1.1.1 déposée (empreintes différentes).
8. **Incohérence 5** : retrait RPM demandé le 23 oct. ; confirmation non lue. Trois refus d'ePrint (stéganographie) en septembre.
9. **Typage** : les versions 1.0 et 223 du concept 23269974 sont typées Software sous CC BY 4.0 ; la 223.1 est typée Preprint.
10. **À demander à Anibal** : toutes les soumissions non trouvées (la recherche dans la boîte porte sur les revues et plateformes citées, elle n'est pas exhaustive) ; l'état de l'archive 01-Protocole-général-rév220.
"""

lignes = []
for t in res:
    f = fiche_de(t); u, lien = page(t)
    w = st.get((t.get('doi_concept') or '').split('zenodo.')[-1])
    pret = PRET.get(t['id'], DEFAUT)
    lignes.append({
      'portee': 'travail', 'id': t['id'],
      'titre_fiche': f['titre'] if f else (w['title'] + ' (registre ; fiche absente de l\'instantané)' if w else '—'), 'titre_site': t['titre']['fr'],
      'doi_concept': t.get('doi_concept') or '—', 'doi_derniere_version': (f['versionDoi_reel'] if f else (w.get('version_doi') if w else None) or t.get('doi_version') or '—'),
      'version': (f['version'] if f and f.get('version') else (w['version'] if (not f and w) else '—')), 'date': (f['publication_date'] if f else (w['date'] if w else '—')), 'licence': (f['licence'] if f else (w['license'] if w else '—')), 'type': (f.get('type', '—') if f else (w['type'] if w else '—')),
      'texte_depose': texte_depose(f), 'soumis': soum(t['id']), 'source_soumission': source_soum(t['id']),
      'page': u, 'lien_doi_page': lien, 'pret': pret[0], 'raison': pret[1]})

# concepts Zenodo du registre sans travail propre
vus = {(t.get('doi_concept') or '').split('zenodo.')[-1] for t in res}
for c, w in st.items():
    if c in vus: continue
    f = fiches.get(c)
    ancienne = w.get('superseded_by')
    lignes.append({
      'portee': 'concept Zenodo' + (' (ancienne fiche)' if ancienne else ''), 'id': w['id'],
      'titre_fiche': (f['titre'] if f else w['title']), 'titre_site': (f"voir {ancienne}" if ancienne else '—'),
      'doi_concept': w['doi'], 'doi_derniere_version': (f['versionDoi_reel'] if f else w.get('version_doi', '—')),
      'version': (f['version'] if f and f.get('version') else '—'), 'date': (f['publication_date'] if f else '—'), 'licence': (f['licence'] if f else '—'), 'type': (f.get('type', '—') if f else '—'),
      'texte_depose': texte_depose(f), 'soumis': INCONNU + " (aucune trace)", 'source_soumission': '',
      'page': ('—' if ancienne else f"{SITE}/travaux/"), 'lien_doi_page': ('renvoie vers la fiche principale' if ancienne else 'à vérifier'), 'pret': 'sans objet' if ancienne else DEFAUT[0], 'raison': ('ancienne fiche, conservée telle que publiée' if ancienne else DEFAUT[1])})

COLS = ['portee', 'id', 'titre_fiche', 'titre_site', 'doi_concept', 'doi_derniere_version', 'version', 'date', 'licence', 'type', 'texte_depose', 'soumis', 'source_soumission', 'page', 'lien_doi_page', 'pret', 'raison']
with open(os.path.join(INTERNE, 'statuts-depots-soumissions.csv'), 'w', encoding='utf-8', newline='') as o:
    w = csv.DictWriter(o, fieldnames=COLS); w.writeheader(); w.writerows(lignes)
print(len(lignes), 'lignes ;', sum(1 for l in lignes if l['portee'] == 'travail'), 'travaux')
json.dump(lignes, open('/tmp/statuts_lignes.json', 'w'), ensure_ascii=False)

def md():
    o = ["# Tableau dépôt / soumission des travaux (prompt 383) — 4 déc. 2026", "",
         "Lecture seule : aucune écriture Zenodo, rien déduit. « Soumis ? » ne s'appuie que sur les messages de la boîte de réception de l'auteur (revues, ePrint, RPM) et sur les fichiers du dépôt ; sources et dates dans la colonne ou dans `data/soumissions.json`. Sans source : « inconnu — à demander à Anibal ». La recherche dans la boîte n'est pas exhaustive. « Prêt à soumettre ? » est un jugement fondé sur les mêmes sources (texte final anglais, version anonymisée, supplément, lettre).", "",
         "Fichier CSV : `statuts-depots-soumissions.csv` (mêmes lignes, une colonne de plus pour les sources).", ""]
    for portee in ('travail', 'concept'):
        o += ["## " + ("Les 28 travaux de /travaux/" if portee == 'travail' else "Concepts Zenodo du registre sans page de travail propre"), "",
              "| # | 1. Titre de la fiche Zenodo / titre du site | 2. DOI de concept · dernière version · n° et date · licence · type | 3. Texte déposé ? | 4. Soumis à une revue ? | 5. Page du site · lien DOI ↔ page | 6. Prêt à soumettre ? |", "|---|---|---|---|---|---|---|"]
        n = 0
        for l in lignes:
            if not l['portee'].startswith(portee): continue
            n += 1
            c = lambda s: str(s).replace('|', '/')
            o.append(f"| {n} | **{c(l['titre_fiche'])}**<br>site : {c(l['titre_site'])} | {l['doi_concept']} · {l['doi_derniere_version']} · {l['version']} ({l['date']}) · {l['licence']} · {l['type']} | {c(l['texte_depose'])} | {c(l['soumis'])} | {l['page']}<br>{c(l['lien_doi_page'])} | **{l['pret']}** — {c(l['raison'])} |")
        o.append("")
    o += ["## Sources des soumissions relevées", ""]
    for id, ss in sou.items():
        for s in ss:
            o += [f"### {id} — {s['revue']} ({s['identifiant']})", f"Titre soumis : {s['titre_soumis']}.", ""]
            o += [f"- {f['date']} — {f['fait']} _(source : {f['source']})_" for f in s['faits']]
            o += [f"- **Statut** : {s['statut']}", ""]
    o.append(STATIQUE)
    open(os.path.join(INTERNE, 'statuts-depots-soumissions.md'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
md()
