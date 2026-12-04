# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Anibal Edelberto Amiot
# Date des travaux : 4 décembre 2026
from pathlib import Path
import json,numpy as np
root=Path(__file__).resolve().parent;sets=[]
for n in ['between','centre']:
 vals=json.load(open(root/f'{n}-membership.json'));keys=set()
 for e in vals:
  g=np.array([['VMO'.index(c) for c in r] for r in e['grid']],np.uint8)
  keys.add(min(np.roll(g,(r,c),(0,1)).tobytes() for r in range(12) for c in range(12)))
 sets.append(keys)
r={'between':len(sets[0]),'centre':len(sets[1]),'intersection':len(sets[0]&sets[1]),'union':len(sets[0]|sets[1])};assert r=={'between':288,'centre':3200,'intersection':0,'union':3488};(root/'union.json').write_text(json.dumps(r,indent=2));print(r)
