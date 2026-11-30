# Triskèle de compléments aux angles des cubes — rapport (prompt 322)

Branche `claude/triskele-cubes` seulement : rien n'est publié, rien n'est déposé. Script : `tools/triskele_cubes.py` (`--verifie` recompare à `docs/triskele-cubes-sortie.txt`, 223 lignes, environ 25 s). Aucun sens n'est attribué aux motifs.

## Définitions retenues

- **Les 64 carrés** : les 64 assemblages d'ordre 12 de `data/transcription-64.json` (quatre blocs 6×6 du damier de `data/referent_256_v3.json`, lus par `tools/lldh_commun.py::assemblage`). Quatre couleurs : jaune, vert (#94abbc), rouge, bleu.
- **Les trois formes** (définition confirmée par Anibal) : jaune = cases jaunes ; gris = cases « vert » ; jonction = union des cases bleues et rouges. Chaque carré : 48 + 48 + 48 cases, partition exacte (64 carrés sur 64).
- **σ** = translation (6, 6) du tore 12×12. **Complément** = l'effet de σ. Le complément au sens ensembliste (96 cases) ne peut pas être σM (48 cases) : le test porte donc sur σM = M ou σM = autre forme.
- **Famille d'un carré** (étape 3) : son « fond » dans `transcription-64.json` (gris, ciel, nuit, bleu foncé : 16 carrés chacun). Choix de ma part ; à corriger si les familles de l'œuvre sont autres.
- **Aplats du spectre (étape 5)** : le texte de la note Chladni n'est pas dans le dépôt (seule sa fiche Zenodo y est). J'ai pris : modes de plaque carrée ψ± = cos(mπx)cos(nπy) ± cos(nπx)cos(mπy), 0 ≤ m ≤ n ≤ 6, échantillonnés au centre des 144 cases ; aplats = régions {ψ>0} et {ψ<0}. 49 modes. À confronter à la définition exacte de la note.
- **Cube** : les habillages de `tools/cube_edges.py` (un élément de D4 par face, règle d'arête π). Triskèle, au sommet v : rotation r d'ordre 3 autour de la diagonale ; voisinage = trois blocs k×k (k = 1 : les trois cases d'angle ; k = 6 : trois quadrants).
  - T0 : angles sur la teinte fixée par π. T1 : X(r(p)) = X(p). T2 : teinte(r(p)) = π(teinte(p)).
  - T3 (ajouté) : chacune des trois réflexions s_ij (plan contenant la diagonale, échangeant les faces i et j) envoie la teinte sur son complément π : teinte(s_ij(p)) = π(teinte(p)). À k = 1, c'est la règle d'arête elle-même.

## Étape 1 — données
`data/transcription-64.json` (64 entrées : rang, colonne, trigrammes, fond) + `data/referent_256_v3.json` (256 formes 6×6, quatre couleurs) → carrés 12×12. Rien n'est ambigu une fois la définition ci-dessus fixée. Seuls **16 des 64 carrés** sont des grilles du corpus des 512 (à renommage de teintes près), tous dans la famille {YANG-MUT}, **aucun habillable sur un cube** (0 sur 16) ; les 48 autres ne sont pas dans le corpus. Les familles qui habillent un cube (256 grilles, 512 triplets) sont des grilles Φ(n, A, B) du référent 360, pas ces carrés.

## Étapes 2 à 4 — résultats (voir la sortie pour les tableaux complets)
- Partition : 64/64. Aucune case restante.
- Entre deux carrés (2 016 paires ; 480 du même fond), |∩| de deux formes varie de 0 à 48 ; jaune∩jonction ≤ 32 et jonction∩jonction ≥ 16 ; ∪ et Δ se déduisent (96 − ∩, 96 − 2∩).
- σ : jaune fixé par σ dans 8 carrés, gris fixé dans 8, jonction fixée dans **0**. σ envoie (jaune, gris, jonction) sur (jonction, gris, jaune) dans 8 carrés (gris fixé, jaune et jonction échangés) et sur (jaune, jonction, gris) dans 8 autres (jaune fixé, gris et jonction échangés) ; dans **48 carrés sur 64**, σ n'envoie aucune forme sur une des trois. σM = complément : 0 (impossible par la taille). Les 16 carrés qui ont une relation sont dans les fonds gris et bleu foncé (8 chacun) ; aucun dans les fonds ciel et nuit.

## Étape 5 — forme × mode
Aucune coïncidence exacte, aucune à 6 cases près, pour aucune des trois formes, aucun des 49 modes, aucun des deux aplats (forme ou complément). Distance minimale : jaune 16 et gris 16 (mode (4,4)), jonction 24 (mode (2,4)+). Aucune forme n'est entièrement incluse dans un aplat (hors mode constant (0,0)) : minimum 8 cases dehors. Table complète dans la sortie.

## Étape 6 — angles des cubes (sur les 512 triplets habillables, 4 familles, 8 192 habillages chacun, 8 sommets)
- T0, T1 (k = 1 et k = 6, les trois teintes) et T3 (k = 1 et k = 6, les trois teintes) : **vrais partout** (128/128 grilles par famille, tous habillages, tous sommets).
- T2 : vrai à k = 1, et à k = 6 pour la teinte fixe ; **faux partout (0)** à k = 6 pour les deux teintes mobiles. T1 et T2 ensemble impliquent teinte = π(teinte) : l'incompatibilité est démontrée, pas seulement observée.
- Contrôle : sur des habillages tirés au hasard (hors règle d'arête), T1 et T3 échouent pour les teintes mobiles dans environ 75 % des sommets : l'énoncé n'est pas vide.
- Pour les 16 carrés du corpus : aucun n'est habillable, donc pas de test des formes jaune/gris/jonction sur un cube.

## Verdicts
| Énoncé | Verdict |
|:---|:---|
| Les trois formes partitionnent chaque carré | vérifié pour les 64 |
| σM = complément(M) | réfuté (impossible : 48 ≠ 96) |
| σM = M | pour certains : jaune 8, gris 8, jonction 0 |
| σ échange deux des trois formes | pour certains : 16 carrés sur 64 |
| Les formes coïncident avec les aplats de signe d'un mode de plaque | réfuté (0 coïncidence exacte ou à 6 cases) |
| Autour d'un sommet, chaque forme est invariante par la rotation d'ordre 3 (T1) | vérifié pour tous (512 triplets, 4 familles) |
| La face suivante est le complément par la demi-période, par rotation (T2) | réfuté pour les teintes mobiles (k = 6) ; vrai à l'angle |
| Triskèle par les trois réflexions : chaque face est le complément de la voisine (T3) | vérifié pour tous (4 familles, k = 1 et k = 6) |
| Le jaune, le gris ou la jonction des 64 carrés sont sur un cube | non : 0 des 16 carrés du corpus est habillable |

## Images (`docs/triskele-cubes/`)
- `planche-masques.png` : 8 carrés ; de gauche à droite : le motif d'origine, jaune, gris, jonction, puis σ(jaune), σ(gris), σ(jonction).
- `planche-formes-et-demi-periode.png` : le motif d'origine, puis pour chaque forme la superposition avec son décalé (couleur de la forme : forme seule ; violet : σ seule ; vert : les deux).
- `planche-chladni-meilleures-coincidences.png` : pour chaque forme, le carré et le mode les plus proches (forme, puis aplat en gris).
