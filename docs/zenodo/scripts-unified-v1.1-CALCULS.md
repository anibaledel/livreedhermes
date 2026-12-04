# Calculs de la passe suivante (prompt 359, partie A) — résultats du 4 décembre 2026

Machine : conteneur de session (durées dépendantes de la machine). Aucune donnée n'est modifiée : les scripts lisent `jeu-unifie-96.json` (512 grilles) et, pour 4, les données de Chladni v2.16 (DOI 10.5281/zenodo.24631961). Tous se lancent depuis `article-v0.20/calculs/` du paquet v1.1 ; `bash run_all.sh chemin/vers/chladni216` les relance et compare (17 OK, 0 écart, 1 non relancé = export PNG des figures 4 et 5 ; journaux : `scripts-unified-v1.1-run_all-avec-chladni.txt` et `…-sans-chladni.txt`).

**Définitions retenues (relues dans les sources, rien d'inventé).** Champ unifié d'ordre N : g sur (Z/N)², trois teintes, g(x + (N/2, N/2)) = π(g(x)), π une transposition (sa teinte fixe est celle du champ), effectifs égaux N²/3 (`check_six_levels.py`, `enum4.py`). Le nombre 76 038 144 est C(18, 6) · 2¹², exactement celui du prompt : il se retrouve par ce calcul, ce qui confirme la définition. Support S = `fixed_support` de `classification-code-historique.json`, identique pour les 512 grilles, 48 cases ; les 512 grilles ont la teinte fixe 1 (256 grilles) ou 2 (256 grilles). Miroirs H, V, D, A : cartes de `enum4.py`, faute du « rapport de résolution », qui n'a pas été fourni.

## 1. Burnside, classe générale (à translation près)
| Quantité | Valeur | Méthode |
|---|---|---|
| N = 6, champs, une teinte fixe | 76 038 144 | énumération (`enumerer_N6_translations.c`) et formule |
| N = 6, classes sous les 36 translations, une teinte fixe | **2 112 528** (trois teintes fixes : 6 337 584) | énumération complète ET Burnside : identiques |
| N = 12, champs, une teinte fixe | 2 237 799 716 180 130 446 044 365 953 433 600 = C(72, 24) · 2⁴⁸ | formule |
| N = 12, classes sous les 144 translations, une teinte fixe | **15 540 275 806 806 461 722 528 378 006 720** (trois teintes fixes : 46 620 827 420 419 385 167 585 134 020 160) | Burnside : les points fixes des 144 translations se calculent tous exactement, aucune ne résiste |
| Rang du corpus | **512 grilles dans 128 classes** (64 pour la teinte fixe 1, 64 pour la teinte fixe 2), sur 4,66 · 10³¹ classes à trois teintes fixes (3,11 · 10³¹ pour les deux du corpus) | `burnside_translations.py` |
Points fixes d'une translation t : 0 si σ = (6, 6) est dans le groupe engendré par t ; sinon, avec m l'ordre de t et P = 72/m paires de t-orbites échangées par σ, C(P, 24/m) · 2^(P − 24/m) (m divise 24). Pas d'énumération à N = 12 : environ 2 · 10³³ champs par teinte fixe.

## 2. Distances au plus proche des 512 grilles nommées (Hamming sur 144 cases, teintes nommées, sans translation ; 10⁵ champs, graine 359)
| Cas | min | médiane | max | Remarque |
|---|---|---|---|---|
| support S, teinte fixe 1 | 12 | 30 | 44 | histogramme complet imprimé par le script (pas de 2, car les champs diffèrent par paires σ) |
| support S, teinte fixe 2 | 12 | 30 | 44 | idem |
| support aléatoire (24 paires de teinte fixe tirées, teinte fixe 1 ou 2) | 50 | 82 | 91 | |
Le témoin de 358 « à 85 » n'est pas reproductible ici (`results.json` absent) ; à titre d'ordre de grandeur, 85 est dans le corps de la distribution à support aléatoire (5 119 champs sur 10⁵ exactement à 85) et très au-delà du maximum 44 à support S.

## 3. Quatre miroirs dans la classe générale (support S, 2⁴⁸ champs par teinte fixe)
Entre les cases (a = 11) : 2²⁴ = 16 777 216 par miroir seul ; 2¹² = 4 096 pour H+V et pour D+A ; **64 = 2⁶ pour tout autre ensemble, dont les quatre ensemble (H+V+D+A)**. Corpus : 256 grilles invariantes par un miroir seul, 128 par H+D, H+A, V+D, V+A et par les quatre : **128 = 2 teintes fixes × 64**, exactement les champs invariants par les quatre miroirs, tous dans le corpus. Centres de cases (a = 0) : S n'est pas invariant par H, V ni A : 0 champ ; D seul : 2²⁴ (256 grilles du corpus).

## 4. Indicateurs bicolores, recalcul indépendant
`indicateurs_bicolores.mjs` régénère les candidats sans lire `four_axes_all.json` : 7 104 entre les cases (2 368 par teinte fixe) et 69 888 sur les centres (23 296 par teinte fixe) ; puis l'indicateur « parfaite » sans lire `perfect_flags.json`. Définition retrouvée dans `read.mjs` (Chladni v2.16) : lecture binaire définie (`lecture-binaire.js`), aires V et M égales à 72, lecture de la grille décalée de (6, 6) = lecture inverse (bits complémentés). Résultat : **576 et 6 400 parfaites, identiques ensemble par ensemble à `perfect_flags.json`** (0 absente, 0 en plus). Toutes les grilles parfaites ont la même teinte fixe (indice 2) ; les teintes fixes 0 et 1 n'en ont aucune.

## 5. `corpus_256.mjs` rejoué avec les fichiers du dépôt 288 formes v1.3
Fichiers : `scripts-article/` de `formes-quatre-axes-288-v1.3.zip` (10.5281/zenodo.24689476). Commande : `node tools/corpus_256.mjs --verifie` puis `node tools/corpus_256.mjs`, depuis `scripts-article/`. Sortie : `OK    corpus : 256 grilles (4 paires de familles × 64 hexagrammes), 128 paires {motif, négatif}, 64 classes à translation torique près ; 72 sombres / 72 clairs et lecture inversée par le décalage (6, 6) sur 256 sur 256.` et `SHA-256 61fc8864de64403710da17b33500b90c872da3872882df0da79e844388ed97aa` ; durée 0,7 s. `tools/corpus_256.mjs` (`f2d1b7e31828d4d2db7eb8fecc34c7e6757716d7fa16922bf2566a8f6008b495`) est identique à celui du paquet v1.0.

## 6. Scripts, SHA-256, durées, statut
| Script | SHA-256 | Durée | Statut |
|---|---|---|---|
| `burnside_translations.py` | `fcbfc97e138f09fd7dddd96ef9d9923df5f54e9092dada2cc8d324eb5e7b43ea` | 0,6 s | reproduit le 4 déc. 2026 |
| `enumerer_N6_translations.c` | `f3e1aac5e46770bb96766d23f597c7fd222c6ded6534126498147ef1b8807a9b` | 1 s | reproduit le 4 déc. 2026 |
| `distances_champs.py` | `58c225d4e7a2446d98a53ad5dda5bb1860896380abaa1bd4e3fe9859c245d370` | 9 s | reproduit le 4 déc. 2026 (numpy ≥ 2, PCG64) |
| `quatre_miroirs.py` | `739cd73e6aeba0e4900a78ba581aad1b9c819655ae0b4bab3898a965583e821d` | 0,4 s | reproduit le 4 déc. 2026 |
| `indicateurs_bicolores.mjs` | `2bb2978b8c334613a9519accf842d4c2e05b86ce7f53ae8d29ffc24e85f52b83` | 2 s | reproduit le 4 déc. 2026 |
| `corpus_256.mjs` (dépôt 288 v1.3) | `f2d1b7e3…` | 0,7 s | reproduit le 4 déc. 2026 |
Aucun écart avec un nombre déjà annoncé (576, 6 400, 7 104, 69 888, 128, 256, 64, 61fc8864…).

## Non fait
Les six pièces annoncées par le prompt (`enumerate_N6.py`, `verify_translations_v019.py`, `check_shifted_axes.py`, `between-membership.json`, `centre-membership.json`, `results.json`) n'ont pas été fournies : leurs contenus ne sont pas dans le dépôt ni dans les pièces jointes, et je ne les ai pas réécrits à leur place. Le « témoin de 358 à 85 » et le « rapport de résolution » (cartes des miroirs) manquent aussi.
