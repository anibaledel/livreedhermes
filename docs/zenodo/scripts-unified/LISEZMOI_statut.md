# Statut de chaque compte : texte → script → sortie attendue → statut

Date de la vérification : 3 décembre 2026. Commande : `bash run_all.sh [dossier des données Chladni v2.16]` (11 contrôles relancés sans ce dossier, 12 avec ; 0 écart). « Reproduit » = le script a été relancé le 3 déc. 2026 et sa sortie contient le nombre du texte.

## Article v0.16 (« From Ansate Crosses to Unified Patterns »)

| Compte du texte | Script | Sortie attendue | Statut |
|---|---|---|---|
| 8 paires, 512 mots, 512 grilles distinctes | `article-v0.16/dossier-v0.14/check_six_levels.py` | `Paires 8 mots 512 grilles distinctes 512` | reproduit le 3 déc. 2026 |
| équilibre 48/48/48, demi-décalage par une transposition (pour chacune des 512) | idem | `equilibre 48/48/48 et demi-decalage par transposition : tous verifies` | reproduit le 3 déc. 2026 |
| 128 classes sous renommage des teintes | idem ; `verify_quotients.py` | `Classes sous renommage global 128` ; `classes sous renommage 128` | reproduit le 3 déc. 2026 |
| 256 classes sous σ (demi-décalage) | `article-v0.16/scripts/verify_quotients.py` | `classes sous sigma 256` | reproduit le 3 déc. 2026 |
| 128 classes de 4 sous Γ (8 symétries du carré × σ × S3) | idem | `classes sous Gamma 128` ; `tailles des intersections [4] x 128` | reproduit le 3 déc. 2026 |
| 256 sources reconstruites, carrés magiques normaux de somme 111 | `article-v0.16/audit_independent/audit_independent.py` | `"exact_reference_match": 256` | reproduit le 3 déc. 2026 |
| 64 compositions (planche 47), 64 sources à couverture monochrome, 16 classes sélectionnées | `article-v0.16/scripts/audit_assemblage.py` | `classes à quatre phases 64` ; `sources à couverture monochrome 64` ; `classes sélectionnées 16` | reproduit le 3 déc. 2026 (`audit_assemblage.py` travaille sur les données des sources et ne relit pas l'image de la planche 47) |
| 16 représentants → famille D*, mot n, renommage, 144 cellules | `article-v0.16/scripts/correspondance16.py` | `16 / 16 conformes au tableau` | reproduit le 3 déc. 2026 |
| source 2 : équilibre sans unification, cellules (0,1) et (2,2) | `article-v0.16/scripts/contre_exemple.py` | `permutations compatibles (sur 6) : 0` | reproduit le 3 déc. 2026 |
| types de motifs N = 6, 12, 18, 24, 30 ; 2¹² = 4 096 orientations | `article-v0.16/dossier-v0.14/verifier_type_motifs.py` | journal `verification-type-motifs.txt` (graine 20261203) | reproduit le 3 déc. 2026, octet pour octet |
| classification du corpus historique | `article-v0.16/dossier-v0.14/classify_code.py` | `classification-code-historique.json` | reproduit le 3 déc. 2026, octet pour octet (exige les données de Chladni v2.16, DOI 10.5281/zenodo.24631961 ; non incluses) |
| corpus de référence : 256 grilles, 128 paires, 64 classes à translation torique près | `article-v0.16/corpus_256/tools/corpus_256.mjs` | `OK    corpus : 256 grilles …` ; SHA-256 `61fc8864…` | reproduit le 3 déc. 2026 |
| figures 4 et 5 (graine 20261203) | `article-v0.16/dossier-v0.14/figures_v014.py` | JSON des planches et deux SVG | SVG et JSON reproduits, export PNG non reproduit (inkscape absent) |
| figures 1, 2, 3 et 6 | — | — | PNG sans script, appariement établi d'après les légendes de l'article (`article-v0.16/figures/`) |

Figures 1, 2, 3 et 6 : PNG sans script, appariement établi d'après les légendes de l'article (accepté par l'auteur le 3 déc. 2026) : 1 `figure-parcours-unified.png` ; 2 `figure-pavage-demi-decalage.png` ; 3 `figure-contre-exemple.png` ; 4 `figure-huit-parametres` ; 5 `figure-comparaison-trois-motifs` ; 6 `figure-lecture-triangulaire.png`. `figure-type-et-corpus` est fourni en plus.

## Unified Patterns v2.19

| Compte du texte | Script | Statut |
|---|---|---|
| 172 motifs à l'ordre 18 (tiers sectoriels) | aucun script du dépôt | compte de l'auteur, non reproduit par un script du dépôt à la date du dépôt |
| 379 920 = 16 × 23 745 à l'ordre 30 | aucun script du dépôt | compte de l'auteur, non reproduit par un script du dépôt à la date du dépôt |
| 3t² − 1 bits libres | aucun script du dépôt | compte de l'auteur, non reproduit par un script du dépôt à la date du dépôt |
| 858 familles de 256 à l'ordre 18 | aucun script du dépôt | compte de l'auteur, non reproduit par un script du dépôt à la date du dépôt |
| certificats | aucun script du dépôt ; archives non jointes | compte de l'auteur, non reproduit par un script du dépôt à la date du dépôt |

## Scripts réécrits
`verify_quotients.py`, `audit_assemblage.py`, `correspondance16.py`, `contre_exemple.py` (avec `common.py` et `data/`) : réécrits à la demande de l'auteur le 3 déc. 2026 ; `audit_assemblage.py` travaille sur les données des sources et ne relit pas l'image de la planche 47.

## Écart connu
`audit_independent.py` ne produit pas la clé `nonregular_witness` que porte `audit-results.json` du dossier de relecture ; tous les nombres sont identiques.

## Termes
Loi du tiers, demi-décalage, tiers sectoriels : https://anibal-amiot.com/lexique.html#loi-du-tiers · https://anibal-amiot.com/lexique.html#demi-decalage-demi-periode · https://anibal-amiot.com/lexique.html#tiers-sectoriels
