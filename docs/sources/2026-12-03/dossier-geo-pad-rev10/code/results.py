# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Anibal Edelberto Amiot
"""Write verification results to data/resultats-etablis.json when --verifie is given."""
import json
import os
import sys

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "resultats-etablis.json")


def finish(name, results, argv=None):
    argv = sys.argv if argv is None else argv
    if "--verifie" not in argv:
        print(f"{name}: all checks passed (run with --verifie to record results)")
        return
    data = {}
    if os.path.exists(PATH):
        with open(PATH, encoding="utf-8") as handle:
            data = json.load(handle)
    data[name] = results
    os.makedirs(os.path.dirname(PATH), exist_ok=True)
    with open(PATH, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2, ensure_ascii=False, sort_keys=True)
        handle.write("\n")
    print(f"{name}: results written to {PATH}")
