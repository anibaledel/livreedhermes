# Scripts et données — « From Ansate Crosses to Unified Patterns » (v0.16) et Unified Patterns v2.19

Auteur : Anibal Edelberto Amiot — ORCID 0009-0002-6414-9448 — https://anibal-amiot.com/

## Français

Ce dépôt permet de refaire les comptes cités par l'article v0.16 (Journal of Mathematics and the Arts) et par Unified Patterns v2.19. Chaque compte est relié à un script, ou marqué « compte de l'auteur, non reproduit par un script du dépôt à la date du dépôt » : voir `LISEZMOI_statut.md`.

**Lancer :** `bash run_all.sh` (Python 3 avec numpy, Node.js 18 ou plus). Pour `classify_code.py`, donner en argument le dossier des données de Chladni v2.16 (DOI 10.5281/zenodo.24631961) : `bash run_all.sh chemin/vers/chladni216`. Chaque ligne affiche OK, ÉCART ou NON RELANCÉ, avec la raison.

**Contenu**
- `article-v0.16/scripts/` — `verify_quotients.py`, `audit_assemblage.py`, `correspondance16.py`, `contre_exemple.py`, `common.py`, et `data/` (`referent_256_v3.json`, `jeu-unifie-96.json`).
- `article-v0.16/dossier-v0.14/` — `check_six_levels.py`, `verifier_type_motifs.py`, `classify_code.py`, `appartenance_historique.py`, `figures_v014.py` et leurs entrées et sorties.
- `article-v0.16/audit_independent/` — `audit_independent.py`, le référent et le résultat déposé.
- `article-v0.16/corpus_256/` — `corpus_256.mjs`, `assets/lecture-binaire.js` (règle de l'auteur du 3 octobre 2026) et les fichiers qu'ils lisent, avec l'arborescence du dépôt du site : `tools/` doit rester à côté de `data/`, `scripts/` et `assets/`.
- `article-v0.16/figures/` — les figures de l'article.
- `article-v0.20/calculs/` — (version 1.1) `burnside_translations.py`, `enumerer_N6_translations.c`, `distances_champs.py`, `quatre_miroirs.py`, `indicateurs_bicolores.mjs` : classes à translation près des champs unifiés, distances au corpus, quatre miroirs, indicateurs bicolores. Le C se compile avec `gcc` ; l'indicateur se compare aux données de Chladni v2.16.
- `unified-patterns-v2.19/` — aucun script : voir son LISEZMOI.
- `LISEZMOI_statut.md`, `requirements.txt`, `LICENSE` (AGPL-3.0), `run_all.sh`, `SHA256SUMS.txt`.

`classify_code.py` dépend des données de Chladni v2.16 (DOI 10.5281/zenodo.24631961), non incluses (17 Mo) : à télécharger depuis cet enregistrement.

Les données utilisées par les scripts se trouvent à côté d'eux (`article-v0.16/scripts/data/`, `dossier-v0.14/upload/`, `corpus_256/data/`) ; il n'y a pas de dossier `data/` à la racine.

**Licences.** Code : AGPL-3.0-only. Données : CC BY-NC 4.0. Textes : CC BY 4.0.

**Termes.** Loi du tiers, demi-décalage, tiers sectoriels, mut : https://anibal-amiot.com/lexique.html

**Provenance.** Les définitions, objets et questions sont d'Anibal Amiot. Chaque script porte l'auteur, la date et la licence en en-tête, et la phrase « écrit à la demande de l'auteur ; l'IA n'est ni auteur ni co-auteur ».

**Version 1.1 (4 décembre 2026).** Ajoute `article-v0.20/calculs/` ; retire l'adresse électronique de l'en-tête de `lecture-binaire.js` (commentaire seulement : le code est inchangé) ; `run_all.sh` relance les nouveaux scripts. La version 1.0 (10.5281/zenodo.24789029) reste en ligne, avec l'adresse. Dans `article-v0.16/corpus_256/tirage-livree-hermes.html`, une mention d'outil dans le pied de page et un commentaire de code sont retirés (aucune valeur ni sortie ne change : `corpus_256.mjs --verifie` passe).

## English

This repository reproduces the counts quoted in the v0.16 article (Journal of Mathematics and the Arts) and in Unified Patterns v2.19. Each count is tied to a script, or marked "author's count, not reproduced by a script of the repository at the date of deposit": see `LISEZMOI_statut.md`.

**Run:** `bash run_all.sh` (Python 3 with numpy, Node.js 18 or later). For `classify_code.py`, pass the Chladni v2.16 data folder (DOI 10.5281/zenodo.24631961) as argument: `bash run_all.sh path/to/chladni216`. Each line prints OK, ÉCART (mismatch) or NON RELANCÉ (not run), with the reason.

**Contents.** `article-v0.16/scripts/` (quotients, assemblies, counter-example, correspondence of the sixteen representatives); `article-v0.16/dossier-v0.14/` (six-level check, motif types, classification, figures 4 and 5); `article-v0.16/audit_independent/`; `article-v0.16/corpus_256/` (`corpus_256.mjs` and `assets/lecture-binaire.js`, the author's reading rule of 3 October 2026; keep `tools/` next to `data/`, `scripts/` and `assets/`); `article-v0.16/figures/`; `unified-patterns-v2.19/` (no script); `LISEZMOI_statut.md`, `requirements.txt`, `LICENSE` (AGPL-3.0), `run_all.sh`, `SHA256SUMS.txt`. `classify_code.py` depends on the Chladni v2.16 data (DOI 10.5281/zenodo.24631961), not included (17 MB): download them from that record. Data sit next to the scripts that read them; there is no top-level `data/` folder.

**Version 1.1 (4 December 2026).** Adds `article-v0.20/calculs/` (Burnside counts of unified fields up to translation, distances to the corpus, four mirrors, two-colour indicators); removes the e-mail address from the header comment of `lecture-binaire.js` (code unchanged); `run_all.sh` reruns the new scripts. Version 1.0 (10.5281/zenodo.24789029) stays online, with the address. In `article-v0.16/corpus_256/tirage-livree-hermes.html`, a tool credit in the footer and a code comment are removed (no value or output changes: `corpus_256.mjs --verifie` passes).

**Licences.** Code: AGPL-3.0-only. Data: CC BY-NC 4.0. Texts: CC BY 4.0.

**Terms.** Law of thirds, half-shift, sectoral thirds, mut: https://anibal-amiot.com/lexique.html

**Provenance.** The definitions, objects and questions are Anibal Amiot's. Each script carries author, date and licence in its header, with the sentence "written at the author's request; AI is neither author nor co-author" (in French).
