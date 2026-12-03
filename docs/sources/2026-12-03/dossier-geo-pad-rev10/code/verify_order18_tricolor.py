# SPDX-License-Identifier: AGPL-3.0-only
"""Ordre 18 : réduction tricolore (gris | jaune | rouge+bleu) et contrôles.

Lecture seule. Entrée : data/grilles_18_30.json (archive v4.0.1 de la
vérification historique). Ce script ne définit pas de demi-décalage pour
l'ordre 18 : il mesure les translations qui laissent le motif invariant.
"""
import json
import sys
from collections import Counter

from results import finish

CLASS = {"gris": 0, "jaune": 1, "rouge": 2, "bleu": 2}  # 108 + 108 + (54 + 54)


def load(path, key):
    entry = json.load(open(path, encoding="utf-8"))[key]
    n = entry["ordre"]
    grid = [[CLASS[c] for c in row] for row in entry["couleurs"]]
    return n, grid


def check(key, n, grid):
    report = {"entree": key, "ordre": n}
    flat = Counter(x for row in grid for x in row)
    report["effectifs"] = dict(sorted(flat.items()))
    report["aires_egales_108"] = all(flat[c] == n * n // 3 for c in (0, 1, 2))
    row_counts = {tuple(sorted(Counter(r).items())) for r in grid}
    col_counts = {tuple(sorted(Counter(grid[i][j] for i in range(n)).items())) for j in range(n)}
    report["profils_lignes"] = len(row_counts)
    report["profils_colonnes"] = len(col_counts)
    inv = []
    for dr in range(n):
        for dc in range(n):
            if (dr, dc) == (0, 0):
                continue
            if all(grid[(i + dr) % n][(j + dc) % n] == grid[i][j] for i in range(n) for j in range(n)):
                inv.append((dr, dc))
    report["translations_invariantes"] = inv
    # formes distinctes sous translation : nombre de translatés distincts
    translates = set()
    for dr in range(n):
        for dc in range(n):
            t = tuple(tuple(grid[(i + dr) % n][(j + dc) % n] for j in range(n)) for i in range(n))
            translates.add(t)
    report["translates_distincts"] = len(translates)
    return report


if __name__ == "__main__":
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "data", "grilles_18_30.json")
    recorded = {}
    for key in ("18a", "18b"):
        n, grid = load(path, key)
        report = check(key, n, grid)
        print(json.dumps(report, ensure_ascii=False))
        # contrôles attendus (--verifie) : effectifs égaux, aucune translation
        # invariante, 324 translatés distincts (pas de quotient par translation)
        assert report["aires_egales_108"], key
        assert report["translations_invariantes"] == [], key
        assert report["translates_distincts"] == n * n, key
        recorded[key] = report
    finish("verify_order18_tricolor", recorded, sys.argv)
