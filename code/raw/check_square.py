# SPDX-License-Identifier: AGPL-3.0-only
# Anibal Edelberto Amiot, 2026. Exploration implemented with AI assistance.
from fractions import Fraction as F
from pathlib import Path
import importlib.util,json
ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('v',ROOT/'reference/verify_v12.py');v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
def local(a,b,mod):
 # Exact supporting coordinates in the open square, no sampled signs.
 for xi in a:
  x=F(xi,mod)
  if not 0<x<1:continue
  for si in b:
   for k in range(2):
    s=F(si,mod)+k;y=s-x
    if 0<y<1:
     if (si-xi)%mod not in a or (si-2*xi)%mod not in b:return False
 return True
def uniform_inside(mask,mod,periods):
    # All supporting positions strictly inside the projected open interval.
    pos=sorted(x+k*mod for k in range(periods) for x in mask if 0<x+k*mod<periods*mod)
    return len({b-a for a,b in zip(pos,pos[1:])})<=1

def exact_witnesses():
    # C = 4 sin(X) sin(Y) [cos(X) cos(Y)]; the prefactor is positive in Q.
    C=v.scale(-1,v.mul(v.sn(2,0),v.sn(2,1)))
    prefactor=v.scale(-4,v.mul(v.sn(1,0),v.sn(1,1)))
    u=v.mul(v.cs(1,0),v.cs(1,1))
    assert C==v.mul(prefactor,u)
    assert {a*a+b*b for a,b in u}=={2}
    # sin(X)sin(Y) A = S^-_{1,3}/2; sin(X)sin(Y)>0 in Q.
    A=v.G(0,2,-1)
    u=v.mul(v.scale(-1,v.mul(v.sn(1,0),v.sn(1,1))),A)
    assert u==v.scale(F(1,2),v.S(1,3,-1))
    assert {a*a+b*b for a,b in u}=={10}
    return {'C_alternative_Neumann_K':2,'A_alternative_Dirichlet_K':10,
            'proof_of_positive_prefactors':'sin X sin Y > 0 on (0,pi)^2'}
rows=[]
for N in range(2,31,2):
 mod=2*N
 O=[frozenset(vv%mod for vv in (j,-j,j+N,-j+N)) for j in range(N//2+1)]
 D=[frozenset(vv%mod for vv in (2*j,-2*j)) for j in range(N//2+1)]
 masks=[]
 for levs in (O,D):
  sets=[frozenset()]
  for lev in levs:sets.extend(a|lev for a in sets[:])
  for mask in sets[1:]:
   assert uniform_inside(mask,mod,1 if levs is O else 2)==v.coset(mask,mod),('finite-interval lattice',N,sorted(mask))
  masks.append([a for a in sets[1:] if v.coset(a,mod)])
 square=[];period=[]
 for a in masks[0]:
  for b in masks[1]:
   if local(a,b,mod):square.append((a,b))
   # Every failure of global closure has an interior witness after one half-shift.
   for xi in a:
    for si in b:
     yi=(si-xi)%mod
     if yi in a and (si-2*xi)%mod in b:continue
     choices=[(xi,yi),((xi+N)%mod,(yi-N)%mod)]
     witnesses=[(xx,yy) for xx,yy in choices if 0<xx<mod and 0<yy<mod]
     assert witnesses,('untransportable bad crossing',N,xi,si)
     for xx,yy in witnesses:
      assert (xx+yy)%mod in b
      assert yy not in a or (yy-xx)%mod not in b
   if all((s-x)%mod in a and (s-2*x)%mod in b for s in b for x in a):period.append((a,b))
 extra=[{'O':sorted(a),'D':sorted(b)} for a,b in square if (a,b) not in period]
 rows.append(dict(N=N,nonempty_masks_per_reading=2**(N//2+1)-1,
                  pure_interval_test_matches_coset=True,local_mixed=len(square),periodic_mixed=len(period),
                  total_square=len(masks[0])+len(masks[1])+len(square),extra=extra))
result={'scope':'exact finite supporting-line and crossing checks, not a numerical search over eigenfunctions',
        'witness_identities':exact_witnesses(),'periods':rows}
print(json.dumps(result,indent=2));(ROOT/'square-results.json').write_text(json.dumps(result,indent=2)+'\n')
