# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Anibal Edelberto Amiot
# Date des travaux : 4 décembre 2026
from pathlib import Path
import numpy as np,json,itertools,collections,time
ROOT=Path(__file__).resolve().parent;x=json.load(open(ROOT/'data/jeu-unifie-96.json'));lev=np.array(x['layer_of']);full={}
for p in x['plaques']:
 a=full.setdefault((p['famille'],p['couche']),np.full((12,12),255,np.uint8))
 for j,col in enumerate(x['colors']):
  for r,c in p[col+'_positions']:a[r,c]=j
out={}
for fam in sorted({k[0] for k in full}):
 for ca,cb in [('YANG','YANG-MUT'),('YIN','YIN-MUT')]:
  for n in range(64):
   a=np.where(np.array([(n>>i)&1 for i in range(6)])[lev-1],full[fam,ca],full[fam,cb]).astype(np.uint8);out[a.tobytes()]=a
corpus=np.array(list(out.values())).reshape(512,144)
def pack(a):
 n=len(a);masks=np.zeros((n,3,3),np.uint64)
 for j in range(144):
  for t in range(3):masks[:,t,j//64]|=(a[:,j]==t).astype(np.uint64)<<np.uint64(j%64)
 return masks
cm=pack(corpus)
def distance(a):
 m=pack(a);best=np.zeros(len(a),np.uint16)
 for j in range(0,len(a),512):
  common=np.bitwise_count(m[j:j+512,None,:,:]&cm[None,:,:,:]).sum((2,3));best[j:j+512]=144-common.max(1)
 return best.astype(np.uint8)
rng=np.random.default_rng(20261204);pairs=[];seen=set()
for r in range(12):
 for c in range(12):
  if (r,c) not in seen:
   p=r*12+c;q=((r+6)%12)*12+(c+6)%12;pairs.append((p,q));seen|={(r,c),((r+6)%12,(c+6)%12)}
p=np.array([a for a,b in pairs]);q=np.array([b for a,b in pairs]);histS=full['YANG','YANG'].ravel()==2
res={'sample_size_per_ensemble':100000,'seed':20261204,'distance':'minimum named-cell Hamming distance to all 512 exported grids; no translation or tint renaming minimisation','ensembles':{}}
for name in ['fixed_historical_support','all_supports_fixed_O']:
 n=100000;ori=rng.integers(0,2,(n,72),np.uint8)
 if name=='fixed_historical_support':mask=np.broadcast_to(histS[p],(n,72))
 else:
  scores=rng.random((n,72));idx=np.argpartition(scores,24,axis=1)[:,:24];mask=np.zeros((n,72),bool);np.put_along_axis(mask,idx,True,axis=1)
 ori=np.where(mask,2,ori).astype(np.uint8);a=np.empty((n,144),np.uint8);a[:,p]=ori;a[:,q]=np.array([1,0,2],np.uint8)[ori]
 assert np.all((a==2).sum(1)==48)
 ds=distance(a)
 # Direct independent cellwise check of first 20 values.
 assert np.array_equal(ds[:20],np.array([np.sum(corpus!=g,axis=1).min() for g in a[:20]]))
 res['ensembles'][name]={'histogram':{str(int(k)):int(v) for k,v in zip(*np.unique(ds,return_counts=True))},'minimum':int(ds.min()),'maximum':int(ds.max()),'mean':float(ds.mean()),'std':float(ds.std()),'quantiles_0_25_50_75_100':np.quantile(ds,[0,.25,.5,.75,1]).tolist()};print(name,res['ensembles'][name],flush=True)
(ROOT/'distance-results.json').write_text(json.dumps(res,indent=2))
