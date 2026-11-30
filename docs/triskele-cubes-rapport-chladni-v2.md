# Triskèle de compléments — l'étape 5 refaite avec les aplats de la note Chladni v2.16 (prompt 323)

Branche `claude/triskele-cubes` : rien sur `main`, rien de publié ni déposé. Script : `tools/chladni_aplats_v2.py` (`--verifie` recompare à `docs/triskele-cubes-chladni-v2-sortie.txt`, 160 lignes, environ 20 s ; il réutilise `tools/triskele_cubes.py` pour les 64 carrés). Les étapes 2 à 4 et 6 du prompt 322 sont inchangées. Aucun sens n'est attribué aux motifs.

## Source et sections citées
Note « From a Jacquard Axis Grammar to Eigenmodes… » v2.16 (`chladni-expanded-note-v2.16.docx`, dans le dépôt Zenodo 10.5281/zenodo.24631961, dossier `manuscrit/`). Le fichier joint n'étant pas dans la session, je l'ai lu dans ce dépôt. Données copiées à l'octet près dans `data/chladni-v2.16/` (`catalogue-axes.json`, `generateurs_v2.json`, CC BY 4.0).
- **§3.1** les sept niveaux orthogonaux ; **§3.7** (« Which drawings a plate can show », que le prompt range sous §3.6) : 127 = 2⁷ − 1 unions de niveaux complets sur les 4 095 unions des douze éléments de la seconde découpe.
- **Règle de parité** (introduction du §4, avec `scripts/regle_parite.py` de la note) : région sombre selon la parité du nombre de bandes d'axes séparant du repère ; XOR sur les **systèmes de bandes** dédoublonnés, pas sur la liste des droites.
- **§4.1** Théorème 2 (mode guidé (4,0)) ; **§4.2** Théorème 3 (cos(4πx/a) ± cos(4πy/a) : T1 YANG MUT et T1 YANG) ; **§4.3** le produit φ(x)φ(y) (4,4), K = 32, n'a de lignes de niveau droites qu'à zéro : je ne l'ai pas traité comme un aplat droit (il n'entre que comme mode, par ses signes).
- **§4.7** Théorème 5 et sa table : les onze accords T0 sont exactement des motifs de signe de modes explicites sur un seul cercle K ; **§4.8** Théorème 6 : yaiy, ayiy, yayiiy, ayyiiy exclus ; **§4.9** la recherche exhaustive sur 32 767 unions.

## Ensembles d'aplats construits
(a) 127 unions des sept générateurs diagonaux (L0, L30, …, L180), par la règle de parité. (b) les onze accords T0 avec K (4, 4, 8, 8, 16, 20, 20, 32, 40, 40, 80), représentants de la table du §4.7. (c) pour chaque K ≤ 40 (m, n ≤ 6) : toutes les combinaisons à coefficients 0 ou ±1 (au signe global près) des modes d'un même sous-espace propre, **guidés** (cos·cos et permutés : 104 aplats) et **appuyés** (sin·sin et permutés : 48 aplats), ce qui contient les symétrisés Σ et Δ de la note. (d) les 32 767 unions des 15 générateurs de la seconde découpe et (e) les 65 535 unions des 16 familles de la première découpe, par la règle de parité (étape 3).

Contrôle interne : le motif de signe du mode de la table du §4.7, lu aux centres des cases, égale la figure de parité de l'accord pour les onze accords (écart 0 case sur les cases non nodales), et les quatre accords du Théorème 6 n'ont pas de mode. L'implémentation lit donc la note comme elle le dit.

## Échantillonnage et lignes nodales
- **C8 (principal)** : les 1 152 barycentres de triangles de la note (8 par case). Aucun ne tombe sur une ligne, donc aucune ambiguïté. Une forme (masque de cases) est relevée sur les 8 triangles de chaque case ; une coïncidence exacte exige l'égalité des 1 152 signes. Une figure dont une ligne coupe une case ne peut donc pas égaler une forme : seuls 15 aplats par ensemble sont constants sur chaque case.
- **C1 (secondaire)** : les 144 centres de cases, où beaucoup de lignes passent. Une case dont le centre est sur une ligne est **nodale**. Traitement explicite : (i) strict : on ne compare que les aplats sans case nodale ; (ii) à titre indicatif, jokers : les cases nodales ne comptent ni pour ni contre, avec le nombre de cases nodales de l'aplat. Les coïncidences avec jokers à 96 cases nodales (deux tiers de la grille libres) ne sont pas une preuve : elles apparaissent d'elles-mêmes (1 152 à 1 232 cas dans (d) et (e)), et le mode (4,4) (80 cases nodales) coïncide ainsi avec 16 carrés (relation ~F) sur ses 64 cases définies, sans que cela dise que la région est la forme.
- Relations testées pour un aplat A : A = F, A = complément de F (96 cases), A = σF, A = σ·complément de F. Distance : nombre d'échantillons où A diffère de la cible.

## Résultats : forme × famille d'aplats (distances minimales)
| Famille d'aplats | exacts (C8) | distance minimale C8, en triangles (cases = /8) jaune / gris / jonction | exacts (C1 strict) | distance minimale C1, en cases jaune / gris / jonction |
|:---|:---:|:---|:---:|:---|
| (a) 127 unions diagonales | 0 | 320 / 320 / 320 | 0 | aucun aplat sans case nodale |
| (b) onze accords T0 | 0 | 320 / 320 / 320 | 0 | 72 / 72 / 72 (yi, appuyé SS(2,2), K = 8) |
| (c) guidé, K ≤ 40 | 0 | 320 / 320 / 320 | 0 | 48 / 48 / 48 (K = 4) |
| (c) appuyé, K ≤ 40 | 0 | 256 / 256 / 296 | 0 | 28 / 28 / 40 (K = 26 et K = 10) |
| (d) 32 767 unions, seconde découpe | 0 | 192 / 192 / 320 | 0 | 32 / 32 / 48 (YI4) |
| (e) 65 535 unions, première découpe | 0 | 192 / 192 / 320 | 0 | 32 / 32 / 48 (T2 YIN) |
Aucune coïncidence exacte, ni pour F, ~F, σF, σ~F, ni à 6 cases près (48 triangles) en C8, pour aucun des 64 carrés. Les tables par relation (carrés sur 64 ayant un aplat exact : 0 partout), avec le K et le mode du meilleur aplat, sont dans la sortie.

## Étape 3 — la forme est-elle obtenue par la règle de parité ?
Non, pour aucune des trois formes et aucun des 64 carrés : 0 coïncidence exacte contre les 127 unions diagonales, les 32 767 unions des 15 générateurs et les 65 535 unions des 16 familles, ni pour F ni pour ~F ni pour σ. Les formes sont des masques de 48 cases ; parmi toutes ces unions, seules 15 par ensemble ont une figure constante sur chaque case, et aucune n'est une forme. Distance minimale : jaune et gris 192 triangles (24 cases), jonction 320 triangles (40 cases) en C8.

## Verdicts
| Énoncé | Verdict |
|:---|:---|
| Une forme est un aplat exact : union de niveaux complets (a), accord T0 (b), motif de signe d'un mode d'un sous-espace K ≤ 40 (c) | réfuté (0 sur 64 carrés × 3 formes × 4 relations, C8 et C1 strict) |
| Une forme est obtenue par la règle de parité à partir d'une union de familles d'axes ((d), (e)) | réfuté (0 sur 64 carrés × 3 formes) |
| Une forme est à 6 cases près d'un aplat | réfuté (0 ; distance minimale 24 cases en C8 pour (d) et (e), 32 pour les modes appuyés) |
| La restriction du prompt 322 (49 modes cos·cos ±) était trop étroite | vrai en principe, mais sans effet sur le résultat : l'ensemble élargi donne aussi 0 |
| Le contrôle interne : les accords T0 de la note sont des motifs de signe de modes | vérifié pour les onze (écart 0), les quatre du Théorème 6 sans mode |
Point ouvert : le mode (4,4) et les aplats à 80 cases nodales coïncident avec des cas par jokers ; cela ne se compte pas comme coïncidence.

## Image
`docs/triskele-cubes/planche-chladni-v2-meilleurs-aplats.png` : pour chaque forme (jaune, gris, jonction), de gauche à droite : le motif d'origine, la forme, le meilleur aplat C8 (niveau de gris = part de triangles sombres de la case ; en rouge, les cases où il diffère de la forme).
