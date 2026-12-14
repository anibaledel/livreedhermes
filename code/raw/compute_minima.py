# SPDX-License-Identifier: AGPL-3.0-only
# Anibal Edelberto Amiot, 2026. AI-assisted exact verification.
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import importlib.util,json,csv
ROOT=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('v',ROOT/'reference/verify_v12.py');v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)
def rank(matrix):
 a=[list(map(F,row)) for row in matrix];r=0
 if not a:return 0
 for c in range(len(a[0])):
  k=next((k for k in range(r,len(a)) if a[k][c]),None)
  if k is None:continue
  a[r],a[k]=a[k],a[r];q=a[r][c];a[r]=[x/q for x in a[r]]
  for k in range(len(a)):
   if k!=r and a[k][c]:
    q=a[k][c];a[k]=[x-q*y for x,y in zip(a[k],a[r])]
  r+=1
  if r==len(a):break
 return r
# Restrict a cosine-product polynomial to Y=pi/2-X exactly.
def restrict_quarter(poly):
 d={};phases=[(1,0),(0,1),(-1,0),(0,-1)]
 for (a,b),q in poly.items():
  re,im=phases[b%4]
  for part,z in enumerate((re,im)):
   key=(a-b,part);d[key]=d.get(key,F(0))+q*z
 return {k:x for k,x in d.items() if x}
def low_neumann_tests(bound):
 out=[]
 for K in range(1,bound):
  basis=[(m,n) for m in range(1,isqrt(K)+1,2) for n in range(1,isqrt(K)+1,2) if m*m+n*n==K]
  if not basis:continue
  cols=[restrict_quarter(v.mul(v.cs(m,0),v.cs(n,1))) for m,n in basis]
  keys=sorted(set().union(*(set(c) for c in cols)))
  matrix=[[c.get(k,F(0)) for c in cols] for k in keys]
  rk=rank(matrix);assert rk==len(basis),(K,'unexpected candidate')
  out.append(dict(K=K,basis=basis,rank=rk,dimension=len(basis),matrix=[[str(x) for x in row] for row in matrix]))
 return out
cert=json.loads((ROOT/'certificates-period12.json').read_text())['certificates']
cellinfo=json.loads((ROOT/'cells-period12.json').read_text())['cells']
assert [x['id'] for x in cellinfo if not x['cells_without_exterior_edge']]==[1,11,21]
rows=[]
for i,c in enumerate(cert,1):
 p,o,d,t=c['p'],c['orthogonal_type'],c['d'],c['diagonal_type'];K=c['K']
 base='D' if c['representative'].startswith('S') else 'N'
 if base=='N':
  km=K;bc='N';rep=c['representative'];proof='mixed_ground_state_comparison'
 elif p>=4:
  km=K;bc='D';rep=c['representative'];proof='three_interior_orthogonal_lines_exclude_N'
 elif d is None:
  assert p==2 and o=='s';km=2;bc='N';rep='cos(X)cos(Y)';proof='C_positive_factor_and_lowest_odd_odd_shell'
 elif d==1 and t=='s':
  km=10;bc='N';rep='G-(1,3)';proof='AC_positive_factor_and_exclusion_K2'
 else:
  assert p==2 and (d,t) in [(1,'c'),(2,'s')]
  low_neumann_tests(K);km=K;bc='D';rep=c['representative'];proof='exact_low_N_restriction_to_s_pi_over_2'
 if base=='N':
  KN=K;KD=10 if (p is None and d==1 and t=='s') else None
 elif p==2 and d is None:
  KD=K;KN=2
 elif p==2 and d==1 and t=='s':
  KD=K;KN=10
 else:
  KD=K;KN=None
 assert (KD is not None and KN is not None)==(cellinfo[i-1]['cells_without_exterior_edge']==0)
 proof='exact_positive_factor_identities' if KD is not None and KN is not None else 'interior_cell_and_Green_identity'
 rows.append(dict(id=i,K_D=KD,K_N=KN,orthogonal_levels=c['orthogonal_levels'],diagonal_levels=c['diagonal_levels'],
                  p=p,orthogonal_type=o,d=d,diagonal_type=t,K_periodic_constructed=K,
                  K_min_square=km,minimizing_boundary=bc,representative=rep,proof=proof))
# Exact Dirichlet realization of A; the factor sin(X)sin(Y) is positive on Q.
A=v.G(0,2,-1)
assert v.mul(v.scale(-1,v.mul(v.sn(1,0),v.sn(1,1))),A)==v.scale(F(1,2),v.S(1,3,-1))
# Exact positive-factor identity AC = 2 sin(X)sin(Y) G^-_{1,3}.
A=v.G(0,2,-1);C=v.scale(-1,v.mul(v.sn(2,0),v.sn(2,1)))
positive_prefactor=v.scale(-2,v.mul(v.sn(1,0),v.sn(1,1)))
assert v.mul(A,C)==v.mul(positive_prefactor,v.G(1,3,-1))
# K=2 cannot supply AC's diagonal X=Y: cos(X)cos(Y) restricts to cos^2(X), nonzero.
assert v.mul(v.cs(1,0),v.cs(1,1))
# On that diagonal, the Fourier coefficient at frequency zero is 1/2.
q={}
for (a,b),z in v.mul(v.cs(1,0),v.cs(1,1)).items():q[a+b]=q.get(a+b,F(0))+z
assert q.get(0)==F(1,2)
assert len(rows)==38 and sum(x['K_min_square']<x['K_periodic_constructed'] for x in rows)==2
result={'scope':'global minima within the 38 complete-level patterns at N=12, square sign agreement, Dirichlet or Neumann',
        'proof_basis':'Proposition 10 and Supplement S8: Green identity, exact boundary-cell classification and positive-factor identities',
        'low_N_restriction_tests':low_neumann_tests(40),
        'boundary_partition':{'D_only':sum(x['K_D'] is not None and x['K_N'] is None for x in rows),
                              'N_only':sum(x['K_N'] is not None and x['K_D'] is None for x in rows),
                              'both':sum(x['K_N'] is not None and x['K_D'] is not None for x in rows)},'minima':rows}
(ROOT/'minima12.json').write_text(json.dumps(result,indent=2)+'\n')
with (ROOT/'minima12.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print(json.dumps({'count':38,'changed':[x for x in rows if x['K_min_square']!=x['K_periodic_constructed']],
                  'boundary_partition':result['boundary_partition'],'low_shells':[(x['K'],x['rank'],x['dimension']) for x in result['low_N_restriction_tests']]},indent=2))
