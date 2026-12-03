# Dossier Geo Pad 1.0.7 révision 10

## Démarrage

Depuis ce dossier, installer NumPy avec `python -m pip install -r code/requirements.txt` dans un environnement Python 3.10 ou ultérieur. Lancer ensuite `python code/run_all.py --verifie`. Le script exécute quatorze contrôles et met à jour `code/data/resultats-etablis.json`. Le compte rendu livré est dans `controles/run-review.log`.

Pour vérifier uniquement les blocs monochromes à parité paire, lancer `python code/verify_order18_parite.py --verifie`. Les paramètres positionnels 3 et 5 permettent de vérifier séparément les tores 18×18 et 30×30.

## Contenu

- `code/` contient le protocole, les tests, les données, le vecteur de référence public, les générateurs du dossier 47 et la licence.
- `notes/` contient les notes de construction originales et les indications pour les assemblages du dossier 47.
- `controles/` contient la sortie de la suite complète.
- `SHA256SUMS.txt` permet de vérifier l'intégrité des fichiers livrés avec `sha256sum -c SHA256SUMS.txt`, avant de relancer la suite.

## Portée des résultats

Les tores monochromes en blocs de côté b = 3 ou 5 et à parité paire ont une distance minimale en cases de 4b² modulo demi-décalage. La preuve est dans la section « Preuve du rayon et comportement hors rayon » de `code/README.md`. Elle garantit la correction de 17 ou 49 substitutions de teinte, après repérage des cases. Les tirages aléatoires contrôlent l'implémentation. Les témoins déterministes établissent un ex æquo à 18 ou 50 erreurs, puis une décision en faveur d'une autre forme à 19 ou 51 erreurs.

La famille monochrome à parité paire est une construction séparée. Son décodeur n'est pas raccordé au protocole de chiffrement. Les modes chiffrés d'ordres sources 18 et 30 du dossier 47 utilisent d'autres grilles, assemblées en 36×36 et 60×60. Le vecteur public fournit des données de test.

La famille monochrome ne donne pas les grilles 36×36 et 60×60 des modes du dossier 47. Ces dernières sont assemblées à partir des carrés sources, avec d'autres grilles et d'autres distances. Les deux ne doivent pas être confondus.

Hors du rayon de décodage unique, les contrôles se limitent à quelques cas déterministes. Ils illustrent des résultats possibles, sans exploration exhaustive des erreurs ni estimation d'un taux de réussite.

La page 34 du livre fournit le principe qui inspire cette famille, notamment la construction en blocs et l'équilibre des teintes. La construction du dossier ne reproduit pas l'assemblage de cette page.

## Dépendance de `parites3.py`

`code/dossier47/parites3.py` lit un fichier `table-solutions.csv` (une ligne par solution du corpus fini du dossier 47) qui n'est pas livré avec ce dossier. Sans lui, le script s'arrête avec un message qui nomme le fichier manquant. `parites3.py` n'appartient pas à la suite de `run_all.py` ; la suite des quatorze contrôles n'en dépend pas et n'a pas été modifiée.

## Auteur et licence

Anibal Edelberto Amiot — ORCID 0009-0002-6414-9448 — anibal-amiot.com. Code : AGPL-3.0-only, texte intégral dans `code/LICENSE`, mentions dans `code/NOTICE.md`. Modifications de cette révision : `CHANGES-rev10.md`.
