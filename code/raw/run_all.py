# SPDX-License-Identifier: AGPL-3.0-only
"""Run the whole independent audit and write the logs.

Usage (from the root of the deposit):  python3 audit/run_all.py
Requires Python 3.9+ and NumPy. Total time: about one minute.
Outputs in audit/output/: sources256.json, atlas256-grey.svg, atlas256-colour.svg,
dictionary_tiles.json, dictionary_table.csv; logs in audit/logs/.
"""
import os, subprocess, sys, time, json, platform
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
OUT = os.path.join(HERE, 'output'); LOG = os.path.join(HERE, 'logs')
os.makedirs(OUT, exist_ok=True); os.makedirs(LOG, exist_ok=True)
DATA = os.path.join(ROOT, 'data', 'referent_256_v3.json')
SRC = os.path.join(OUT, 'sources256.json')
steps = [('a1_sources', [DATA, SRC]), ('a2_transport', [SRC]), ('a3_order18', []),
         ('a4_supplement', [SRC, OUT]), ('a5_atlas', [SRC, OUT])]
summary = {'python': platform.python_version(), 'steps': {}}
allok = True
for name, args in steps:
    t0 = time.time()
    p = subprocess.run([sys.executable, os.path.join(HERE, name + '.py')] + args, cwd=HERE,
                       capture_output=True, text=True)
    open(os.path.join(LOG, name + '.log'), 'w').write(p.stdout + p.stderr)
    ok = p.returncode == 0; allok &= ok
    summary['steps'][name] = {'pass': ok, 'seconds': round(time.time() - t0, 1)}
    print(p.stdout, end=''); print(p.stderr, end='', file=sys.stderr)
summary['all_pass'] = allok
json.dump(summary, open(os.path.join(LOG, 'summary.json'), 'w'), indent=1)
print('AUDIT', 'PASS' if allok else 'FAIL'); sys.exit(0 if allok else 1)
