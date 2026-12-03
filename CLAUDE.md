# La Livrée d'Hermès — à lire avant de calculer

Le site d'Anibal Edelberto Amiot (anibal-amiot.com, GitHub Pages servi depuis ce dépôt).

## Lis avant de recalculer

Ces résultats sont établis et vérifiés : **lis-les plutôt que de les recalculer, et si tu les
recalcules, compare ta sortie à la ligne du journal déposé — toutes lignes sauf la dernière**
(la durée).

- `data/referents.json` — l'index des référents de données (adresse, empreinte, générateur, vérificateurs)
- `data/SHA256SUMS.txt` — leurs empreintes (`cd data && sha256sum -c SHA256SUMS.txt`)
- `data/codes.json` — l'index des scripts : adresse, empreinte, licence lue, durées avec leur machine, même octet que Zenodo ou non
- `data/resultats-etablis.json` — les résultats : l'énoncé, la ligne imprimée, le journal déposé, le statut (vérifié, relevé, affirmé)
- `chiffres-et-sources.html` — chaque nombre du site, le script qui le reproduit, la ligne qu'il imprime
- `data/travaux.json` — les dépôts Zenodo ; `data/zenodo/` — l'instantané des fiches

## Deux pièges

- `tools/cube_edges.py` veut `tools/` à côté de `data/` : il calcule `REPO_ROOT` comme le parent
  de son dossier (ligne 91) et y cherche `data/referent_360_v3.json`. À plat, il échoue sur
  « données introuvables ».
- Une version Zenodo n'hérite **jamais** des fichiers de la précédente : c'est ce qui a vidé la v2
  des scripts du demi-décalage (trois fichiers au lieu de douze).

Les durées d'exécution dépendent de la machine : `cube_croisements.py` prend 45 s chez Anibal,
10 min 17 s dans un conteneur de session.

## Livraison d'une soumission (revue)

Une livraison complète contient toujours trois choses, pas seulement la version anonymisée :
1. la version **anonymisée** (sources LaTeX, scripts, données, figures, journaux, `SHA256SUMS.txt`, sans `__pycache__`) ;
2. la version **signée** (nom et affiliation de l'auteur, remerciements et déclarations), identique à l'anonymisée pour le reste ;
3. la **réponse à l'éditeur** : une lettre point par point, qui reprend chaque demande de la lettre de l'éditrice (lettre du 22 novembre, Joy Ko) et dit où et comment elle est traitée dans la nouvelle version, ou pourquoi elle ne l'est pas.
Le PDF compilé du manuscrit est aussi attendu ; s'il n'a pas pu être compilé, la livraison le dit. Chaque pièce se livre directement à l'auteur (téléchargement), pas seulement dans le dépôt.

## Cinq règles du projet

- Aucune IA n'est coauteur : pas de `Co-Authored-By`, pas de lien de session ni de nom d'IA dans les commits, les descriptions de PR, les documents ou leurs métadonnées de révision (auteur des modifications suivies : « Relecture »).
  - Exception, limitée à une seule formule (décision d'Anibal, 3 déc. 2026) : la déclaration d'usage de l'IA de l'auteur, mot pour mot — « Claude (Anthropic) et GPT-6.2 Sol (OpenAI) ont été utilisés pour la rédaction, les énumérations, la vérification de preuves et les scripts ; l'auteur est responsable du contenu. Aucun outil n'est auteur ni co-auteur. » Elle ne figure que dans la fiche Zenodo `docs/zenodo/scripts-unified-FICHE.md` et dans la description du dépôt Zenodo qu'elle prépare. Nulle part ailleurs : ni dans les scripts, ni dans les commits, ni dans les autres documents ; la formule ne se modifie pas.
- Rien ne se supprime.
- Rien ne se dépose ni ne se modifie sur Zenodo depuis ce dépôt : c'est le compte d'Anibal et son geste.
- Un contrôle échoue, il ne corrige pas : l'écart est l'information.
- On ne modifie jamais à la main une page qu'un générateur réécrit : on modifie sa source (le script `scripts/build-*.js` ou `generate-*.js`, ou le fichier de données qu'il lit), puis on relance **tous** les contrôles qui rejouent un générateur (`--verifie`), `tools/test_lisibilite_agents.mjs` et `tools/check_*`, avant tout merge. Une page qui porte un marqueur `@…:start` / `engendré par` ou qui figure dans un `--verifie` est engendrée. Le 3 décembre 2026, des alt, des descriptions et des titres écrits à la main sur des pages engendrées ont fait échouer la CI de `main` jusqu'à leur report dans les sources.
