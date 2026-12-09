# Strict log-concavity across all scales for exact-height plane binary trees

Anibal Edelberto Amiot — ORCID 0009-0002-6414-9448 — working preprint, version 1, October 2026

Let B₀(x) = x, B_{h+1}(x) = x(1 + B_h(x))², and N_h = B_h − B_{h−1}: N_{k,h} counts the
rooted plane binary trees with k vertices and exact height h. For h = 2 the column is
4, 6, 6, 4, 1. The paper proves that, for every h large enough, the column is strictly
log-concave on its whole interior:

    N_{k,h}² > N_{k−1,h} N_{k+1,h}    (h + 2 ≤ k ≤ 2^{h+1} − 2).

The proof is multiscale: eight asymptotic regimes (left edge, subcritical, h², quasi-pole,
h³, supercritical, bulk, right edge), sewn together on explicit windows.

## Status

- **Working preprint.** The proof was developed with substantial assistance from AI
  systems. It has been checked internally (exact computation, symbolic verification of
  the fragile identities) but has **not yet been read by a specialist** in analytic
  combinatorics.
- **Eventual theorem.** No explicit h₀ is given, and the statement for all heights is not
  claimed. `notes/EFFECTIVE_H0_LEDGER.md` lists the constants still to be extracted.
- **Exact computation**: the inequality holds for every h ≤ 16.

## Origin

The polynomials B_h are the generating functions of the subsets closed under doubling of
the complete binary trees that appear in the 2-adic lifting of doubling modulo n (papers
III and IV of doi:10.5281/zenodo.23088601). This paper studies the coefficients of their
exact-height differences.

## Contents

| file | content |
|---|---|
| `paper/exact_height_logconcavity.tex`, `.pdf` | the manuscript (31 pages) |
| `code/verify_exact_height.py` | exact recurrence, support, strict interior LC for h ≤ 12, adjacent-column 2×2 minors for h ≤ 11, the TN₄ counterexample (Python standard library) → `verify_exact_height.log`, `data/exact_height_small_h_audit.csv` |
| `code/verify_h13_16_flint.py` | independent implementation, exact arithmetic with FLINT (`pip install python-flint`): strict interior LC for every h ≤ 16 → `verify_h13_16_flint.log` |
| `code/symbolic_audit.py` | symbolic checks of the fragile identities (SymPy) → `symbolic_audit.log` |
| `notes/LITERATURE_POSITIONING.md` | closest literature (Flajolet–Odlyzko 1984 and others) |
| `notes/EFFECTIVE_H0_LEDGER.md` | the constants to extract for an explicit h₀ |

The computations are controls, not substitutes for the proof.

## Résumé en français

N_{k,h} compte les arbres binaires plans de hauteur exactement h à k sommets. Le papier
démontre que chaque colonne est strictement log-concave (« bombée sans creux ») sur tout
son intérieur, pour h assez grand. Preprint de travail : preuve développée avec l'aide
d'une IA, non encore relue par un spécialiste ; seuil h₀ non calculé ; vérifié exactement
pour tout h ≤ 16.

## Licences

Text: CC BY 4.0. Code: AGPL v3; commercial licence on request.
