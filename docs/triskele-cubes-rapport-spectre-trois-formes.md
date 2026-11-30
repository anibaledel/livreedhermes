# Spectre des trois formes de 48 cases et de leurs accords (prompt 324)

Branche `claude/triskele-cubes` : rien sur `main`, rien de publié ni déposé. Remplace le prompt 323 (aucune règle de parité). Script : `tools/spectre_trois_formes.py` (`--verifie` recompare à `docs/triskele-cubes-spectre-sortie.txt`, 123 lignes, et au CSV `docs/triskele-cubes-spectre-accords.csv`, 1 228 lignes ; environ 90 s). Les étapes 2–4 et 6 du prompt 322 sont inchangées. Aucun sens n'est attribué aux motifs ; aucun fichier son n'est produit (à ta demande après lecture).

## Définitions retenues (note Chladni v2.16, dépôt 10.5281/zenodo.24631961)
- **Les trois formes** : jaune, gris (cases « vert »), jonction (bleu ∪ rouge), 48 cases chacune, 64 carrés ; champ d'une forme M = indicatrice 0/1 du 12×12, moyenne retirée (énergie totale 32 = 48 − 48²/144).
- **Spectre** : DCT-II orthonormée à base cosinus de Neumann aux centres des cases, 0 ≤ m, n < 12, α₀ = N^(−1/2), α_m = (2/N)^(1/2) (**§4.16**) ; poids W_K = Σ_{m²+n²=K}|D_mn|² / énergie totale (**§4.26**, et la section non numérotée « Pitch and timbre in an order-18 family of 256 », après §4.27) ; les indices sont ceux de la base (demi-longueurs d'onde sur le côté), K = m² + n² (convention de **§4.4**). Fréquences : f_K = 128√K Hz (**§4.17**, « A calibrated acoustic illustration », c/L = 256 Hz, ancrée à 256 Hz pour K = 4) et, en variante, f_K = 64K Hz (loi de plaque, **§4.26**).
- **Contrôle du pavage** (**§4.28**, « The spectrum of the tiling ») : DFT sur Z12², spectre à trois teintes P(k) = Σ_X |ĝ_X(k)|², k ≠ 0, pic dominant modulo signes et échange de k₁, k₂, toutes les fréquences à 1e-6 (relatif) du maximum comptées.
- **Accord d'une forme** : les K de plus grand poids (poids décroissant, K croissant à égalité) jusqu'à porter au moins **90 %** de l'énergie ; les K de poids égal à 1e-9 près au dernier retenu sont gardés. **Fondamentale** : la plus petite fréquence retenue de l'accord ; rapports f_K / fondamentale (avec 64K, le rapport est K / K_fondamentale). Choix de ma part, à corriger si « la fondamentale du carré » désignait autre chose (par exemple 256 Hz, K = 4).

## Résultats
**Étape 1.** Σ_K W_K = 1 (écart 2,2e-16). Chaque forme a de 2 à 13 K non nuls. Exemple : jaune du carré (0,0) : K = 32 et K = 128, poids 0,5 chacun (724,1 et 1 448,2 Hz ; 2 048 et 8 192 Hz en 64K). Les listes complètes (K, W_K, fréquences) des accords sont dans le CSV. Pic dominant de Fourier du pavage, sur les 64 carrés (trois teintes) : (0,1) 2 ; (0,3) 4 ; (0,5) 2 ; (2,2) 16 ; (2,2) avec (4,4) à égalité 16 ; (2,4) 8 ; (4,4) 16.

**Étape 2.** Taille de l'accord : jaune et gris {2 K : 8 carrés ; 4 : 1 ; 5 : 5 ; 6 : 19 ; 7 : 7 ; 8 : 12 ; 10 : 6 ; 11 : 6}, jonction {4 : 8 ; 5 : 24 ; 6 : 8 ; 7 : 24}. Fondamentale (K le plus bas) : jaune et gris K = 4 (24), 16 (20), 20 (7), 32 (13) ; jonction K = 4 (32), 20 (24), 32 (8).

**Étape 3.**
- (a) K communs aux trois formes d'un carré : 0 (8 carrés), 1 (6), 2 (34), 3 (16). K communs à exactement deux formes : de 2 à 9 par carré. K propres à une seule forme : aucun dans 20 carrés ; le détail (jaune, gris, jonction) est dans la sortie.
- (b) Identité de complément : D_J + D_G + D_B = 0 pour (m, n) ≠ (0, 0), écart maximal 1,6e-15 sur les 64 carrés (zéro machine). Pour les poids : W_Z(K) = W_X(K) + W_Y(K) + 2⟨D_X, D_Y⟩_K / E (vérifié à 8e-16), où ⟨⟩_K est le produit scalaire des coefficients de la coque K ; Σ_K ⟨D_X, D_Y⟩_K / E = −0,5 pour tous (supports disjoints, moyenne retirée). L'additivité coque par coque n'a lieu dans aucun des 192 cas (un terme croisé non nul existe toujours) ; l'inégalité √W_Z ≤ √W_X + √W_Y vaut dans les 192.
- (c) W_J + W_G + W_B par K, sur les K non nuls : minimum 0,0037, maximum 0,8591 ; la somme sur K vaut 3 ; elle n'est pas constante. Carrés dont les trois formes ont le même spectre complet : 0 ; deux formes sur trois : 16.
- (d) **σ(M) contre M** : spectre identique dans les 192 cas (même support K, mêmes poids, même accord, même énergie). Plus précisément |D_mn(σM)| = |D_mn(M)| pour tous (m, n), D_mn(σM) = (−1)^((m+n)/2) D_mn(M) pour m, n pairs, et D_mn = 0 si m + n est impair (192 sur 192). Donc ce qui ne change pas : tous les modules, les poids, les accords ; ce qui change : les signes des coefficients (les phases).

**Étape 4.** Ensembles de K dominants identiques pour les trois formes : 0 carré ; pour deux formes sur trois : 16 (8 avec jaune = jonction, 8 avec gris = jonction, aucun avec jaune = gris) ; trois ensembles distincts : 48. Spectres distincts (vecteur W_K complet) : jaune 26, gris 26, jonction 8. Les K dominants par forme et par fond (gris, ciel, nuit, bleu foncé) sont dans la sortie ; K = 32 et 128 sont dominants dans les 64 carrés pour la jonction (et dans 48 pour le jaune et le gris), K = 4 dans 24 (jaune, gris) et 32 (jonction) carrés. Lien avec la symétrie : les 16 (carré, forme) avec σM = M ont tous un accord de **2 K, fondamentale K = 32** (K = 32 et 128), et ce sont les seuls accords de 2 K du corpus ; quand σ échange deux formes d'un carré (16 cas), leurs spectres sont identiques (16 sur 16) ; quand σM n'est aucune des trois formes (144 cas), l'accord a de 4 à 11 K.

**Étape 5 (sans ambiguïté : j'ai pris π(t) comme complément d'une teinte, et la DCT 12×12 ou 6×6 du bloc).** Sur les 512 triplets habillables, deux habillages admissibles chacun, 8 sommets, 3 paires de faces, trois teintes :
- (S1) le spectre de la teinte t sur le quadrant 6×6 d'une face = celui de la même teinte sur le quadrant de la face voisine : 6 144 sur 6 144 par famille et par teinte ; (S2) celui du complément π(t) sur la face voisine : 6 144 sur 6 144 ; mêmes énoncés sur les faces entières ; (S4) t contre π(t) sur une même face : 6 144 sur 6 144.
- **Ces énoncés ne discriminent pas** : le contrôle (habillages tirés au hasard, hors règle d'arête) donne les mêmes comptes. Ils découlent de deux faits : W_K est invariant par D4 (les orientations de faces sont sans effet) et σ conserve les modules (étape 3 d). Le spectre ne voit donc pas le triskèle : la propriété vérifiée au prompt 322 (T3, réflexions) vit dans les phases et dans les positions, que les poids W_K ne portent pas.

## Verdicts
| Énoncé | Verdict |
|:---|:---|
| Σ_K W_K = 1 ; énergie 32 pour toute forme | vérifié pour tous |
| D_J + D_G + D_B = 0 (m, n) ≠ (0, 0) | vérifié pour tous (zéro machine) |
| W_Z = W_X + W_Y coque par coque | réfuté (0 sur 192) ; la relation exacte est celle du terme croisé, Σ = −0,5 |
| Les trois formes d'un carré ont le même spectre | réfuté (0 carré) ; deux sur trois : 16 carrés |
| Même ensemble de K dominants pour les trois formes | réfuté (0) ; deux sur trois : 16 ; aucun : 48 |
| σ(M) a le même spectre que M | vérifié pour tous (192/192), avec D(σM) = (−1)^((m+n)/2) D(M) |
| La symétrie σM = M se lit sur l'accord | vérifié pour les 16 cas : accord de 2 K {32, 128}, seul cas d'accord à 2 K |
| Quand σ échange deux formes, leurs spectres sont identiques | vérifié (16/16) |
| Le spectre de la teinte mobile sur une face est celui du complément (π) sur la face voisine | vérifié pour tous les 512 triplets, mais non discriminant (le contrôle au hasard donne les mêmes comptes) |

## Image
`docs/triskele-cubes/planche-spectre-trois-formes.png` : 8 carrés ; pour chacun, le motif d'origine, puis chaque forme avec son spectre en barres (K de 0 à 60, hauteur = W_K relatif ; barre colorée = K dans l'accord à 90 %, grise = hors accord).
