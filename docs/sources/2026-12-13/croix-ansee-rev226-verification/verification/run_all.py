# SPDX-License-Identifier: AGPL-3.0-only
from pathlib import Path
import sys,subprocess,json,time
if not __debug__:raise RuntimeError('Run without -O: the checks use assertions.')
root=Path(__file__).resolve().parents[1];reports=root/'reports';reports.mkdir(exist_ok=True);start=time.monotonic();results=[]
for name in ['check_dictionary.py','check_historical.py','check_full_order18.py','check_constructions.py','check_original_scripts.py']:
 result=subprocess.run([sys.executable,str(Path(__file__).with_name(name))],capture_output=True,text=True)
 (reports/(name.replace('.py','.log'))).write_text(result.stdout+result.stderr)
 results.append({'script':name,'exit_code':result.returncode})
 print(name,'PASS' if result.returncode==0 else 'FAIL',flush=True)
 if result.returncode:
  print(result.stdout+result.stderr);raise SystemExit(result.returncode)
(reports/'run-all-results.json').write_text(json.dumps({'results':results,'seconds':round(time.monotonic()-start,3)},indent=2))
