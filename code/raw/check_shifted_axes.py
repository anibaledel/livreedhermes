# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Anibal Edelberto Amiot
# Date des travaux : 4 décembre 2026
from pathlib import Path
import json,itertools,collections,numpy as np
root=Path(__file__).resolve().parent;x=json.load(open(root/'data/jeu-unifie-96.json'));lev=np.array(x['layer_of']);full={}
for p in x['plaques']:
 a=full.setdefault((p['famille'],p['couche']),np.zeros((12,12),np.uint8))
 for j,col in enumerate(x['colors']):
  for r,c in p[col+'_positions']:a[r,c]=j
out={}
for fam in sorted({k[0] for k in full}):
 for ca,cb in [('YANG','YANG-MUT'),('YIN','YIN-MUT')]:
  for n in range(64):
   g=np.where(np.array([(n>>i)&1 for i in range(6)])[lev-1],full[fam,ca],full[fam,cb]).astype(np.uint8);out[g.tobytes()]=g
r,c=np.indices((12,12));hist=collections.Counter();concurrent=0
for g in out.values():
 axes=[any(np.array_equal(g,h) for h in images) for images in [[g[(k-r)%12,c] for k in range(12)],[g[r,(k-c)%12] for k in range(12)],[g[(c+k)%12,(r-k)%12] for k in range(12)],[g[(k-c)%12,(k-r)%12] for k in range(12)]]]
 hist[str(tuple(axes))]+=1
 for a in range(12):
  found=False
  for b in range(12):
   if (a-b)%2:continue
   # Diagonal through same H,V intersection: k=(a-b)/2; anti k=(a+b)/2.
   # On the torus the alternative lifts differing by 6 must also be admitted.
   for k in [((a-b)//2)%12,((a-b)//2+6)%12]:
    l=(a-k)%12
    if all(np.array_equal(g,h) for h in [g[(a-r)%12,c],g[r,(b-c)%12],g[(c+k)%12,(r-k)%12],g[(l-c)%12,(l-r)%12]]):found=True;break
   if found:break
  if found:concurrent+=1;break
res={'pure_mirrors_somewhere_by_direction':dict(hist),'four_pure_mirrors_with_common_geometric_centre':concurrent,'convention':'H_a:(a-r,c), V_b:(r,b-c), D_k:(c+k,r-k), A_l:(l-c,l-r), all coordinates mod12; no glide translation along an axis'}
(root/'shifted-axes.json').write_text(json.dumps(res,indent=2));print(res)
