# Verification scripts for the ansate cross articles — version 1.0.0

Author: Anibal Edelberto Amiot (ORCID 0009-0002-6414-9448).
This record: https://doi.org/10.5281/zenodo.24706382. It supplements the paper "The Ansate Cross: Even-Order Realisation and Singly Even Colour Symmetry" (separate record, CC BY 4.0): https://doi.org/10.5281/zenodo.23269974. The paper text is not in this archive.

Licence: the scripts are under AGPL-3.0-only (see `LICENSE`, `NOTICE`, `LICENCES-ET-PROVENANCE.md`). Exception: `referent_256_v3.json` and `referent_360_v3.json` (data drawn from the book, five copies) are under CC BY-NC 4.0, not AGPL. So are `data/elements-052.json` and the files of `audit/output/` derived from them (`sources256.json`, `dictionary_tiles.json`, `dictionary_table.csv`, and the `atlas256-*.svg` written by `audit/run_all.py`). The code stays under AGPL-3.0-only.

## Contents

| Folder | What it holds |
|:---|:---|
| `audit/` | the independent audit (`python3 audit/run_all.py`; Python 3.9+ and NumPy; expected final line `AUDIT PASS`; logs in `audit/logs/`) |
| `verification/` | the verification files of the review folder of revision 223 (`audit_independent.py`, `make_figures.py`, reference data) |
| `verification-v3.5/` | the standalone check of the focused order-six manuscript v3.5 (`python3 verification-v3.5/verify_v35.py`; standard library only; expected final line `All targeted checks passed`) |
| `verification-historique-18-30/` | the four grids of orders 18 and 30 |
| `tools/` | verification programs of the code record v4.0.1 |
| `protocole-general/tools/` | the scripts of the paper record, version 223 (for example `verifie_temoins.py`, `construction.py`, `fibres.py`) |
| `preuves/` | programs and data of the proof folders 39–56 (no proof text) |
| `figures-v3.5/sources/` | the programs that draw the figures (no images) |
| `data/` | reference data read by the scripts |

The commands above are those documented in the code record v4.0.1; this archive was assembled from it without changing the scripts other than adding the SPDX header line. The scripts were not re-run when assembling this version.

`SHA256SUMS` lists the SHA-256 of every file except itself: `sha256sum -c SHA256SUMS`.
