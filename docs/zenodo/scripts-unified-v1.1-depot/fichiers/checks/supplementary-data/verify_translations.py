# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Anibal Edelberto Amiot
# Date des travaux : 4 décembre 2026
from pathlib import Path
import json,itertools,hashlib
import numpy as np
ROOT=Path(__file__).resolve().parent
x=json.loads((ROOT/'jeu-unifie-96.json').read_text());z=json.loads((ROOT/'classification-code-historique.json').read_text());S=np.array(z['fixed_support'],bool);q0=np.array(z['q0'],np.uint8);H=np.array(z['parity_check'],np.uint8);groups=z['groups'];lev=np.array(x['layer_of']);full={}
for p in x['plaques']:
 a=full.setdefault((p['famille'],p['couche']),np.full((12,12),255,np.uint8))
 for j,col in enumerate(x['colors']):
  for r,c in p[col+'_positions']:assert a[r,c]==255;a[r,c]=j
perms=[np.array(p,np.uint8) for p in itertools.permutations(range(3))]
def normalise(a):
 fixed=[t for t in range(3) if np.array_equal(a==t,S)];assert len(fixed)==1
 f=fixed[0];mobile=[t for t in range(3) if t!=f]
 # Ascending original tint codes: the first mobile tint maps to V=0, the second to M=1.
 lut=np.zeros(3,np.uint8);lut[f]=2;lut[mobile[0]]=0;lut[mobile[1]]=1
 return lut[a],f
out={};block_map=[];normalised=set()
for fam in sorted({k[0] for k in full}):
 for ca,cb in [('YANG','YANG-MUT'),('YIN','YIN-MUT')]:
  a,b=full[fam,ca],full[fam,cb];assert np.array_equal(np.roll(a,(6,6),(0,1)),b);blocks=set();words=set()
  for bits in itertools.product([0,1],repeat=6):
   g=np.where(np.array(bits)[lev-1],b,a).astype(np.uint8);assert all((g==j).sum()==48 for j in range(3));n,f=normalise(g);q=n[~S];d=q^q0;assert not ((H@d)%2).any();alpha=int(d[groups[0][1][0]]^d[groups[0][0][0]]);beta=int(d[groups[0][2][0]]^d[groups[0][0][0]]);blocks.add((alpha,beta));words.add(q.tobytes());normalised.add(q.tobytes());out[g.tobytes()]=g
  assert len(blocks)==1 and len(words)==64
  block_map.append({'family':fam,'states':[ca,cb],'alpha_beta':list(next(iter(blocks))),'fixed_tint':int(f),'normalised_count':len(words)})
assert len(out)==512 and len(normalised)==256
sets={k:set() for k in ['half_shift','renaming','translations','translations_and_renaming']};stab={};members={}
for raw,a in sorted(out.items()):
 ts=[np.roll(a,(r,c),(0,1)) for r in range(12) for c in range(12)];key=min(t.tobytes() for t in ts)
 sets['half_shift'].add(min(raw,np.roll(a,(6,6),(0,1)).tobytes()));sets['renaming'].add(min(p[a].tobytes() for p in perms));sets['translations'].add(key);sets['translations_and_renaming'].add(min(p[t].tobytes() for t in ts for p in perms));n=sum(np.array_equal(a,t) for t in ts);stab[n]=stab.get(n,0)+1;members[key]=members.get(key,0)+1
counts={k:len(v) for k,v in sets.items()};assert counts=={'half_shift':256,'renaming':128,'translations':128,'translations_and_renaming':64};assert stab=={1:512}
report={'counts':counts,'exact_translation_stabilizer_sizes':stab,'translation_class_intersection_sizes':sorted(set(members.values())),'normalisation':'fixed tint to O; remaining original codes in ascending order to V,M','blocks_by_family_and_pair':block_map,'source_sha256':hashlib.sha256((ROOT/'jeu-unifie-96.json').read_bytes()).hexdigest()}
(ROOT/'verification-translations-v019.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
