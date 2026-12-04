# Fiche Zenodo — version 1.1 de « Scripts and data for “From Ansate Crosses to Unified Patterns” (v0.16) and Unified Patterns v2.19 » (prompt 364)

**Statut : BROUILLON créé sur Zenodo (id 24808801, état `unsubmitted`), NON publié.** Publication seulement après « publie » écrit par l'auteur. Remplace la fiche du prompt 359 (paquet partiel), dont l'arbre reste dans `scripts-unified-v1.1/`.

## Version, pas nouvel enregistrement
Nouvelle version du concept **10.5281/zenodo.24789028** (le prompt écrit 24789029 : c'est le DOI de la version 1.0). DOI réservé du brouillon : 10.5281/zenodo.24808801. v1.0 intacte (SHA-256 `363e380b…`, relu après création du brouillon).

## Fichier
`scripts-unified-v1.1-depot/scripts-unified-v1.1.zip` — 1 755 084 octets, 76 fichiers, SHA-256 `8c8c3725b112579588dd087d891a31d6447efca90ef138f75a3f8ba44fd818b9` (liste : `contenu-zip.txt`). Seul fichier du brouillon (la copie de la v1.0 héritée a été retirée du brouillon).
Contenu : archive v1.0 + `checks/` et `extensions/` (scripts, données, résultats, `.npz`), renommages `check_sources.py` / `check_assembly.py`, `LICENSE` = texte officiel GNU AGPL-3.0 (SHA-256 `0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0`, tiré d'une roue PyPI, gnu.org injoignable : à vérifier par l'auteur), SPDX + copyright + date en tête de chaque script, adresse retirée de `lecture-binaire.js` et de `corpus_256.mjs`, `README.md` unique en anglais (remplace `LISEZMOI.md`), `LISEZMOI_statut.md`, `SHA256SUMS.txt` (75 empreintes).

## Contrôles
`run_all.sh` sur copie propre, depuis l'archive décompressée : avec les données Chladni v2.16 **33 OK, 0 écart, 1 non relancé** (export PNG, inkscape absent) ; sans : **24 OK, 0 écart, 4 non relancés** (journaux : `run_all-avec-chladni.txt`, `run_all-sans-chladni.txt`). Durée 1 min 10 s sur le conteneur de session.
Greps : nom d'outil d'IA (claude, anthropic, gpt, openai, gemini, copilot), adresse électronique, numéro de téléphone : aucun résultat. Restent : « l'IA n'est ni auteur ni co-auteur » dans les en-têtes des scripts de la v1.0 (sans nom d'outil), et des adresses de dépôt `github.com/anibaledel/…` dans `tirage-livree-hermes.html` (identifiant de dépôt, pas une adresse électronique).

## Métadonnées du brouillon (relues par l'API)
Identiques à la fiche : logiciel ; titre inchangé ; version 1.1 ; auteur Amiot, Anibal Edelberto, ORCID 0009-0002-6414-9448, affiliation `indepedent researcher` ; licence AGPL-3.0-only (id Zenodo `apgl-v3`, comme la v1.0) ; mots-clés de la v1.0 ; sept « references » (22722485, 22862110, 24508469, 24594284, 22866061, 24631961, 23189276), « is supplement to » vide ; description = notes de version (EN/FR) + description de la v1.0, qui porte déjà la déclaration d'usage de l'IA mot pour mot (français puis traduction anglaise).
Écarts : **date de publication** `2026-12-04` préremplie par Zenodo (le champ ne peut pas rester vide dans le brouillon : à corriger à la publication si besoin) ; langue `eng` fixée.

## Avant de publier
1. Relire l'aperçu : https://zenodo.org/deposit/24808801 (connexion au compte d'Anibal).
2. Vérifier le texte de la licence (hash ci-dessus) contre gnu.org.
3. Écrire « publie ». Puis supprimer ou régénérer le jeton Zenodo.
