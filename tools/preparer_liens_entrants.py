#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
"""
preparer_liens_entrants.py — PRÉPARE (prompt 331, C), sans rien déposer ni modifier ailleurs, les liens entrants depuis nos propres fiches :
le tableau Zenodo (DOI / page du site / relation / texte), les déclarations Wikidata, les travaux ORCID, les lignes de pied de page, le README du dépôt.
Écrit docs/liens-entrants-propositions.md. Source : data/zenodo/depots.json (l'instantané du 30 novembre) et data/travaux.json ; les dépôts d'après l'instantané
(1er décembre) sont ajoutés à la main plus bas, marqués comme tels.

  python3 -I tools/preparer_liens_entrants.py
"""
import json
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SITE = 'https://anibal-amiot.com'
CHIFFRES = f'{SITE}/chiffres-et-sources.html'

depots = json.loads((RACINE / 'data/zenodo/depots.json').read_text(encoding='utf-8'))['depots']
travaux = json.loads((RACINE / 'data/travaux.json').read_text(encoding='utf-8'))['depots']
page_de = {t['titre']: t.get('page') for t in travaux}
page_de.update({t.get('titreZenodo'): t.get('page') for t in travaux if t.get('titreZenodo')})

lignes = []
# les dépôts de l'instantané (30 novembre) : DOI toutes versions si connu, sinon DOI de version
for x in depots:
    titre = x.get('titre_registre') or x.get('titre')
    slug = page_de.get(titre)
    if slug is None:
        slug = next((p for t, p in page_de.items() if t and titre and (t.startswith(titre[:40]) or titre.startswith(t[:40]))), None)
    if titre.startswith("La Livrée d'Hermès") and not slug:
        slug = 'la-livree-d-hermes'
    page = f'{SITE}/travaux/{slug}/' if slug else f'{SITE}/travaux.html'
    existants = [(o.get('identifier'), o.get('relation')) for o in (x.get('oeuvres_liees') or []) if str(o.get('identifier') or '').startswith(SITE)]
    lignes.append((x['conceptDoi'] or x['versionDoi_reel'], x['versionDoi_reel'], titre, page, existants))

# les dépôts postérieurs à l'instantané (publiés le 1er décembre 2026) : pas encore dans data/travaux.json
APRES = [
    ('10.5281/zenodo.24706381', '10.5281/zenodo.24706382', 'The Ansate Cross — verification scripts (code, AGPL-3.0-only)', f'{SITE}/chiffres-et-sources.html'),
    ('10.5281/zenodo.23269974', '10.5281/zenodo.24706412', 'The Ansate Cross: Even-Order Realisation and Singly Even Colour Symmetry (version 223.1)', f'{SITE}/travaux/ansate-cross-even-order-realisation/'),
    ('10.5281/zenodo.24708017', '10.5281/zenodo.24708018', 'The 3,200 four-axis forms (axes through cell centres), data', f'{SITE}/chiffres-et-sources.html'),
    ('10.5281/zenodo.24708069', '10.5281/zenodo.24714921', 'Geometric one-time pad protocol — verification code (1.0.7)', f'{SITE}/chiffres-et-sources.html'),
    ('10.5281/zenodo.24708406', '10.5281/zenodo.24710144', 'A Geometric One-Time Pad on Unified Grids (note, version 4)', f'{SITE}/travaux.html'),
]

sortie = ['# Liens entrants préparés (prompt 331, C) — rien n\'est déposé ni modifié', '',
          'Source : `data/zenodo/depots.json` (instantané du 30 novembre 2026), `data/travaux.json`. Aucune fiche Zenodo, Wikidata ou ORCID n\'a été touchée ; chaque ligne attend votre accord, enregistrement par enregistrement.', '',
          '## C.2 Zenodo : identifiants liés et phrase de description', '',
          'Relation proposée : **`isDocumentedBy`** vers la page du site (la page documente le dépôt) ; une seconde ligne **`isSupplementedBy`** est inutile ici (la page « Chiffres et sources » est une page, pas un fichier du dépôt). Phrase à ajouter à la description (anglais, comme les fiches) : « Documentation, verification commands and printed output: *page du site* — and every figure of the site with its script: https://anibal-amiot.com/chiffres-et-sources.html ». Une nouvelle version demande votre autorisation limitée à un enregistrement nommé.', '',
          '| DOI (toutes versions) | Dernière version | Titre | Page du site | Relation vers le site déjà présente | Ajouter |',
          '|:---|:---|:---|:---|:---|:---|']
for concept, version, titre, page, existants in lignes:
    deja = '; '.join(f'{r} → {i}' for i, r in existants) or '—'
    present = any(i == page for i, _ in existants)
    ajouter = '— (déjà liée)' if present else f"`isDocumentedBy` {page}"
    sortie.append(f'| {concept} | {version} | {titre[:70]} | {page} | {deja} | {ajouter} |')
for concept, version, titre, page in APRES:
    sortie.append(f'| {concept} | {version} | {titre} | {page} | (publié après l\'instantané) | `isDocumentedBy` {page} ; phrase : « Verification of every figure: {CHIFFRES} » |')
sortie += ['', '`data/travaux.json` n\'a pas encore d\'entrée pour les dépôts du 1er décembre : tant qu\'elle manque, `travaux.html` et `pour-les-agents.html` ne les listent pas (à ajouter, avec votre accord).', '']

sortie += ['## C.1 README du dépôt GitHub public du projet', '',
           'Seul dépôt public trouvé : https://github.com/anibaledel/livreedhermes (les fiches Zenodo le citent). Lignes à ajouter en tête de `README.md` (non appliquées) :', '',
           '```markdown',
           '**Site :** https://anibal-amiot.com/ — **Chiffres, scripts et sorties :** https://anibal-amiot.com/chiffres-et-sources.html — **Lecteurs automatiques :** https://anibal-amiot.com/pour-les-agents.html',
           '```', '']

sortie += ['## C.3 Wikidata Q141191562 — déclarations proposées (c\'est vous qui modifiez la fiche)', '',
           '| Propriété | Valeur proposée |', '|:---|:---|',
           '| P856 (site officiel) | https://anibal-amiot.com/ |',
           '| P1343 (décrit par la source) / P973 (URL de description) | https://anibal-amiot.com/a-propos.html (l\'auteur) ; https://anibal-amiot.com/travaux.html (les travaux) |',
           '| P496 (ORCID) | 0009-0002-6414-9448 (à vérifier : peut-être déjà présent) |',
           '| P2037 (nom d\'utilisateur GitHub) | anibaledel |',
           '| P5008 / P8687 | — (pas de déclaration proposée) |', '',
           '## C.4 ORCID 0009-0002-6414-9448 — travaux et URL à ajouter (c\'est vous qui les saisissez)', '',
           'Pour chaque dépôt ci-dessus, un travail de type « data set » ou « preprint » avec le DOI de version et, en URL, la page du site de la colonne « Page du site ». Site personnel : https://anibal-amiot.com/ ; autre URL : https://anibal-amiot.com/chiffres-et-sources.html.', '',
           '## C.5 Pied de page des articles et notes déposés', '',
           'Ligne à ajouter hors du texte scientifique (README ou page de présentation du dépôt, jamais les démonstrations) :', '',
           '```',
           'Données, scripts et vérification : https://anibal-amiot.com/chiffres-et-sources.html',
           '```', '',
           'Fichiers du dépôt concernés (non modifiés) : les `README.md` et `LISEZMOI.md` des archives déposées, `docs/zenodo/*.md`, et les pages `travaux/<slug>/index.html` (déjà liées à Chiffres par le pied de page commun).', '']
(RACINE / 'docs/liens-entrants-propositions.md').write_text('\n'.join(sortie), encoding='utf-8')
print(f'docs/liens-entrants-propositions.md : {len(lignes)} dépôts de l\'instantané, {len(APRES)} après')
