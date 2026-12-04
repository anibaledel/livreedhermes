# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Anibal Edelberto Amiot
# Date des travaux : 4 décembre 2026
from pathlib import Path
import itertools,json,time
import numpy as np
start=time.time();N=6;pairs=[];seen=set()
for r in range(N):
 for c in range(N):
  i=r*N+c;j=((r+3)%6)*6+(c+3)%6
  if i not in seen:pairs.append((i,j));seen|={i,j}
a=np.array([i for i,j in pairs]);b=np.array([j for i,j in pairs]);bits=((np.arange(4096)[:,None]>>np.arange(12))&1).astype(np.uint8);supports=list(itertools.combinations(range(18),6));total=0
for st in range(0,len(supports),32):
 chunk=supports[st:st+32];k=len(chunk);q=np.full((k,4096,18),2,np.uint8)
 for j,S in enumerate(chunk):q[j,:,list(i for i in range(18) if i not in S)]=bits.T
 q=q.reshape(-1,18);g=np.empty((len(q),36),np.uint8);g[:,a]=q;g[:,b]=np.array([1,0,2],np.uint8)[q]
 assert np.all((g==0).sum(1)==12) and np.all((g==1).sum(1)==12) and np.all((g==2).sum(1)==12)
 assert np.array_equal(g[:,b],np.array([1,0,2],np.uint8)[g[:,a]])
 total+=len(g)
assert total==76038144
result={'N':6,'grids_traversed':total,'fixed_tint':'C','spatial_quotient':False,'checks':['12 cells per tint','half-shift swaps A/B, fixes C'],'seconds':round(time.time()-start,2),'uniqueness':'support and 12 orientation bits are uniquely recoverable from each grid'}
Path(__file__).with_name('enumeration-N6.json').write_text(json.dumps(result,indent=2));print(result,flush=True)
