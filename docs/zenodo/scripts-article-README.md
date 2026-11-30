# Scripts for the article on four-mirror unified grids on a 12×12 torus — version 1.3 of the 288-form dataset

Scripts and data for the article on four-mirror unified grids on a 12×12 torus (affine cubes, binary reading, six-trait code, six-level grammar).
Author: Anibal Edelberto Amiot (ORCID 0009-0002-6414-9448). All versions of this dataset: https://doi.org/10.5281/zenodo.24594284.
Licence: scripts AGPL v3; data and images CC BY-NC 4.0 (see the dataset description). No meaning is attributed to the patterns.

This README belongs to version 1.3. It adds two folders to version 1.2 (nothing else changes except `LISEZMOI.md` and `SHA256SUMS.txt`):

- `scripts-article/` — the five scripts of the code repository (https://github.com/anibaledel/livreedhermes) that the article cites in its Section 8, with the files they read, laid out as in the repository so that they run as they are;
- `verif_article/` — the independent verification scripts (standard library only) and their outputs.

Section numbers below are those of draft 10 of the article; check them against the final text.

## Requirements

Python 3 with `numpy` (two of the five scripts use it), Node.js 18 or later (the binary reading is `assets/lecture-binaire.js`, called through `tools/formes_quatre_axes_milieu_lecture.mjs`). No network access. The `verif_article/` scripts need only Python 3. They write small `.pkl` files in the folder where they run.

Differences from the repository copies. `scripts-article/data/resultats-etablis.json` and `scripts-article/tirage-livree-hermes.html` are copies of the repository files from which the mentions of a programming assistant were removed (descriptions of the machine that timed some logs, one history note, a credit line and a code comment). No value, result or table is changed: the scripts give the same output on the copies.

## `scripts-article/` — run from that folder

```
cd scripts-article
python3 tools/couverture_quatre_axes.py --verifie
python3 tools/fermeture_quatre_axes_cube.py --verifie
python3 tools/orbites_produits_quatre_axes.py --verifie
python3 tools/codage_six_traits_quatre_axes.py --verifie
python3 tools/grammaire_six_niveaux_quatre_axes.py --verifie
```

Each script computes its numbers from the grids (enumeration of all grids with four mirror axes, one motif and 48/48/48 cells; binary reading of every grid), reads the expected numbers from `data/resultats-etablis.json` (result ids listed below), prints one `OK` line per check and exits with code 0; any difference exits with code 1 and prints `ÉCART` lines (the messages are in French). `--essai` runs the same script on falsified data and must refuse them. Durations are of the order of a minute each on an ordinary machine (the longest, `orbites_produits_quatre_axes.py` and `grammaire_six_niveaux_quatre_axes.py`, a few minutes on a slow one).

| Script | What it establishes (expected output) | Result ids in `data/resultats-etablis.json` | Article |
|:---|:---|:---|:---|
| `couverture_quatre_axes.py` | 288 forms between cells, 3,200 through cell centres, 3,488 together; the 288 forms of `data/formes-quatre-axes-288.json` are the ones the binary reading gives; spectral coverage (positions of the dominant Fourier peak: 12, 16, 17 of 27) | `formes-quatre-axes-milieu` | Section 3, Table 1 |
| `fermeture_quatre_axes_cube.py` | 576 and 6,400 perfect grids; 20 cubes (5 + 15), each closed under every flip of its units; 720 and 50,400 six-level partitions; the partition of the historical referent is one of the 720 | `formes-quatre-axes-fermeture-cube` | Section 4 (cubes), Section 7 |
| `orbites_produits_quatre_axes.py` | the binary reading is affine on each cube; orbits of level flips; no pair of readings has its sum or complemented sum among the readings (133,386 and 16,259,253 pairs); three-cube sums | `formes-quatre-axes-orbites-produits` | Section 5, Appendix B |
| `codage_six_traits_quatre_axes.py` | 109 families of 64 grids, that is 109 families of 32 forms (9 + 100); complementing the six traits is the half-shift; two words differing in d traits give grids 16 d cells apart (219,744 pairs of words); independent of the pairing of the 8-cell units | `formes-quatre-axes-codage-six-traits` | Section 6, Table 1 (last row) |
| `grammaire_six_niveaux_quatre_axes.py` | which cubes carry the six-level grammar: 1 between cells (720 of 720 partitions), 5 through centres (2,160 of 50,400 each); 672 forms (32 + 640) with no overlap with the 288; shared partitions 5,592 / 2,136 / 312 / 42,360 | `formes-quatre-axes-grammaire-six-niveaux` | Section 7, Appendix B |

Note. The figures "admissible supports 19 and 63", "admissible grids with O fixed 2,368 and 23,296" and "distinct readings 516 and 5,702" of Table 1 are not printed by these five scripts; `verif_article/audit297.py` prints all three (below).

## `verif_article/` — independent checks, run from that folder

```
cd verif_article
python3 audit297.py            # whole audit
python3 common.py 11           # readings common to all cubes, axes between cells (a = 11)
python3 common.py 0            # same, axes through cell centres (a = 0)
python3 diam.py 11             # cells that are V in one cube and M in another, for each common reading
python3 diam.py 0
python3 conn.py 11             # pairs of cubes whose units are joined by the triangles of the readings
python3 conn.py 0
python3 cert.py                # Appendix A certificate: the 13 and 15 witness triangles
python3 ex3.py                 # example of an odd sum of readings that is not a reading
python3 hist.py                # the cubes and the historical support
```

They use no file of the repository and no network. The outputs recorded with the scripts are the expected outputs: `common0.txt`, `common11.txt`, `diam0.txt`, `diam11.txt`, `conn0.txt`, `conn11.txt` (supplied with the scripts), and `audit297.txt`, `cert.txt`, `ex3.txt`, `hist.txt` (recorded when version 1.3 was prepared, 30 November 2026). Re-running a script must give the same text.

| Script | What it checks (expected output) | Article |
|:---|:---|:---|
| `audit297.py` | independent enumeration: 19 and 63 admissible supports, 2,368 and 23,296 admissible grids (O fixed), 576 and 6,400 perfect grids, 5 and 15 cubes, 516 and 5,702 distinct readings, multiplicities of the readings, 720 partitions between cells and the partitions balanced by each support through centres (42,360 / 5,592 / 2,136 / 312), sums of two and three readings, no reading common to the two placements, 6,976 grids and 3,488 forms, and 81 equivariant product tables of which four keep perfection | Section 3 (Table 1), Section 5, Section 7, Appendix B |
| `common.py` | the readings common to all cubes of a placement: exactly two, δ and its complement; δ drawn on 12 × 12 cells of 4 bits | Proposition 6 (c), (d) |
| `diam.py` | no cell is V in one cube and M in another for a common reading; the diamond region | Proposition 6 (c) |
| `conn.py` | the graph joining the units of two cubes by the triangles of the readings is connected for exactly 2 pairs of cubes between cells (among them the pair B1/B5) and 23 through centres (among them C1/C6) | proof of Proposition 6 (d) |
| `cert.py` | the 13 triangles (B1/B5) and 15 triangles (C1/C6) of Appendix A, each checked by the local reading rule on the two supports; the graph they form has one component | Appendix A |
| `ex3.py` | an odd sum of readings of two cubes that is not a reading | Section 5, Appendix B |
| `hist.py` | the five cubes between cells with their number of units, and the historical support B2 | Section 7 (Application) |

## Checksums

`SHA256SUMS.txt` (at the root of the archive) lists the SHA-256 of every file except itself: `sha256sum -c SHA256SUMS.txt`.
