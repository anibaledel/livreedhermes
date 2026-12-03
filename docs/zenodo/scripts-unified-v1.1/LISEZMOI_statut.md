# Statut de chaque compte : texte → script → sortie attendue → statut

Date de la vérification : 3 décembre 2026 (version 1.0). Commande : `bash run_all.sh [dossier des données Chladni v2.16]` (11 contrôles relancés sans ce dossier, 12 avec ; 0 écart). « Reproduit » = le script a été relancé le 3 déc. 2026 et sa sortie contient le nombre du texte.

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

## Calculs de la passe v0.20 (version 1.1 du dépôt) — `article-v0.20/calculs/`

Date de la vérification : 4 décembre 2026 (conteneur de session ; `bash run_all.sh chemin/vers/chladni216` : 17 OK, 0 écart, 1 non relancé, l'export PNG des figures 4 et 5). Les durées dépendent de la machine. Les lignes de ce tableau se relancent depuis `article-v0.20/calculs/` ; « corpus » = les 512 grilles de `jeu-unifie-96.json` (`article-v0.16/dossier-v0.14/upload/`).

| Compte du texte | Script et commande | Sortie attendue | Durée | Statut |
|---|---|---|---|---|
| Champs unifiés d'ordre 6, une teinte fixe : 76 038 144 = C(18, 6) · 2¹² | `enumerer_N6_translations.c` : `gcc -O2 -fopenmp -o enumerer_N6 enumerer_N6_translations.c && ./enumerer_N6` | `champs unifiés d'ordre 6 énumérés (teinte fixe 2) : 76038144` | 1 s | reproduit le 4 déc. 2026 |
| Classes à translation près, N = 6, une teinte fixe : 2 112 528 (6 337 584 pour les trois teintes fixes) | même script (énumération, 36 translations) ; `burnside_translations.py` (Burnside) | `classes sous les 36 translations : 2112528` ; `N=6 : classes à translation près, pour une teinte fixe : 2112528` | 1 s ; 0,6 s | reproduit le 4 déc. 2026, par les deux méthodes |
| Classes à translation près, N = 12, une teinte fixe : 15 540 275 806 806 461 722 528 378 006 720 (trois teintes fixes : 46 620 827 420 419 385 167 585 134 020 160) | `python3 burnside_translations.py` (formule de Burnside, exacte en entiers : les points fixes des 144 translations se calculent tous exactement) | `N=12 : classes à translation près, pour une teinte fixe : 15540275806806461722528378006720` | 0,6 s | reproduit le 4 déc. 2026 (calcul exact ; pas d'énumération à N = 12) |
| Rang du corpus : 512 grilles dans 128 classes de translation (64 par teinte fixe 1 et 2) | `python3 burnside_translations.py` | `corpus : 512 grilles distinctes ; classes de translation occupées par teinte fixe : {2: 64, 1: 64} ; au total 128` | 0,6 s | reproduit le 4 déc. 2026 |
| Distance de Hamming au plus proche des 512 grilles, support S, teinte fixe 1 ou 2 : min 12, médiane 30, max 44 (10⁵ champs, graine 359) | `python3 distances_champs.py` | `support S, teinte fixe 1 : n = 100000, min 12, médiane 30, max 44` (et teinte 2) ; histogramme complet imprimé | 9 s | reproduit le 4 déc. 2026 (dépend de numpy ≥ 2, générateur PCG64) |
| Même distance, support aléatoire : min 50, médiane 82, max 91 | idem | `support aléatoire (teinte fixe 1 ou 2) : n = 100000, min 50, médiane 82, max 91` | idem | reproduit le 4 déc. 2026 |
| Champs invariants par H, V, D, A (entre les cases, a = 11) : 2²⁴ par miroir, 2¹² pour H+V et D+A, 2⁶ = 64 pour tout autre ensemble, dont les quatre ; 128 grilles du corpus invariantes par les quatre (64 par teinte fixe) | `python3 quatre_miroirs.py` | `H+V+D+A  champs invariants : 64  (6 composantes)  ; grilles du corpus invariantes : 128 sur 512` ; pour a = 0 (centres de cases), S n'est pas invariant par H, V, A : 0 | 0,4 s | reproduit le 4 déc. 2026 ; les cartes sont celles de `enum4.py` (Chladni v2.16), faute du rapport de résolution |
| Candidats : 2 368 (entre les cases) et 23 296 (centres de cases) par teinte fixe ; indicateurs « parfaite » : 576 et 6 400 | `node indicateurs_bicolores.mjs chemin/vers/rb` (régénère sans lire `perfect_flags.json`, puis compare) | `OK : candidats et indicateurs identiques à ceux du dépôt Chladni v2.16` | 2 s | reproduit le 4 déc. 2026 (définition de l'indicateur : `read.mjs` de Chladni v2.16) |

Corpus de 256 grilles rejoué avec `scripts/extract-hexagram-data.js` et `tirage-livree-hermes.html` du dépôt 288 formes v1.3 (10.5281/zenodo.24689476, `scripts-article/`) : `node tools/corpus_256.mjs --verifie` donne `OK    corpus : 256 grilles (4 paires de familles × 64 hexagrammes), 128 paires {motif, négatif}, 64 classes à translation torique près…`, SHA-256 `61fc8864…`, 0,7 s ; `tools/corpus_256.mjs` est identique, octet pour octet, à celui de ce dépôt (`f2d1b7e3…`).

Pièces annoncées pour cette version et absentes de ce paquet : `enumerate_N6.py`, `verify_translations_v019.py`, `check_shifted_axes.py`, `between-membership.json`, `centre-membership.json`, `results.json` (second témoin, graine 358) : non fournis à la date de ce paquet, donc non reproduits ici. `jeu-unifie-96.json` et `classification-code-historique.json` sont déjà dans la version 1.0 (`article-v0.16/dossier-v0.14/upload/` et `scripts/data/` ; `dossier-v0.14/`).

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
