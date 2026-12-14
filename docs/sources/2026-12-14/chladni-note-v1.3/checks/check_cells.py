# SPDX-License-Identifier: AGPL-3.0-only
# Anibal Edelberto Amiot, 2026; exact rational geometry, AI-assisted implementation.
from pathlib import Path
from fractions import Fraction as F
import json
ROOT=Path(__file__).resolve().parent

def tidy(poly):
 out=[]
 for v in poly:
  if not out or v!=out[-1]:out.append(v)
 if len(out)>1 and out[0]==out[-1]:out.pop()
 return out

def clip(poly,a,b,c,sgn):
 out=[]
 for u,v in zip(poly,poly[1:]+poly[:1]):
  fu=sgn*(a*u[0]+b*u[1]-c);fv=sgn*(a*v[0]+b*v[1]-c)
  if fu>=0:out.append(u)
  if fu*fv<0:
   t=fu/(fu-fv);out.append((u[0]+t*(v[0]-u[0]),u[1]+t*(v[1]-u[1])))
 return tidy(out)

def exterior_edge(poly):
 return any(u!=v and any(u[k]==v[k]==q for k in [0,1] for q in [0,1]) for u,v in zip(poly,poly[1:]+poly[:1]))

def cells(cert):
 O=[F(x) for x in cert['orthogonal_positions']];D=[F(x) for x in cert['diagonal_positions']]
 lines=set()
 for x in O:
  if 0<x<1:lines|={(1,0,x),(0,1,x)}
 for x in D:
  for k in [0,1]:
   if 0<x+k<2:lines.add((1,1,x+k))
  for k in [-1,0]:
   if -1<x+k<1:lines.add((-1,1,x+k))
 polygons=[[(F(0),F(0)),(F(1),F(0)),(F(1),F(1)),(F(0),F(1))]]
 for a,b,c in sorted(lines):
  nxt=[]
  for poly in polygons:
   vals=[a*x+b*y-c for x,y in poly]
   if min(vals)<0<max(vals):
    nxt.extend([clip(poly,a,b,c,1),clip(poly,a,b,c,-1)])
   else:nxt.append(poly)
  polygons=nxt
 inside=[p for p in polygons if not exterior_edge(p)]
 boundary=[p for p in polygons if exterior_edge(p)]
 assert boundary
 area=sum(abs(sum(x*v[1]-y*v[0] for (x,y),v in zip(p,p[1:]+p[:1])))/2 for p in polygons)
 assert area==1
 return dict(cell_count=len(polygons),cells_without_exterior_edge=len(inside),cells_with_exterior_edge=len(boundary),
             interior_witness=[[str(x),str(y)] for x,y in inside[0]] if inside else None)

def main():
 certs=json.loads((ROOT/'certificates-period12.json').read_text())['certificates'];out=[]
 for i,c in enumerate(certs,1):out.append(dict(id=i,**cells(c)))
 exceptional=[c['id'] for c in out if not c['cells_without_exterior_edge']]
 assert exceptional==[1,11,21],exceptional
 (ROOT/'cells-period12.json').write_text(json.dumps({'scope':'exact polygon cells, exterior edges distinguished from point contacts','exceptions':exceptional,'cells':out},indent=2)+'\n')
 print('38 partitions checked; only IDs',exceptional,'have no closed cell away from exterior edges')
if __name__=='__main__':main()
