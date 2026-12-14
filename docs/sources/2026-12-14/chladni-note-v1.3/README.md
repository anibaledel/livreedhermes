# Submission note, version 1.3

**Complete-line sign patterns in square Laplace eigenspaces: a periodic Jacquard grammar**  
Anibal Edelberto Amiot, 14 December 2026.

This package is prepared for a first public deposit. No version of this submission note is represented as already deposited, accepted or submitted to a journal. Version 1.3 supersedes the prepared version 1.2 and includes the square-only extension and the 38 boundary classifications.

## Main changes

- Separate square-only and periodic sign agreement, and prove equivalence of existence for the complete-level grammar (Theorem 9).
- Prove uniqueness of K for a fixed boundary condition and exclude coexistence using nodal cells (Proposition 10).
- Classify the 38 period-12 chords: 18 Dirichlet-only, 17 Neumann-only, 3 in both conditions (Theorem 11).
- Give analytic cell witnesses and the full 38-row eigenvalue table in Supplement S8. C and AC have lower square-only minima than the supplied periodic representatives.
- Add exact rational polygon, crossing-transport and witness checks. These calculations are not advertised as a brute-force classification of all eigenfunctions.

## Files

- `manuscript-en.pdf`, `.docx`, `.md`, `.tex`: main manuscript and editable sources.
- `supplement-en.pdf`, `.docx`, `.md`: doubling cycles, verification details, physical context and full boundary table.
- `revision-fr.md`: changes and deposit status in French.
- `figures/`: mathematical illustrations and their PDF exports.
- `checks/verify.py`: exact identities, lattice masks and crossing closures through period 30.
- `checks/check_square.py`: interior-position and crossing-transport checks.
- `checks/check_cells.py`: rational polygon partitions for all 38 period-12 chords.
- `checks/compute_minima.py`: witness identities, boundary table and supplementary exact restriction matrices.
- `checks/results.json`, `square-results.json`, `cells-period12.json`, `minima12.json`, `minima12.csv`, `certificates-period12.json`: actual output.
- `checks/reference/`: preserved v1.2 verification inputs.
- `checks/make_figure.py`, `make_period12_figure.py`: figure builders (NumPy and Matplotlib).
- `hal-metadata.json`: proposed metadata only; no HAL deposit.
- `SHA256SUMS.txt`: checksums of all other package files.

## Reproduction

From this directory, with Python 3.10+ and the standard library:

```
python checks/verify.py --max-period 30 --output checks/results.json --certificates-output checks/certificates-period12.json
python checks/check_square.py
python checks/check_cells.py
python checks/compute_minima.py
```

The analytic rigidity lemma and the Green-identity arguments remain mathematical proofs in the text; the scripts verify their stated finite geometric reductions and exact identities. The polynomial and polygon calculations use rational arithmetic. No sampled image establishes a theorem.

The PDFs are exported locally from the Word documents. The generated LaTeX source is supplied as an editable alternative; it has not been compiled here. Historical working note 2.17 and corpus DCT/DFT studies remain distinct from this submission.

Text and new figures: CC BY-NC 4.0. Code: AGPL-3.0-only. The source vocabulary is documented at https://doi.org/10.5281/zenodo.22965031 and https://anibal-amiot.com/lexique.html. Neither link is asserted to contain this new version.
