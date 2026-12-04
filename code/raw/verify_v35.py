# SPDX-License-Identifier: AGPL-3.0-only
import sys,itertools,json,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parent/'verification-data'
sys.path.insert(0,str(ROOT/'figures-v3.5/sources'))
from base import load256,numeric,magic,strokes,REF
F=load256(); corpus={tuple(''.join(row) for row in L) for _,_,L in F}
kappa={'B':'R','R':'B','G':'G','Y':'Y'}
allsets=set()
for perm in [(1,2,0),(2,0,1)]:
 for reflection in ['main','anti']:
  valid=set()
  for diag in itertools.product('GY',repeat=3):
   for vw in itertools.product([('B','G'),('G','B'),('R','Y'),('Y','R')],repeat=3):
    L=[[None]*6 for _ in range(6)]
    def put(i,j,w):
     for (r,c),x in zip([(i,j),(i,5-j),(5-i,j),(5-i,5-j)],w):L[r][c]=x
    for i,x in enumerate(diag):put(i,i,(x,)*4)
    for i,j in enumerate(perm):
     a,b=vw[i];put(j,i,(a,a,b,b))
     for r,c in [(j,i),(j,5-i),(5-j,i),(5-j,5-i)]:
      rr,cc=(c,r) if reflection=='main' else (5-c,5-r)
      L[rr][cc]=kappa[L[r][c]]
    assert all(all(row) for row in L)
    if not all(sum(x in 'BG' for x in row)==3 for row in L):continue
    assert magic(numeric(L))
    valid.add(tuple(''.join(row) for row in L))
  assert len(valid)==64
  allsets |= valid
  print('cross permutation',perm,reflection,'64 normal magic colourings')
assert allsets==corpus
print('Constructive enumeration exactly matches all 256 published colourings')
D={i:L for i,_,L in F}
for R in range(8):
 for C in range(8):
  g=[[D[(2*R+r//6)*16+2*C+c//6][r%6][c%6] for c in range(12)] for r in range(12)]
  assert magic(numeric(g))
print('64 specified order-12 assemblies: normal magic')
data=json.loads((ROOT/'verification-historique-18-30/grilles_18_30.json').read_text())
mapc={'bleu':'B','rouge':'R','gris':'G','jaune':'Y'}
for k,v in data.items():
 L=[[mapc[x] for x in row] for row in v['couleurs']];assert magic(numeric(L));print('Higher-order grid',k,'normal magic')
f=json.loads((ROOT/'figures-v3.5/sources/fig9_sampled.json').read_text());K={**kappa,'.':None}
L=[[K[x] for x in row] for row in f['full10']];assert magic(numeric(L));print('Figure 9 order-10 example: normal magic')
print('All targeted checks passed')
