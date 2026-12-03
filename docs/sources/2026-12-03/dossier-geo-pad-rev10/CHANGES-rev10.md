# Révision 10 du dossier Geo Pad 1.0.7 — ce qui a changé

Révision du 3 décembre 2026, à partir de `dossier-geo-pad-rev9` (conservé à côté, intact). Aucun résultat, protocole ni donnée établie n'a changé : les neuf entrées de `code/data/resultats-etablis.json` déjà présentes sont identiques à l'octet près (vérifié par comparaison JSON), cinq entrées s'y ajoutent. Les empreintes sont celles des fichiers avant (rév. 9) et après (rév. 10).

## 1. Versions
`code/README.md` : entrée « rév. 9 » ajoutée, titre aligné sur `LISEZMOI.md` (il disait rév. 3 ; il dit rév. 10), entrée « rév. 10 ». Le détail des changements de la rév. 9 n'étant consigné dans aucun fichier du dossier, son entrée le dit : « à compléter par l'auteur ». Aucune description n'a été inventée.

| Fichier | SHA-256 rév. 9 (12 premiers) | SHA-256 rév. 10 (12 premiers) |
|---|---|---|
| `code/README.md` | `a972c5e4a9f4` | `a557c5907a8f` |

## 2. Journal de contrôle
`controles/run-review.log` régénéré par `python3 code/run_all.py --verifie` sur une copie propre de la rév. 10 (14 scripts, code de sortie 0, 43 s). Chemins neutralisés : le préfixe absolu devient `./code/data/`. Comparé à l'ancien journal (chemins neutralisés de la même façon), seules diffèrent les lignes d'enregistrement des cinq scripts d'ordre 18 et la dernière ligne (la liste des quatorze résultats au lieu de neuf).

| Fichier | SHA-256 rév. 9 (12 premiers) | SHA-256 rév. 10 (12 premiers) |
|---|---|---|
| `controles/run-review.log` | `d10aee49b74b` | `c6df8f3cf701` |

## 3. Résultats enregistrés
Les cinq scripts d'ordre 18 appellent `finish(...)` (`results.py`) : `verify_order18_tricolor.py`, `construction_order18_halfshift.py`, `construction_order18_blocs3.py`, `verify_order18_code.py`, `verify_order18_parite.py`. Rien n'est ajouté au calcul : les valeurs déjà calculées et affichées sont enregistrées, la phrase du LISEZMOI n'est pas modifiée. `verify_order18_parite.py` n'enregistre que lorsqu'il traite les deux tailles (3 et 5) ; avec une taille en argument, il le dit et n'écrase rien. `code/data/resultats-etablis.json` : 9 entrées inchangées, 5 ajoutées (dont la parité paire : distance 36 et rayon 17 à l'ordre 18, distance 100 et rayon 49 à l'ordre 30).

| Fichier | SHA-256 rév. 9 (12 premiers) | SHA-256 rév. 10 (12 premiers) |
|---|---|---|
| `code/verify_order18_tricolor.py` | `fb78fc25c979` | `b48fbaba4709` |
| `code/construction_order18_halfshift.py` | `2ddf67629400` | `a933dd2c749f` |
| `code/construction_order18_blocs3.py` | `56f290f41db3` | `0f66d6063293` |
| `code/verify_order18_code.py` | `3855dbb88ac2` | `c78977ebf21c` |
| `code/verify_order18_parite.py` | `f022205e7c4c` | `a493a46530da` |
| `code/data/resultats-etablis.json` | `803eb3e97b08` | `fdc0a6dd8b6a` |

## 4. `table-solutions.csv`
Le fichier n'existe dans aucun des dossiers dont je dispose (recherche sur toute la machine et dans les archives Geo Pad reçues) : **cas 2**. La dépendance est documentée dans `LISEZMOI.md` (section « Dépendance de `parites3.py` ») et dans `parites3.py`, qui s'arrête avec un message nommant le fichier manquant au lieu d'une erreur système. La suite des contrôles est inchangée (`parites3.py` n'est pas dans `run_all.py`).

| Fichier | SHA-256 rév. 9 (12 premiers) | SHA-256 rév. 10 (12 premiers) |
|---|---|---|
| `code/dossier47/parites3.py` | `2441d0e00902` | `f2f1e592b279` |
| `LISEZMOI.md` | `6100034330de` | `c6d5f8cfd1f4` |

## 5. Doublon
`code/NOTE-18-30.md` et `notes/assemblages-dossier47.md` avaient la même empreinte (`5d6e0586ef6e`). `notes/assemblages-dossier47.md` est gardé, `code/NOTE-18-30.md` n'est pas repris dans la rév. 10 (il reste dans `dossier-geo-pad-rev9/`). Aucun renvoi à `NOTE-18-30` ne figurait dans le dossier (recherche dans tous les fichiers) : rien à corriger.

| Fichier | SHA-256 rév. 9 (12 premiers) | SHA-256 rév. 10 (12 premiers) |
|---|---|---|
| `code/NOTE-18-30.md` | `5d6e0586ef6e` | `—` |
| `notes/assemblages-dossier47.md` | `5d6e0586ef6e` | `5d6e0586ef6e` |

## 6. Licence
`code/LICENSE` : texte intégral de la GNU AGPL-3.0 (version 3, 19 novembre 2007), 34 523 octets, SHA-256 `0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0`, qui est l'empreinte du texte officiel `agpl-3.0.txt`. Le serveur gnu.org n'était pas joignable depuis l'environnement ; le texte a été relevé dans le fichier `LICENSE` d'un paquet public sous AGPL-3.0, non modifié. **À vérifier par vous contre gnu.org** : `sha256sum agpl-3.0.txt`. L'ancien `LICENSE` (un préambule de 52 lignes, qui disait « ou toute version ultérieure » alors que les scripts disent « only ») reste dans la rév. 9 ; ses mentions d'auteur, Wikidata et brevet passent dans `code/NOTICE.md`, sans l'adresse électronique. En-têtes SPDX `AGPL-3.0-only`, auteur et « l'IA n'est ni auteur ni co-auteur » ajoutés (trois lignes en tête, code non touché) :

| Fichier | SHA-256 rév. 9 (12 premiers) | SHA-256 rév. 10 (12 premiers) |
|---|---|---|
| `code/LICENSE` | `08efc4ce7c24` | `0d96a4ff68ad` |
| `code/NOTICE.md` | `—` | `fea3255768db` |
| `code/geo_large.py` | `0d12a4d048db` | `d348aa0932e9` |
| `code/verify_large.py` | `f80b7f0b9d4c` | `5bab1f18e852` |
| `code/verify_order18_parite.py` | `f022205e7c4c` | `a493a46530da` |
| `code/dossier47/parites3.py` | `2441d0e00902` | `f2f1e592b279` |
| `code/dossier47/verify_general.py` | `2aa0e2136564` | `7255659fb7a9` |

## 7. Attribution
Nom, ORCID 0009-0002-6414-9448 et anibal-amiot.com gardés (README, LISEZMOI, NOTICE) ; adresse électronique retirée du README. Aucune adresse électronique ne reste dans le dossier (vérifié par recherche). L'ancien `LICENSE` de la rév. 9 en porte une : il n'est pas repris.

## Contrôles
`SHA256SUMS.txt` régénéré (`sha256sum -c SHA256SUMS.txt` : tout OK). `python3 code/run_all.py --verifie` sur une copie propre : code de sortie 0, quatorze résultats enregistrés. « Limites assumées » du LISEZMOI inchangées : capacité sans encodeur, distances échantillonnées, hors rayon sans taux de réussite, modèle d'erreur, reprise.
