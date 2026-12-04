# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Anibal Edelberto Amiot
# Date des travaux : 4 décembre 2026
from pathlib import Path
import math,json,itertools,collections
import numpy as np
ROOT=Path(__file__).resolve().parent

def burnside(N):
 total_id=0;total_pi=0;terms=[]
 for r in range(N):
  for c in range(N):
   cyc=[];p=(0,0)
   while p not in cyc:cyc.append(p);p=((p[0]+r)%N,(p[1]+c)%N)
   d=len(cyc);sig=(N//2,N//2);k=cyc.index(sig) if sig in cyc else None
   h=d if k is not None else 2*d;m=N*N//h
   vals=[]
   for b in [0,1]:
    ok=(not(b and d%2)) and (k is None or (b*k)%2==1)
    val=math.comb(m,m//3)*2**(2*m//3) if ok and m%3==0 else 0;vals.append(val)
   total_id+=vals[0];total_pi+=vals[1];terms.append({'translation':[r,c],'order':d,'sigma_power':k,'fixed_fields_id':vals[0],'fixed_fields_pi':vals[1]})
 assert total_id%(N*N)==0 and (total_id+total_pi)%(2*N*N)==0
 return {'N':N,'M_named_fixed_transposition':math.comb(N*N//2,N*N//6)*2**(N*N//3),'translation_classes_fixed_transposition':total_id//(N*N),'translation_classes_all_three_fixed_tint_names':3*total_id//(N*N),'translation_and_all_tint_renaming_classes':(total_id+total_pi)//(2*N*N),'terms':terms}
result={'burnside':[burnside(6),burnside(12)]}
# Fixed historical support: exact mirror constraints on 48 mobile half-shift pairs.
z=json.load(open(ROOT/'data/classification-code-historique.json'));S=np.array(z['fixed_support'],bool);pairs=[];owner={}
for r,c in zip(*np.where(~S)):
 if (r,c) not in owner:
  i=len(pairs);p=(int(r),int(c));q=((r+6)%12,(c+6)%12);pairs.append((p,q));owner[p]=(i,0);owner[q]=(i,1)
fs=[lambda r,c:(11-r,c),lambda r,c:(r,11-c),lambda r,c:(c,r),lambda r,c:(11-c,11-r)]
edges=[[] for _ in pairs]
for f in fs:
 assert all(S[r,c]==S[f(r,c)] for r in range(12) for c in range(12))
 for i,(p,q) in enumerate(pairs):
  j,b=owner[f(*p)];edges[i].append((j,b));edges[j].append((i,b))
assign={};components=0;ok=True
for i in range(48):
 if i in assign:continue
 components+=1;assign[i]=0;todo=[i]
 while todo:
  a=todo.pop()
  for b,e in edges[a]:
   want=assign[a]^e
   if b in assign:ok&=assign[b]==want
   else:assign[b]=want;todo.append(b)
result['fixed_support_four_mirrors']={'variables':48,'free_components':components,'consistent':bool(ok),'count':2**components if ok else 0,'fraction_of_2_to_48':f'2^{components-48}' if ok else '0','historical_normalised_count':64,'maps':'H(11-r,c), V(r,11-c), D(c,r), A(11-c,11-r)'}
(ROOT/'general-results.json').write_text(json.dumps(result,indent=2))
print(json.dumps({**result,'burnside':[{k:v for k,v in x.items() if k!='terms'} for x in result['burnside']]},indent=2))
# Enumerate all 64 solutions of the mirror-constraint graph, then compare with the code.
labels={};bases=[]
for i in range(48):
 if i in labels:continue
 j=len(bases);bases.append(i);todo=[i];labels[i]=(j,0)
 while todo:
  a=todo.pop();cj,sg=labels[a]
  for b,e in edges[a]:
   if b not in labels:labels[b]=(cj,sg^e);todo.append(b)
H=np.array(z['parity_check'],np.uint8);q0=np.array(z['q0'],np.uint8);mirror_solutions=set();blocks=collections.Counter()
for n in range(64):
 g=np.full((12,12),2,np.uint8)
 for i,(p,q) in enumerate(pairs):
  j,sg=labels[i];g[p]=((n>>j)&1)^sg;g[q]=1-g[p]
 assert all(np.array_equal(g,np.array([[g[f(r,c)] for c in range(12)] for r in range(12)])) for f in fs)
 d=g[~S]^q0;assert not ((H@d)%2).any();mirror_solutions.add(g.tobytes());gs=z['groups'][0];blocks[(int(d[gs[1][0]]^d[gs[0][0]]),int(d[gs[2][0]]^d[gs[0][0]]))]+=1
assert len(mirror_solutions)==64
result['fixed_support_four_mirrors']['all_solutions_in_historical_code']=True
result['fixed_support_four_mirrors']['alpha_beta_distribution']={str(k):v for k,v in blocks.items()}
(ROOT/'general-results.json').write_text(json.dumps(result,indent=2));print('ALL 64 mirror solutions belong to the historical code;',blocks)
