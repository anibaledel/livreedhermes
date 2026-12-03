# Familles de tricolorations en blocs sur le tore 18×18 et une règle candidate pour les multiples de 6

Brouillon, non publié. Familles en blocs monochromes inspirées de la page 34 du livre (blocs monochromes, harmonisation par tiers, demi-décalage). Ce texte ne présente pas la méthode de l'auteur comme résultat.

## 1. Cadre

On considère un tore n×n, n multiple de 6, colorié en trois classes A, B, C, avec un tiers exact : chaque classe couvre n²/3 cases. Le demi-décalage (n/2, n/2) échange A et B et laisse C fixe : T(x + (n/2, n/2)) = π(T(x)), avec π = (A B).

Pour n = 18, le tiers vaut 108 cases par classe.

## 2. Famille en blocs 3×3 (ordre 18)

Le tore 18×18 est vu comme un tore 6×6 de blocs 3×3 monochromes. Le demi-décalage (9,9) en cases vaut (3,3) en blocs.

Le domaine est constitué des 18 blocs des bandes de lignes u = 0, 1, 2. Chaque paire {u, u+(3,3)} a un représentant dans ce domaine. On choisit 6 de ces blocs en classe C, et une orientation A/B pour les 12 autres. Chaque choix donne 12 blocs C au total, 12 blocs A et 12 blocs B, soit 108 cases par classe.

Le nombre de grilles de cette famille est C(18,6) · 2¹² = 76 038 144. Comme π n'a pas de point fixe dès qu'un bloc A ou B est présent, les classes sous π sont au nombre de 38 019 072.

## 3. Sous-familles par répartition

On classe les grilles par le triplet (c₀, c₁, c₂) des nombres de blocs C dans les trois bandes u = 0, 1, 2. Ces triplets vérifient c₀ + c₁ + c₂ = 6 et 0 ≤ cᵢ ≤ 6. Il y a 28 triplets possibles, et le nombre de grilles associé à un triplet est C(6,c₀)·C(6,c₁)·C(6,c₂)·2¹². La somme sur les 28 triplets redonne 76 038 144.

Les triplets les plus fréquents sont (2,2,2), avec 13 824 000 grilles, et les six permutations de (1,2,3), chacune avec 7 372 800 grilles. Les triplets extrêmes comme (0,0,6) ou (6,0,0) ne comptent que 4 096 grilles chacun.

Ce classement n'est pas le même que celui par bandes de colonnes. Par symétrie, les deux donnent les mêmes totaux, mais pas les mêmes sous-familles.

## 4. Règle candidate pour les multiples de 6

La règle candidate est la suivante : le tore n×n est vu comme un tore 6×6 de blocs de taille b = n/6, avec 12 blocs par classe et un demi-décalage (3,3) en blocs.

Un calcul arithmétique montre que, pour chaque multiple de 6 testé, cette taille de bloc est la seule qui donne 12 blocs par classe et un demi-décalage multiple de b :

| ordre n | taille de bloc b | blocs par classe |
|---|---|---|
| 6 | 1 | 12 |
| 12 | 2 | 12 |
| 18 | 3 | 12 |
| 30 | 5 | 12 |
| 42 | 7 | 12 |

Pour n = 6, les blocs sont réduits à des cases. La règle n'impose alors que le tiers et le demi-décalage.

## 5. Vérification

Pour chaque ordre n ∈ {6, 12, 18, 30}, on construit 2 000 grilles selon la règle, par tirage aléatoire du choix des blocs C et des orientations A/B. Chaque grille est contrôlée sur trois points : le tiers exact, le demi-décalage π, et la monochromie des blocs. Toutes les grilles passent les trois contrôles (2 000 / 2 000 pour chaque ordre).

Ce contrôle est par échantillon. Il ne prouve pas que la règle donne toutes les grilles de l'ordre n, ni qu'elle est équivalente à une autre règle.

## 6. Limites

- Les comptes de la section 2 et de la section 3 portent sur la famille construite ici, pas sur l'ensemble des grilles qui satisfont le tiers et le demi-décalage.
- La règle candidate de la section 4 n'est pas démontrée pour tous les ordres. Elle est vérifiée sur quatre ordres seulement, et par échantillon.
- Le lien avec la méthode de l'auteur (assemblage à partir des carrés du corpus, règle de couleur par quadrant, demi-période pour une disposition en blocs de 6) n'est pas établi dans ce texte.
- L'ordre 6 n'a pas de structure en blocs à proprement parler : la contrainte se réduit au tiers et au demi-décalage.

## 7. Suite possible

Comparer les sous-familles avec la règle candidate du point de vue du nombre de blocs C par bande, puis démontrer l'énumération complète pour l'ordre 6 (où le calcul est exhaustif et petit).
