#!/usr/bin/env python3
# Copie publique du site. Fichier d'origine : docs/sources/2026-12-09/log-concavite-zenodo-23102265/verify_h13_16_flint.py (dépôt Zenodo 23102265, version 1.0.0), 1300 octets, sha256 acac49d8e7e6ed993e52725a4d63ffbdd82baa6cb848a8175082ffb6982b9713.
# Hors ces deux lignes de provenance, ce fichier est identique à l'original.
"""Independent exact check of strict interior log-concavity of N_h = B_h - B_{h-1}.

B_0 = x, B_{h+1} = x (1 + B_h)^2.  For each h in [H_MIN, H_MAX], checks
N_{k,h}^2 > N_{k-1,h} N_{k+1,h} for every h+2 <= k <= 2^(h+1)-2, in exact integer
arithmetic (FLINT, via python-flint: pip install python-flint).
Default range 1..16 (h = 16 takes about 20 s; h = 17 did not fit in 8 GB of memory).
Usage: python3 verify_h13_16_flint.py [H_MAX] [H_MIN]
"""
import sys, time
from flint import fmpz_poly
H_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 16
H_MIN = int(sys.argv[2]) if len(sys.argv) > 2 else 1
x = fmpz_poly([0, 1]); prev, cur = None, x
ok = True
for h in range(1, H_MAX + 1):
    prev, cur = cur, x * (1 + cur) ** 2          # cur = B_h, prev = B_{h-1}
    if h < H_MIN: continue
    t = time.time(); c = (cur - prev).coeffs(); M = len(c) - 1
    assert M == 2 ** (h + 1) - 1 and all(c[k] > 0 for k in range(h + 1, M + 1)) and all(c[k] == 0 for k in range(h + 1))
    bad = [k for k in range(h + 2, M) if c[k] * c[k] <= c[k - 1] * c[k + 1]]
    ok &= not bad
    print(f"h={h:2d}  support {h+1}..{M}  interior LC failures: {len(bad)}  ({time.time()-t:.1f} s)", flush=True)
    del c
print("PASS" if ok else "FAIL", f"strict interior log-concavity for h={H_MIN}..{H_MAX}")
