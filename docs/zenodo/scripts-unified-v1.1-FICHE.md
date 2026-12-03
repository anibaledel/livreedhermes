# Fiche Zenodo — version 1.1 de « Scripts and data for “From Ansate Crosses to Unified Patterns” (v0.16) and Unified Patterns v2.19 » (prompt 359)

**Statut : paquet local, NON déposé, aucun brouillon créé.** Rien n'est créé ni modifié sur Zenodo tant que l'auteur n'a pas écrit « publie ». Ce paquet est INCOMPLET : six pièces annoncées par le prompt 359 n'ont pas été fournies (liste plus bas).

## Version, pas nouvel enregistrement
Nouvelle **version** du concept **10.5281/zenodo.24789028** (bouton « Nouvelle version » de l'enregistrement 24789029, DOI de version de la v1.0). Le prompt parle du « concept 24789029 » : 24789029 est le DOI de la version 1.0, le concept est 24789028 (vérifié par l'API le 4 déc. 2026). Une version Zenodo n'hérite jamais des fichiers de la précédente : le brouillon de la v1.1 ne doit contenir que `scripts-unified-v1.1.zip`.

## Fichier à téléverser
`scripts-unified-v1.1.zip` — 611 862 octets, 48 fichiers sous `scripts-unified-v1.1/`, SHA-256 `080ac544d9f702832b348e07913f554c7d9cf40799286a7a18422dac38a4c68a`, MD5 `2236b410d02e31583802b0621700117e`. Le contenu est l'archive v1.0 (SHA-256 `363e380bf25dc88c56f6034de64b342aa4024a8f0ae4a384d2acd54bb974affb`, relue sur Zenodo le 4 déc. 2026) plus :
- `article-v0.20/calculs/` : `burnside_translations.py`, `enumerer_N6_translations.c`, `distances_champs.py`, `quatre_miroirs.py`, `indicateurs_bicolores.mjs` (en-tête SPDX `AGPL-3.0-only`, nom de l'auteur, date du 4 déc. 2026) ;
- `run_all.sh`, `LISEZMOI.md`, `LISEZMOI_statut.md`, `SHA256SUMS.txt` mis à jour (47 empreintes) ;
- `article-v0.16/corpus_256/assets/lecture-binaire.js` : l'adresse électronique est retirée du commentaire d'en-tête (code inchangé) ;
- `article-v0.16/corpus_256/tirage-livree-hermes.html` : une mention d'outil dans le pied de page et un commentaire de code sont retirés (règle 1 du projet ; aucune valeur ne change).
Non touché : `LICENSE` et `article-v0.16/corpus_256/tools/corpus_256.mjs` portent encore l'adresse (identiques à v1.0 et au dépôt 288 formes v1.3, dont l'empreinte aurait changé) ; les scripts de la v1.0 gardent leur ancien en-tête (« Licence : AGPL-3.0-only » sans ligne SPDX).
`jeu-unifie-96.json` (deux fichiers de ce nom, formats différents : `dossier-v0.14/upload/` et `scripts/data/`) et `classification-code-historique.json` sont déjà dans la v1.0 ; ils n'ont pas été dupliqués.

## Pièces annoncées et absentes (non fournies, non inventées)
`enumerate_N6.py`, `verify_translations_v019.py`, `check_shifted_axes.py`, `between-membership.json`, `centre-membership.json`, `results.json` (second témoin, graine 358). Le dépôt n'en contient aucune trace (recherche faite dans l'arbre, les branches distantes, les pièces jointes et l'archive de soumission 356). `enumerer_N6_translations.c` énumère les 76 038 144 champs d'ordre 6, mais n'est pas `enumerate_N6.py`.

## Métadonnées
- **Type** : Logiciel (software). **Titre** : Scripts and data for “From Ansate Crosses to Unified Patterns” (v0.16) and Unified Patterns v2.19 (inchangé). **Version** : 1.1 — **date** : jour du dépôt.
- **Auteur** : Amiot, Anibal Edelberto — ORCID 0009-0002-6414-9448 — affiliation : `indepedent researcher` (orthographe voulue). **Langues** : anglais, français.
- **Licence** : AGPL-3.0-only (code) ; la phrase de la description garde données CC BY-NC 4.0 et textes CC BY 4.0.
- **Identifiants liés** : comme la v1.0 (relation « references » : 22722485, 22862110, 24508469, 24594284, 22866061, 24631961, 23189276) ; **« is supplement to » : champ laissé vide**.

## Notes de version (à coller en tête de la description)
```html
<p><strong>Version 1.1 (December 2026).</strong> Adds <code>article-v0.20/calculs/</code>: exact counts of unified fields up to translation (N = 6 by enumeration of the 76,038,144 fields and by Burnside; N = 12 by Burnside), distances from random unified fields to the 512 named grids, the fields invariant under the four mirrors, and the independent recomputation of the two-colour indicators of the Chladni v2.16 study. <code>run_all.sh</code> reruns them. The e-mail address is removed from the header comment of <code>lecture-binaire.js</code> (code unchanged); version 1.0 (10.5281/zenodo.24789029) keeps it. Not included in this version: six announced files (listed in LISEZMOI_statut.md).</p>
<p><strong>Version 1.1 (décembre 2026).</strong> Ajoute <code>article-v0.20/calculs/</code> : dénombrements exacts des champs unifiés à translation près (N = 6 par énumération des 76 038 144 champs et par Burnside ; N = 12 par Burnside), distances de champs unifiés tirés au hasard aux 512 grilles nommées, champs invariants par les quatre miroirs, recalcul indépendant des indicateurs bicolores de l'étude Chladni v2.16. <code>run_all.sh</code> les relance. L'adresse électronique est retirée du commentaire d'en-tête de <code>lecture-binaire.js</code> (code inchangé) ; la version 1.0 (10.5281/zenodo.24789029) la garde. Absentes de cette version : six fichiers annoncés (liste dans LISEZMOI_statut.md).</p>
```

## Description
Celle de la v1.0 (`docs/zenodo/scripts-unified-FICHE.md`), précédée des notes de version, avec la déclaration de l'auteur reprise mot pour mot :
```html
<p><strong>Use of AI (declaration of the author; the French wording is the reference).</strong> Claude (Anthropic) et GPT-6.2 Sol (OpenAI) ont été utilisés pour la rédaction, les énumérations, la vérification de preuves et les scripts ; l'auteur est responsable du contenu. Aucun outil n'est auteur ni co-auteur.<br>
<em>English translation:</em> Claude (Anthropic) and GPT-6.2 Sol (OpenAI) were used for drafting, enumerations, verification of proofs and scripts; the author is responsible for the content. No tool is an author or co-author.</p>
<p><strong>Usage de l'IA.</strong> Claude (Anthropic) et GPT-6.2 Sol (OpenAI) ont été utilisés pour la rédaction, les énumérations, la vérification de preuves et les scripts ; l'auteur est responsable du contenu. Aucun outil n'est auteur ni co-auteur.</p>
```

## Avant de publier (rien n'est fait tant que l'auteur n'a pas écrit « publie »)
1. Fournir les six pièces absentes, ou accepter la v1.1 sans elles.
2. Décider du sort de l'adresse dans `LICENSE` et `corpus_256.mjs`.
3. Valider la liste des fichiers et cette fiche ; je ne crée même pas de brouillon sans accord.
