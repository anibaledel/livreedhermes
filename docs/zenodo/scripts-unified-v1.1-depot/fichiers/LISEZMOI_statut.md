# Statut de chaque compte : texte → script → sortie attendue → statut

Date de la vérification : 4 décembre 2026 (version 1.1). Commande : `bash run_all.sh [dossier des données Chladni v2.16]` (24 contrôles relancés sans ce dossier, 33 avec ; 0 écart). « Reproduit le [date] » = le script a été relancé à cette date et sa sortie contient le nombre du texte ; « non reproduit » = aucun script du dépôt ne produit le nombre. Renommages depuis la version 1.0 : `audit_independent.py` → `check_sources.py`, `audit_assemblage.py` → `check_assembly.py`.

## Article v0.16 (« From Ansate Crosses to Unified Patterns »)

| Compte du texte | Script | Sortie attendue | Statut |
|---|---|---|---|
| 8 paires, 512 mots, 512 grilles distinctes | `article-v0.16/dossier-v0.14/check_six_levels.py` | `Paires 8 mots 512 grilles distinctes 512` | reproduit le 3 déc. 2026 |
| équilibre 48/48/48, demi-décalage par une transposition (pour chacune des 512) | idem | `equilibre 48/48/48 et demi-decalage par transposition : tous verifies` | reproduit le 3 déc. 2026 |
| 128 classes sous renommage des teintes | idem ; `verify_quotients.py` | `Classes sous renommage global 128` ; `classes sous renommage 128` | reproduit le 3 déc. 2026 |
| 256 classes sous σ (demi-décalage) | `article-v0.16/scripts/verify_quotients.py` | `classes sous sigma 256` | reproduit le 3 déc. 2026 |
| 128 classes de 4 sous Γ (8 symétries du carré × σ × S3) | idem | `classes sous Gamma 128` ; `tailles des intersections [4] x 128` | reproduit le 3 déc. 2026 |
| 256 sources reconstruites, carrés magiques normaux de somme 111 | `article-v0.16/audit_independent/check_sources.py` | `"exact_reference_match": 256` | reproduit le 3 déc. 2026 |
| 64 compositions (planche 47), 64 sources à couverture monochrome, 16 classes sélectionnées | `article-v0.16/scripts/check_assembly.py` | `classes à quatre phases 64` ; `sources à couverture monochrome 64` ; `classes sélectionnées 16` | reproduit le 3 déc. 2026 (`check_assembly.py` travaille sur les données des sources et ne relit pas l'image de la planche 47) |
| 16 représentants → famille D*, mot n, renommage, 144 cellules | `article-v0.16/scripts/correspondance16.py` | `16 / 16 conformes au tableau` | reproduit le 3 déc. 2026 |
| source 2 : équilibre sans unification, cellules (0,1) et (2,2) | `article-v0.16/scripts/contre_exemple.py` | `permutations compatibles (sur 6) : 0` | reproduit le 3 déc. 2026 |
| types de motifs N = 6, 12, 18, 24, 30 ; 2¹² = 4 096 orientations | `article-v0.16/dossier-v0.14/verifier_type_motifs.py` | journal `verification-type-motifs.txt` (graine 20261203) | reproduit le 3 déc. 2026, octet pour octet |
| classification du corpus historique | `article-v0.16/dossier-v0.14/classify_code.py` | `classification-code-historique.json` | reproduit le 3 déc. 2026, octet pour octet (exige les données de Chladni v2.16, DOI 10.5281/zenodo.24631961 ; non incluses) |
| corpus de référence : 256 grilles, 128 paires, 64 classes à translation torique près | `article-v0.16/corpus_256/tools/corpus_256.mjs` | `OK    corpus : 256 grilles …` ; SHA-256 `61fc8864…` | reproduit le 3 déc. 2026 |
| figures 4 et 5 (graine 20261203) | `article-v0.16/dossier-v0.14/figures_v014.py` | JSON des planches et deux SVG | SVG et JSON reproduits, export PNG non reproduit (inkscape absent) |
| figures 1, 2, 3 et 6 | — | — | PNG sans script, appariement établi d'après les légendes de l'article (`article-v0.16/figures/`) |

Figures 1, 2, 3 et 6 : PNG sans script, appariement établi d'après les légendes de l'article (accepté par l'auteur le 3 déc. 2026) : 1 `figure-parcours-unified.png` ; 2 `figure-pavage-demi-decalage.png` ; 3 `figure-contre-exemple.png` ; 4 `figure-huit-parametres` ; 5 `figure-comparaison-trois-motifs` ; 6 `figure-lecture-triangulaire.png`. `figure-type-et-corpus` est fourni en plus.

## Vérification du champ unifié (version 1.1)

Commandes : voir `README.md`. Tous : reproduit le 4 déc. 2026.

| Compte du texte | Script (dossier) | Sortie attendue | Statut |
|---|---|---|---|
| 512 grilles ; 256 classes sous σ, 128 sous renommage, 128 de 4 sous Γ, 128 sous translations, 64 sous translations + renommage ; stabilisateurs triviaux | `verify_translations.py` (`checks/supplementary-data`) | `"half_shift": 256`, `"renaming": 128`, `"translations": 128`, `"translations_and_renaming": 64`, `"1": 512` | reproduit le 4 déc. 2026 |
| 256 grilles à quatre miroirs de centre commun | `check_shifted_axes.py` (`checks`) | `'four_pure_mirrors_with_common_geometric_centre': 256` | reproduit le 4 déc. 2026 |
| 288 + 3 200 = 3 488 formes, intersection vide | `check_union.py` (`checks`) | `'between': 288, 'centre': 3200, 'intersection': 0, 'union': 3488` | reproduit le 4 déc. 2026 |
| M(6) = 76 038 144 | `enumerate_N6.py` (`checks`) | `'grids_traversed': 76038144` | reproduit le 4 déc. 2026 |
| 128 grilles à quatre miroirs ; candidats 7 104 / 69 888, retenus 576 / 6 400 | `verify_checks.py` (`checks`) | `'historical_four_mirror_grids': 128` ; `'candidates': 7104, 'retained': 576` ; `'candidates': 69888, 'retained': 6400` | reproduit le 4 déc. 2026 (exige les données de Chladni v2.16) |
| Burnside N = 6 : 2 112 528 ; N = 12 : 15 540 275 806 806 461 722 528 378 006 720 ; 64 champs à quatre miroirs | `general.py` (`extensions`) | `"translation_classes_fixed_transposition": 2112528` ; `15540275806806461722528378006720` ; `ALL 64 mirror solutions belong to the historical code` | reproduit le 4 déc. 2026 |
| 180 comptes de points fixes | `check_burnside_graph.py` (`extensions`) | `agrees with all 180 Burnside fixed-field counts` | reproduit le 4 déc. 2026 |
| distances de Hamming (graine 20261204) | `distances.py` (`extensions`) | supports fixes 14–44, tous supports 52–91 | reproduit le 4 déc. 2026 |
| 256 grilles, 128 paires, 64 classes sans numérotation King Wen | `corpus_256_reproducible.py` (`extensions`) | `256 grids, 128 half-shift pairs, 64 full-translation classes` | reproduit le 4 déc. 2026 |
| candidats et drapeaux reconstruits | `rebuild_four_axes.py` (`extensions`) | `'generated': 7104` … `'flag_mismatches': 0` | reproduit le 4 déc. 2026 (exige les données de Chladni v2.16) |

Les fichiers de résultats livrés (`results.json`, `between-membership.json`, `centre-membership.json`, `general-results.json`, `burnside-cross-check.json`, `distance-results.json`, `corpus-256-mathematical.json`, `perfect_flags-recomputed.json`, `.npz`) sont retrouvés octet pour octet par `run_all.sh`. `enumeration-N6.json` et `independent-flags-results.json` ne diffèrent des sorties relancées que par leurs champs de durée.

## Unified Patterns v2.19

| Compte du texte | Script | Statut |
|---|---|---|
| 172 motifs à l'ordre 18 (tiers sectoriels) | aucun script du dépôt | compte de l'auteur, non reproduit par un script du dépôt à la date du dépôt |
| 379 920 = 16 × 23 745 à l'ordre 30 | aucun script du dépôt | compte de l'auteur, non reproduit par un script du dépôt à la date du dépôt |
| 3t² − 1 bits libres | aucun script du dépôt | compte de l'auteur, non reproduit par un script du dépôt à la date du dépôt |
| 858 familles de 256 à l'ordre 18 | aucun script du dépôt | compte de l'auteur, non reproduit par un script du dépôt à la date du dépôt |
| certificats | aucun script du dépôt ; archives non jointes | compte de l'auteur, non reproduit par un script du dépôt à la date du dépôt |

## Scripts réécrits
`verify_quotients.py`, `check_assembly.py`, `correspondance16.py`, `contre_exemple.py` (avec `common.py` et `data/`) : réécrits à la demande de l'auteur le 3 déc. 2026 ; `check_assembly.py` travaille sur les données des sources et ne relit pas l'image de la planche 47.

## Écart connu
`check_sources.py` ne produit pas la clé `nonregular_witness` que porte `audit-results.json` du dossier de relecture ; tous les nombres sont identiques.

## Nombres de la version 1.0 conservés
Les lignes de l'article v0.16 ci-dessus ont été relancées le 4 déc. 2026 sur le paquet 1.1 : mêmes sorties qu'au 3 déc. 2026.

## Termes
Loi du tiers, demi-décalage, tiers sectoriels : https://anibal-amiot.com/lexique.html#loi-du-tiers · https://anibal-amiot.com/lexique.html#demi-decalage-demi-periode · https://anibal-amiot.com/lexique.html#tiers-sectoriels
