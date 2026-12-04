# Scripts and data — "From Ansate Crosses to Unified Patterns" (v0.16), Unified Patterns v2.19 and the verification extensions

Author: Anibal Edelberto Amiot — ORCID 0009-0002-6414-9448 — https://anibal-amiot.com/
Version 1.1 (4 December 2026). Version 1.0: DOI 10.5281/zenodo.24789029.

This package reproduces the counts quoted in the v0.16 article (Journal of Mathematics and the Arts), in Unified Patterns v2.19 and in the later verification of the unified field. Each count is tied to a script, or marked "author's count, not reproduced by a script of the repository at the date of deposit": see `LISEZMOI_statut.md` (table: count → script → command → expected output → status).

## Requirements

Python ≥ 3.10 and NumPy ≥ 2.0 (`requirements.txt`; tested with NumPy 2.3.5), Node.js ≥ 18 for `corpus_256.mjs`.
Four checks need the Chladni v2.16 data (DOI 10.5281/zenodo.24631961, 17 MB, not included): `classify_code.py`, `verify_checks.py`, `rebuild_four_axes.py` and the comparison of their outputs. Download that record and pass the folder as the argument.

## Run everything

```
bash run_all.sh                      # without the Chladni data: 24 checks run, 4 reported NON RELANCÉ
bash run_all.sh path/to/chladni216   # with them: 33 checks run, 1 reported NON RELANCÉ (PNG export, inkscape absent)
```

Each line prints OK, ÉCART (mismatch) or NON RELANCÉ (not run), with the reason. Last run: 33 OK, 0 mismatch (about 1 min 10 s on a session container).

## Scripts, commands and expected output

Commands are run from the folder given in the second column.

| Script | Folder | Command | Expected output (substring) | Duration |
|---|---|---|---|---|
| `verify_quotients.py` | `article-v0.16/scripts` | `python3 verify_quotients.py` | 512 grids; 256 classes under σ; 128 under renaming; 128 classes of 4 under Γ | seconds |
| `check_assembly.py` (was `audit_assemblage.py`) | `article-v0.16/scripts` | `python3 check_assembly.py` | 64 four-phase classes; 64 monochrome-cover sources; 16 selected classes | seconds |
| `correspondance16.py`, `contre_exemple.py` | `article-v0.16/scripts` | `python3 <script>` | `16 / 16`; `permutations compatibles (sur 6) : 0` | seconds |
| `check_six_levels.py`, `verifier_type_motifs.py`, `figures_v014.py` | `article-v0.16/dossier-v0.14` | `python3 <script>` | 8 pairs, 512 words, 48/48/48; N = 6…30 log (seed 20261203); figures 4 and 5 | seconds |
| `classify_code.py` | `article-v0.16/dossier-v0.14` | `python3 classify_code.py` (needs Chladni data in `upload/`) | `classification-code-historique.json`, byte for byte | seconds |
| `check_sources.py` (was `audit_independent.py`) | `article-v0.16/audit_independent` | `python3 check_sources.py` | `"exact_reference_match": 256` | seconds |
| `corpus_256.mjs` (+ `extract-hexagram-data.js`, `tirage-livree-hermes.html`) | `article-v0.16/corpus_256` | `node tools/corpus_256.mjs --verifie` | 256 grids, 128 pairs, 64 classes (keep `tools/` next to `data/`) | seconds |
| `verify_translations.py` | `checks/supplementary-data` | `python3 verify_translations.py` | 512 grids; 256 / 128 / 128 / 64 classes; trivial stabilizers | 1 s |
| `check_shifted_axes.py` | `checks` | `python3 check_shifted_axes.py` | 256 grids with four mirrors and a common centre | 1 s |
| `check_union.py` | `checks` | `python3 check_union.py` | between 288, centre 3 200, intersection 0, union 3 488 | 3 s |
| `enumerate_N6.py` | `checks` | `python3 enumerate_N6.py` | `grids_traversed: 76038144` = M(6) | 30 s |
| `verify_checks.py` | `checks` | `python3 verify_checks.py` (needs `four_axes_all.json`, `perfect_flags.json` in `checks/data/`) | 128 historical four-mirror grids; 7 104 / 69 888 candidates; 576 / 6 400 retained | 20 s |
| `general.py` | `extensions` | `python3 general.py` | Burnside N = 6: 2 112 528; N = 12: 15 540 275 806 806 461 722 528 378 006 720; 64 four-mirror fields, all in the historical code | < 1 s |
| `check_burnside_graph.py` | `extensions` | `python3 check_burnside_graph.py` | agrees with all 180 Burnside fixed-field counts | < 1 s |
| `distances.py` | `extensions` | `python3 distances.py` (seed 20261204) | histograms: fixed support 14–44, all supports 52–91 | 6 s |
| `corpus_256_reproducible.py` | `extensions` | `python3 corpus_256_reproducible.py` | 256 grids, 128 half-shift pairs, 64 full-translation classes | < 1 s |
| `rebuild_four_axes.py`, `four_axes_functions.py` | `extensions` | `python3 rebuild_four_axes.py` (needs the Chladni data in `extensions/data/`) | generated 7 104 / 69 888, retained 576 / 6 400, 0 flag mismatches | 5 s |

Durations depend on the machine. `four_axes_all.json` and `perfect_flags.json` come from the Chladni v2.16 record (`axes-chladni-v2.16/supplement-quatre-axes/verification/rb/`); `run_all.sh` copies them where the scripts read them.

## Contents

- `article-v0.16/` — `scripts/`, `dossier-v0.14/`, `audit_independent/`, `corpus_256/` (`assets/lecture-binaire.js`: the author's reading rule of 3 October 2026), `figures/`. Data sit next to the scripts that read them.
- `checks/` and `extensions/` — the verification of the unified field (translations, shifted axes, union, order-6 enumeration, Burnside counts, distances) with their data and result files.
- `unified-patterns-v2.19/` — no script: see its `LISEZMOI.md`.
- `LISEZMOI_statut.md`, `requirements.txt`, `LICENSE` (GNU AGPL-3.0, official text), `run_all.sh`, `SHA256SUMS.txt` (`sha256sum -c SHA256SUMS.txt`).

## Changes since version 1.0

Added: the `checks/` and `extensions/` scripts and data listed above. Renamed: `audit_independent.py` → `check_sources.py`, `audit_assemblage.py` → `check_assembly.py` (`run_all.sh` and the cross-references are updated). Removed: the e-mail address in the header of `lecture-binaire.js`. `LICENSE` is now the official AGPL-3.0 text. Every script carries `SPDX-License-Identifier: AGPL-3.0-only`, the copyright line and the date of its work. This README replaces the bilingual `LISEZMOI.md`.

## Licences

Code: AGPL-3.0-only. Data: CC BY-NC 4.0. Texts: CC BY 4.0. Terms (law of thirds, half-shift, sectoral thirds): https://anibal-amiot.com/lexique.html
