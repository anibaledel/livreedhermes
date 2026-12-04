# DOI → page du site (prompt 375, phase 1 — lecture seule, 4 déc. 2026)

Relevé : API des dépôts de l'auteur en lecture (62 versions, 23 concepts ; le jeton n'est écrit nulle part), `research/status.json`, `data/travaux.json`, `data/resumes.json`. Recoupement relançable : `python3 tools/check_liens_doi.py --en-ligne`. Toutes les pages citées répondent 200 en ligne, sans JavaScript, à l'adresse canonique (vérifié par le même outil ; `/travaux/<id>.html` est en ligne depuis la fusion de `resumes-ia`).

Deux sortes de pages existent : les pages **historiques** `/travaux/<page>/index.html` (dépôt par dépôt, déjà citées par les enregistrements Zenodo récents) et les pages **de résumé** `/travaux/<id>.html` (engendrées depuis `data/resumes.json`, jamais encore citées par Zenodo). « Déjà liée » : l'adresse figure dans `related_identifiers` ou la description de la dernière version publiée.

## Tableau (concept → dernière version → page → état → licence)

| Concept (toutes versions) | Dernière version | Titre | Version | Licence | Page(s) du site | État |
|---|---|---|---|---|---|---|
| 10.5281/zenodo.22722485 | 10.5281/zenodo.23184828 | La Livrée d'Hermès | 3.0 | cc-by-nc-4.0 | /travaux/livree-hermes.html ; /travaux/la-livree-d-hermes/index.html | à lier (résumé) ; page historique liée |
| 10.5281/zenodo.23189275 | 10.5281/zenodo.23189276 | Chapitre VIII — Le Jeu : Les 360 plaques ajourées de La Livrée d'Hermè | 3.1 | cc-by-nc-4.0 | /travaux/plaques-360.html ; /travaux/chapitre-viii-le-jeu/index.html | à lier (résumé) ; page historique liée |
| 10.5281/zenodo.24508469 | 10.5281/zenodo.24508470 | La Livrée d'Hermès — Jeu unifié de 96 plaques | 1.0 | cc-by-nc-4.0 | /travaux/jeu-unifie-96.html | à lier (résumé) |
| 10.5281/zenodo.23269974 | 10.5281/zenodo.24706412 | The Ansate Cross: Even-Order Realisation and Singly Even Colour Symmet | 223.1 | cc-by-4.0 | /travaux/ansate-cross-even-order-realisation/index.html | déjà liée |
| 10.5281/zenodo.22866061 | 10.5281/zenodo.23983584 | The Ansate Cross — verification code and data | 4.0.1 | apgl-v3 | /travaux/ansate-cross-code/index.html | déjà liée |
| 10.5281/zenodo.22862110 | 10.5281/zenodo.24594128 | Data and verification scripts for the half-shift criterion on three-co | 4.0 | apgl-v3 | /travaux/note-jma-demi-decalage.html ; /travaux/half-shift-criterion-scripts/index.html | à lier (résumé) ; page historique liée |
| 10.5281/zenodo.24594284 | 10.5281/zenodo.24689476 | The 288 four-axis forms of three-colour 12×12 tilings — data, images a | 1.3 | cc-by-nc-4.0 | /travaux/formes-288.html ; /travaux/four-axis-forms-288/index.html | à lier (résumé) ; page historique liée |
| 10.5281/zenodo.22965031 | 10.5281/zenodo.24631961 | Axes and Level Sets of a Jacquard Pattern System — two companion notes | 2.16 | cc-by-4.0 | /travaux/axes-chladni-v216.html ; /travaux/axes-and-level-sets/index.html | à lier (résumé) ; page historique liée |
| 10.5281/zenodo.22986529 | 10.5281/zenodo.23986406 | One Object, Three Descriptions: Axes, Images and Grids of a Jacquard P | 1.4.0 | cc-by-4.0 | /travaux/one-object.html ; /travaux/one-object-three-descriptions/index.html | à lier (résumé) ; page historique liée |
| 10.5281/zenodo.22967584 | 10.5281/zenodo.22986645 | Parity Figures as Moiré: What Is Exact and What Is Not | 1.0.1 | cc-by-4.0 | /travaux/moire.html ; /travaux/parity-figures-as-moire/index.html | à lier (résumé) ; page historique liée |
| 10.5281/zenodo.23088601 | 10.5281/zenodo.23102045 | Sign-Quotiented Doubling Modulo n: Cycle Structure, 2-Adic Synchroniza | 1.1.1 | cc-by-4.0 | /travaux/sign-quotiented-doubling/index.html | déjà liée |
| 10.5281/zenodo.23102264 | 10.5281/zenodo.23102265 | Strict Log-Concavity Across All Scales for Exact-Height Plane Binary T | 1.0.0 | cc-by-4.0 | /travaux/strict-log-concavity/index.html | déjà liée |
| 10.5281/zenodo.22991226 | 10.5281/zenodo.22991227 | Number of subsets of Z/nZ closed under negation and doubling: terms to | 1.0 | cc-by-4.0 | /travaux/subsets-closed-under-negation-and-doubling/index.html | déjà liée |
| 10.5281/zenodo.22945021 | 10.5281/zenodo.23986580 | La Livrée d'Hermès — compte rendu de travaux / progress report | 2026.11.05 | cc-by-4.0 | /travaux/progress-report-september-2026/index.html | déjà liée |
| 10.5281/zenodo.24706381 | 10.5281/zenodo.24706382 | The Ansate Cross: Even-Order Realisation and Singly Even Colour Symmet | 1.0.0 | apgl-v3 | — | page manquante |
| 10.5281/zenodo.24708017 | 10.5281/zenodo.24708018 | The 3,200 four-axis forms of three-colour 12×12 tilings with axes thro | 1.0.0 | cc-by-nc-4.0 | — | page manquante |
| 10.5281/zenodo.24708069 | 10.5281/zenodo.24714921 | Geometric one-time pad protocol — verification code | 1.0.7 | apgl-v3 | /travaux/geo-pad-code.html | à lier (résumé) |
| 10.5281/zenodo.24789028 | 10.5281/zenodo.24808801 | Scripts and data for "From Ansate Crosses to Unified Patterns" (v0.16) | 1.1 | apgl-v3 | /travaux/scripts-unified.html | à lier (résumé) |
| 10.5281/zenodo.24708406 | 10.5281/zenodo.24710144 | A Geometric One-Time Pad on Unified Grids: Passive Secrecy, Key Manage | 4 | cc-by-4.0 | /travaux/geo-pad-note.html | à lier (résumé) |


## Trous (je ne crée aucune page ici : à vous de décider)

**Enregistrements sans page de résumé** (une page historique existe pour la plupart) :
- 10.5281/zenodo.23269974 (croix ansée, article : dernière 223.1) — page historique `travaux/ansate-cross-even-order-realisation/` ; pas de résumé (le résumé `croix-ansee-mm` décrit le manuscrit en évaluation, sans DOI).
- 10.5281/zenodo.22866061 (croix ansée, code : 4.0.1) — page historique `travaux/ansate-cross-code/` ; pas de résumé.
- 10.5281/zenodo.23088601 (doublement modulo n), 10.5281/zenodo.23102264 (log-concavité), 10.5281/zenodo.22991226 (sous-ensembles), 10.5281/zenodo.22945021 (compte rendu) — pages historiques seulement.
- **Sans aucune page** : 10.5281/zenodo.24706381 (croix ansée, scripts 1.0.0) et 10.5281/zenodo.24708017 (3 200 formes, 1.0.0 ; la page de 288 formes ne le couvre pas).

**Concepts Zenodo absents du registre** (`research/status.json`) : 22029520 (ancien dépôt « Verification code for The Ansate Cross », 1.0.0 puis 4.0.1 sous le concept voisin), 22786823 (deux versions de « La Livrée d'Hermès » de septembre), 22966838 (« One Object… » 1.0.0, concept distinct de 22986529), 24396534 (« Corpus de 256 grilles unifiées », 1.0, 20 nov. 2026).

**DOI différent de `data/travaux.json`** : aucun sur les 19 concepts du registre (les DOI de dernière version coïncident avec Zenodo).

**Pages sans DOI** : `croix-ansee-mm`, `article-v017`, `unified-patterns-v219` (DOI désormais porté : 23991050), `carter-grids` — aucun dépôt Zenodo pour les trois autres.

**Versions successives** : les pages de résumé pointent vers la dernière version ; l'ancre `#version-x` pour les versions antérieures n'existe pas encore (à créer si vous le voulez).

**Enregistrements à l'état « inprogress »** sous un numéro de version (ex. 22945022, 22965032, 23101285, 23270595, 23596981) : ce sont des versions de travail enregistrées par Zenodo, non publiées ; le plan ne les touche pas.
