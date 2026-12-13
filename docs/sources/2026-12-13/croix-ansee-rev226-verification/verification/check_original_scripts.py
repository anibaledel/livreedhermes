# SPDX-License-Identifier: AGPL-3.0-only
from pathlib import Path
import subprocess,sys,json
root=Path(__file__).resolve().parents[1];rows=[]
for name,args in [('protocole_general.py',[]),('verifie_temoins.py',[]),('construction.py',['--ordres','6,10,18']),('fibres.py',['--ordres','6'])]:
 r=subprocess.run([sys.executable,str(root/'original-rev223/tools'/name),*args],capture_output=True,text=True)
 (root/'reports'/('original-'+name.replace('.py','.log'))).write_text(r.stdout+r.stderr)
 rows.append({'script':name,'arguments':args,'returncode':r.returncode})
 if r.returncode:raise RuntimeError(name+' failed: '+r.stdout+r.stderr)
(root/'reports/original-scripts-results.json').write_text(json.dumps(rows,indent=2));print('Four original revision-223 script commands PASS')
