# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Anibal Edelberto Amiot
"""Run every verification script with --verifie and summarise data/resultats-etablis.json."""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = ["audit297.py", "verify_geometric_pad.py", "verify_geometric_grids.py",
           "verify_families_triangles.py", "geo_pad_protocol.py", "verify_phase_and_restart.py",
           "verify_reference_and_concurrency.py", "verify_multicube_frame.py", "verify_large.py", "verify_order18_tricolor.py", "construction_order18_halfshift.py", "construction_order18_blocs3.py", "verify_order18_code.py", "verify_order18_parite.py"]

if __name__ == "__main__":
    for script in SCRIPTS:
        print(f"--- {script}")
        subprocess.run([sys.executable, os.path.join(HERE, script), "--verifie"],
                       check=True, cwd=HERE)
    with open(os.path.join(HERE, "data", "resultats-etablis.json"), encoding="utf-8") as handle:
        print(json.dumps(sorted(json.load(handle)), ensure_ascii=False))
