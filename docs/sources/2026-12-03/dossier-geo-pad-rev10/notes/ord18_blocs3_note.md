# Ordre 18 : famille en blocs 3×3

Principe : blocs de 3×3 monochromes, harmonisation par tiers, demi-décalage, inspirés de la page 34 du livre. Ce n'est pas l'assemblage à partir des carrés du corpus (page 34).

## Construction

- Tore 18×18 = tore 6×6 de blocs 3×3 monochromes.
- Classes : A = gris, B = jaune, C = rouge ∪ bleu.
- Tiers exact : 108/108/108 (12 blocs de chaque classe, 9 cases par bloc).
- Demi-décalage (9,9) en cases, soit (3,3) en blocs, avec échange π = (A B), C fixe.
- Domaine : 18 blocs de lignes 0 à 2, un représentant pour chacune des 18 paires {u, u+(3,3)}.
- Choix : 6 blocs du domaine en classe C (donc 12 blocs C au total), et une orientation A/B pour chacun des 12 autres (donc 12 blocs A et 12 blocs B).

## Comptes

- Grilles de la famille : C(18,6) × 2¹² = 18 564 × 4 096 = **76 038 144**.
- Classes sous π : **38 019 072** (π échange A et B, donc sans point fixe dès qu'un bloc A ou B est présent).

## Vérification

- Script `construction_order18_blocs3.py`, exécuté sur 1 000 graines avec `--verifie` : toutes les grilles passent (blocs monochromes, 108/108/108, relation de demi-décalage).
- Tirage aléatoire de 5 000 grilles : 5 000 / 5 000. Ce contrôle teste la même fonction de construction, donc il ne garantit rien au-delà du code.

## Limites

- La famille ne couvre pas toutes les grilles 18×18 qui satisfont le tiers et le demi-décalage : seulement celles qui ont la structure en blocs 3×3 imposée ici.
- L'assemblage de la méthode (page 34 : blocs de 6, règle de couleur par quadrant, demi-période pour une disposition en blocs de 6) n'est pas construit.
- Aucun motif unifié n'est extrait de corpus dans cette note.
