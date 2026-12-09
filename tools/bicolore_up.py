#!/usr/bin/env python3
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
# AGPL v3 / licence commerciale sur demande : voir LICENSE
"""
bicolore_up.py — lecture bicolore d'un champ unifié (UP) tricolore : la case jaune est coupée en quatre triangles, chacun prenant la couleur de la première case non jaune rencontrée dans sa direction.

Auteur des travaux : Anibal Edelberto Amiot, 9 décembre 2026 (dossier bicolore-UP, livraison 397).

Règle : la teinte 0 (« jaune ») est celle que le demi-décalage (6,6) laisse en place ; les teintes 1 et 2 s'échangent.
Chaque case non jaune reste entière. Chaque case jaune est coupée en quatre triangles (N, E, S, O) ; un triangle prend la
couleur de la première case non jaune rencontrée dans sa direction (sur le tore 12 × 12). Résultat : un motif binaire dont
le décalage de (6,6) donne exactement le négatif, à 288 triangles de chaque couleur (72 cases de chaque couleur).

Format du motif bicolore : 576 caractères, une case après l'autre (ligne par ligne, 12 × 12), quatre triangles par case
dans l'ordre N, E, S, O ; « 1 » pour la teinte 1, « 2 » pour la teinte 2. Ce format à quatre triangles par case est celui de
la règle UP ; il n'est pas celui des huit secteurs de assets/bicolore-render.js.

Même règle, même résultat que bicolore_up.py du dossier 397 (le contrôle tools/check_bicolore_up.py rejoue son verifier.py).
Sans dépendance extérieure.
"""
DIRECTIONS = (("N", (-1, 0)), ("E", (0, 1)), ("S", (1, 0)), ("O", (0, -1)))
ORDRE = tuple(c for c, _ in DIRECTIONS)


def triangles(champ, n=12):
    """{(i, j, côté): teinte 1 ou 2} pour les n × n cases du champ (teintes 0, 1, 2 ; 0 = jaune)."""
    out = {}
    for i in range(n):
        for j in range(n):
            for cote, (di, dj) in DIRECTIONS:
                if champ[i][j] != 0:
                    out[(i, j, cote)] = int(champ[i][j])
                    continue
                a, b = i, j
                for _ in range(n):
                    a, b = (a + di) % n, (b + dj) % n
                    if champ[a][b] != 0:
                        break
                else:
                    raise ValueError("ligne ou colonne entièrement jaune : aucune case non jaune dans la direction " + cote)
                out[(i, j, cote)] = int(champ[a][b])
    return out


def verifier(champ, n=12):
    """(négatif exact par le décalage (n/2, n/2), triangles de teinte 1, triangles de teinte 2)."""
    t = triangles(champ, n)
    h = n // 2
    negatif = all(t[(i, j, c)] + t[((i + h) % n, (j + h) % n, c)] == 3 for (i, j, c) in t)
    clair = sum(1 for v in t.values() if v == 1)
    return negatif, clair, len(t) - clair


def motif(champ, n=12):
    """Le motif bicolore du champ : 576 caractères « 1 » / « 2 » (ordre : cases ligne par ligne, puis N, E, S, O)."""
    t = triangles(champ, n)
    return "".join(str(t[(i, j, c)]) for i in range(n) for j in range(n) for c in ORDRE)
