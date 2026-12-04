# Licences et provenance

## Licence

Les scripts de l'archive sont déposés par l'auteur sous **AGPL-3.0-only** (texte intégral dans `LICENSE`). Chaque script Python porte l'en-tête `SPDX-License-Identifier: AGPL-3.0-only`. Une licence commerciale est disponible sur demande auprès de l'auteur.

**Exception : les données tirées du livre.** Les fichiers `referent_256_v3.json` et `referent_360_v3.json` sont sous **CC BY-NC 4.0**, et non sous AGPL. Ils figurent en cinq copies : `data/referent_256_v3.json`, `data/referent_360_v3.json`, `verification/referent_256_v3.json`, `preuves/etude53/referent_256_v3.json` et `verification-v3.5/verification-data/data/referent_256_v3.json`. Sont aussi sous **CC BY-NC 4.0**, et non sous AGPL : `data/elements-052.json` (les huit éléments de la page 052 du livre) et les fichiers de `audit/output/` dérivés de `referent_256_v3.json` et `referent_360_v3.json`, soit `audit/output/sources256.json`, `audit/output/dictionary_tiles.json` et `audit/output/dictionary_table.csv` (`audit/run_all.py` réécrit ces trois fichiers et y ajoute `atlas256-grey.svg` et `atlas256-colour.svg`, eux aussi dérivés : même licence). Les scripts, eux, restent sous **AGPL-3.0-only**. Les autres fichiers de données sont ceux que lisent les scripts ; ils sont déposés avec la même licence que les scripts.

## Provenance

- `audit/`, `tools/`, `verification-v3.5/`, `verification-historique-18-30/`, `figures-v3.5/sources/`, `preuves/` (programmes et données), `data/` : depuis le dépôt de code https://doi.org/10.5281/zenodo.22866061, version 4.0.1 (record 23983584, 5 novembre 2026).
- `verification/` : depuis le dossier de relecture de la révision 223 (`Ansate-Cross-rev223-fr/verification/`).
- `protocole-general/tools/` : les scripts du dépôt du papier https://doi.org/10.5281/zenodo.23269974 (archive `protocole-general-rev223.zip`, version 223), qui n'y figurent plus à partir de la version suivante. Commit du code historique : voir `protocole-general/provenance-code.json`.
- Seule modification des scripts : l'ajout de la ligne d'en-tête SPDX ; aucun autre octet n'a été changé.

## Ce que l'archive ne contient pas

Aucun texte d'article (manuscrits en Markdown, Word ou PDF), aucun texte de preuve rédigé en prose, aucune figure image, aucune archive de dépôt antérieur, aucun fichier audio. Le papier est un dépôt séparé sous CC BY 4.0 : https://doi.org/10.5281/zenodo.23269974.

## Identifiants

- Cette archive, version 1.0.0 : https://doi.org/10.5281/zenodo.24706382
- Le papier (toutes versions) : https://doi.org/10.5281/zenodo.23269974
- Le code de référence v4.0.1 : https://doi.org/10.5281/zenodo.22866061
