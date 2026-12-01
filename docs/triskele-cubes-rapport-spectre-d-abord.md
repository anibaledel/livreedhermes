# Partir des spectres : signatures des grilles unifiées, puis ce que le corpus contient (prompt 326)

Branche `claude/triskele-cubes` : rien sur `main`, rien de publié ni déposé. Remplace le prompt 325. Script : `tools/spectre_d_abord.py` (`--verifie` recompare à `docs/triskele-cubes-spectre-d-abord-sortie.txt`, 80 lignes, environ 70 s). Méthode du spectre de la note Chladni v2.16 (§4.16, §4.26, §4.17), identique au prompt 324 : DCT-II orthonormée de l'indicatrice moyenne retirée, W_K par couche m² + n² = K, f_K = 128√K Hz, accord à 90 %. Aucun sens n'est attribué aux motifs.

## Le critère « unified » : énoncé et preuve courte
**Énoncé.** Sur Z12², σ = (6, 6) multiplie le coefficient ĥ(k₁, k₂) par (−1)^(k₁+k₂). Pour une grille g à trois teintes, g∘σ = π∘g (π fixe f, échange a et b) ⇔ ĝ_f n'a de coefficients non nuls qu'aux k₁ + k₂ pairs **et** (1_a − 1_b)^ n'en a qu'aux k₁ + k₂ impairs.
**Preuve.** (⇒) ĥ_f(−1)^k = ĥ_f donne ĥ_f = 0 aux k impairs ; ĥ_b = (−1)^k ĥ_a donne ĥ_a − ĥ_b = ĥ_a(1 − (−1)^k) = 0 aux k pairs. (⇐) 1_a + 1_b = 1 − 1_f a pour transformée −ĥ_f (k ≠ 0), nulle aux k impairs ; avec le contraste nul aux k pairs, ĥ_a = (somme + contraste)/2 et ĥ_b = (somme − contraste)/2 vérifient ĥ_b = (−1)^k ĥ_a, c'est-à-dire 1_a∘σ = 1_b.
**Vérification exacte (au zéro machine, tolérance 1e-8)** : le test direct g∘σ = π∘g et le test de Fourier donnent la même liste de teintes fixes sur 2 464 grilles : 400 grilles unifiées tirées au hasard (400 unifiées), les mêmes perturbées d'une case (0 unifiée), 400 grilles aléatoires (0), le corpus (512 unifiées), 288 formes entre les cases (288), 400 des 3 200 par les centres (400), et les 64 carrés (16 unifiées). Aucun désaccord.

**Forme sur les poids de la DCT** (observée sur toutes les grilles à symétrie centrale, démontrable par le même calcul) : D_mn(σM) = ε D_mn(M), avec ε = +1 si m, n pairs et m + n ≡ 0 (mod 4), ε = −1 si m, n pairs et m + n ≡ 2 (mod 4) et si m, n impairs, et D_mn = 0 si m + n impair. Pour une grille unifiée, le champ de la teinte fixe n'a donc de poids que sur **K ≡ 0 (mod 8)** et le contraste que sur **K ≡ 2 ou 4 (mod 8)** : aucune coque commune. Vérifié : corpus 512/512, 128 motifs 128/128, habillables 256/256, 288 formes 288/288. Non applicable aux 3 200 formes par les centres (0/3 200) : elles ne sont pas symétriques par rapport au centre de la plaque, la DCT-II garde des coefficients de parité mixte et les deux teintes mobiles n'ont plus le même spectre (3 200 sur 3 200).

## Étape 1 — spectres des jeux (une signature = spectres de la teinte fixe, d'une teinte mobile, du contraste)
| Jeu | grilles | teinte fixe | spectres distincts : fixe / mobile / contraste / triplet | K dominants distincts (90 %) : fixe / mobile / contraste |
|:---|---:|:---|:---|:---|
| corpus | 512 | M 256, O 256 | 1 / 96 / 96 / 96 | 1 / 93 / 90 |
| 128 motifs (corpus modulo σ et teintes) | 128 | O 128 | 1 / 96 / 96 / 96 | 1 / 93 / 90 |
| habillables sur un cube | 256 | M 128, O 128 | 1 / 64 / 64 / 64 | 1 / 61 / 58 |
| 288 entre les cases | 288 | O | 5 / 285 / 285 / 285 | 5 / 237 / 133 |
| 3 200 par les centres | 3 200 | O | 15 / 3 200 / 3 200 / 3 200 | 15 / 3 200 / 3 200 |
Les **128 motifs ont 96 spectres pondérés distincts** : c'est le nombre de la note, retrouvé par un autre chemin. La teinte fixe a **un seul spectre dans tout le corpus** (K = 32 et K = 128, poids 0,5 chacun : le socle est le même partout), 5 chez les 288 et 15 chez les 3 200.

## Étape 2 — signatures réalisées
| Signature | corpus | habillables | quatre miroirs (288 + 3 200) | union | corpus ∩ quatre miroirs | corpus seul | quatre miroirs seul | habillables hors corpus |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| spectre de la teinte fixe | 1 | 1 | 20 | 20 | 1 | 0 | 19 | 0 |
| spectre d'une teinte mobile | 96 | 64 | 3 485 | 3 549 | 32 | 64 | 3 453 | 0 |
| spectre du contraste | 96 | 64 | 3 485 | 3 549 | 32 | 64 | 3 453 | 0 |
| triplet | 96 | 64 | 3 485 | 3 549 | 32 | 64 | 3 453 | 0 |
| K dominants de la teinte fixe | 1 | 1 | 20 | 20 | 1 | 0 | 19 | 0 |
| K dominants du contraste | 90 | 58 | 3 333 | 3 397 | 26 | 64 | 3 307 | 0 |
Les 64 spectres habillables sont tous dans le corpus (les habillables en sont un sous-ensemble) ; sur les 96 spectres du corpus, 32 ne sont portés que par des grilles habillables, 32 que par des grilles non habillables, 32 par les deux ; 32 signatures du corpus sont aussi réalisées par des formes à quatre miroirs ; les 64 autres du corpus ne le sont pas.

## Étape 3 — retour aux 64 carrés
- **Carrés unifiés (critère exact)** : 16 sur 64 ; teinte fixe : jaune dans 8, gris dans 8, jamais la jonction.
- **(a) Un spectre de forme est-il une signature réalisée ?** (vecteur de poids identique) : jaune 16 sur 64 (8 comme teinte fixe, 8 comme teinte mobile) ; gris 16 (8 + 8) ; **jonction 64 sur 64 (toujours comme teinte mobile)**. Lecture par les K dominants (90 %) : mêmes nombres (16, 16, 64). Lecture par support compatible K ≡ 0 (mod 8) (compatible avec une teinte fixe) : jaune 8, gris 8, jonction 0.
- **(b) Quelle teinte fixe ?** Les jaune et gris concernés sont la teinte fixe du corpus dans les 8 carrés unifiés où ils sont fixes (spectre K = 32, 128), et une teinte mobile du corpus dans les 8 autres ; les jonctions sont toujours des teintes mobiles (les 8 spectres distincts des jonctions sont des spectres de teintes mobiles du corpus).
- **(c) Les 16 formes à accord {K = 32, K = 128}** : vecteur de poids identique à celui de la teinte fixe du corpus 16/16, des habillables 16/16, des 288 entre les cases 16/16 ; **0/16 pour les 3 200 par les centres**, dont la plus proche est à la distance L2 0,6915 (sur le vecteur W_K, teinte fixe). Lecture alternative (champ mobile plutôt que fixe) : 0/16 dans tous les jeux.
- **Les 48 carrés non unifiés** : seule la jonction a une signature réalisée ; pour le jaune et le gris, la distance L2 à la teinte fixe ou mobile la plus proche (tous jeux) a pour médiane 0,32 (fixe ou mobile) et pour maximum 0,55.
- **Liste** des carrés dont une forme a une signature d'unifiée : les 64 (par la jonction) ; les 16 carrés unifiés ont leurs trois formes concernées : (0,0), (0,7), (1,0), (1,7), (2,0), (2,7), (3,0), (3,7), (4,0), (4,7), (5,0), (5,7), (6,0), (6,7), (7,0), (7,7).

## Étape 4 — collisions
Population de grilles non unifiées : 4 176 grilles Φ(n, A, B) (tous les couples ordonnés des familles du référent 360, sur 4 688 grilles distinctes) qui ne sont unifiées pour aucune teinte fixe, plus les 48 carrés non unifiés (4 224 au total).
- **Lecture A** (mêmes spectres pondérés des trois teintes) : **0 grille du corpus sur 512** partage son triplet avec une grille non unifiée. **Lecture B** (même spectre du champ de contraste, la teinte nulle étant la fixe pour le corpus, l'une des trois pour l'autre grille) : **0 sur 512**. Aucun exemple à dessiner dans cette population.
- Collisions **à l'intérieur du corpus**, entre grilles toutes deux unifiées : 512 grilles, 96 spectres (4 ou 8 grilles par spectre) ; 128 motifs, 96 spectres : 64 spectres à un motif, 32 spectres partagés par deux motifs. Ces 32 paires (dessinées dans `planche-memes-spectres-corpus.png`, motif d'origine à côté) sont les collisions « mêmes fréquences, mêmes poids, axes différents » de la note dans cette population.

## Verdicts
| Énoncé | Verdict |
|:---|:---|
| g∘σ = π∘g ⇔ teinte fixe à k₁+k₂ pair et contraste à k₁+k₂ impair | vérifié pour tous (2 464 grilles, 0 désaccord) |
| Teinte fixe sur K ≡ 0 (mod 8), contraste sur K ≡ 2, 4 (mod 8), supports disjoints | vérifié pour tous les jeux symétriques par rapport au centre (corpus, motifs, habillables, 288) ; non applicable aux 3 200 |
| Le corpus a un seul spectre de teinte fixe | vérifié (1 sur 512) ; 5 chez les 288, 15 chez les 3 200 |
| 128 motifs → 96 spectres pondérés distincts | vérifié |
| Les spectres habillables sont des spectres du corpus | vérifié pour tous (64 sur 64) |
| Une forme des 64 carrés a un spectre de grille unifiée | jonction : pour les 64 ; jaune et gris : pour 16 chacun (les carrés unifiés) ; réfuté pour les 48 carrés non unifiés (jaune, gris) |
| Les 16 formes à {32, 128} ont une signature réalisée par le corpus / les habillables / les 288 | vérifié 16/16 ; par les 3 200 : réfuté (0/16, distance 0,69) |
| Une grille du corpus partage son spectre avec une grille non unifiée | réfuté dans la population testée (0 sur 512, lectures A et B) |
| Le spectre en modules distingue les grilles habillables des non habillables du corpus | pour certains : sur 96 spectres, 32 ne sont portés que par des grilles habillables, 32 que par des non habillables, 32 par les deux (donc 64 spectres sur 96 déterminent la classe, 32 non) |

## Images
`docs/triskele-cubes/planche-memes-spectres-corpus.png` : deux motifs du corpus de même spectre, côte à côte. `docs/triskele-cubes/planche-carres-et-spectre-corpus.png` : pour 8 carrés, le motif d'origine, les trois formes, puis une grille du corpus dont une teinte mobile a le spectre de la jonction.
