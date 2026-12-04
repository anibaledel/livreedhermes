# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Anibal Edelberto Amiot
# Date des travaux : 4 décembre 2026
from pathlib import Path
import json,itertools,math,collections,hashlib,runpy
import numpy as np
ROOT=Path(__file__).resolve().parent;BASE=ROOT.parent
x=json.load(open(ROOT/'data/jeu-unifie-96.json'));lev=np.array(x['layer_of']);full={}
for p in x['plaques']:
 a=full.setdefault((p['famille'],p['couche']),np.full((12,12),255,np.uint8))
 for j,col in enumerate(x['colors']):
  for r,c in p[col+'_positions']:a[r,c]=j
out={}
for fam in sorted({k[0] for k in full}):
 for ca,cb in [('YANG','YANG-MUT'),('YIN','YIN-MUT')]:
  for bits in itertools.product([0,1],repeat=6):
   g=np.where(np.array(bits)[lev-1],full[fam,cb],full[fam,ca]).astype(np.uint8);out[g.tobytes()]=g
perms=[np.array(p,np.uint8) for p in itertools.permutations(range(3))]
rows,cols=np.indices((12,12))
def mirrors(g,a=11):return tuple(np.array_equal(g,h) for h in [g[(a-rows)%12,cols],g[rows,(a-cols)%12],g.T,g[(a-cols)%12,(a-rows)%12]])
def fixed(g):return next(t for t in range(3) if np.array_equal(g==t,np.roll(g,(6,6),(0,1))==t))
def tk(g):return min(np.roll(g,(r,c),(0,1)).tobytes() for r in range(12) for c in range(12))
def rk(g):return min(p[g].tobytes() for p in perms)
def tsk(g):
 # Colour normalise before every translate, hence all S3 names are included.
 return min(rk(np.roll(g,(r,c),(0,1))) for r in range(12) for c in range(12))
T=collections.defaultdict(set);R=collections.defaultdict(set);histkeys=set();histT=set();counts=collections.Counter();mirror_by_fixed=collections.Counter();hist4={}
for raw,g in out.items():
 k=tk(g);T[k].add(raw);R[rk(g)].add(raw);histT.add(k);histkeys.add(tsk(g));m=mirrors(g);counts[str(m)]+=1
 if all(m):hist4[raw]=g;mirror_by_fixed[fixed(g)]+=1
cross=collections.Counter();identical=0
rsets={frozenset(s) for s in R.values()}
for a in T.values():
 identical+=frozenset(a) in rsets
 for b in R.values():
  if a&b:cross[len(a&b)]+=1
report={'historical_count':len(out),'fixed_mirror_classes':dict(counts),'four_mirrors_by_fixed_tint':dict(mirror_by_fixed),'historical_four_mirror_grids':len(hist4),'historical_four_mirror_translation_classes':len({tk(g) for g in hist4.values()}),'partition_overlap':{'identical_blocks':identical,'nonempty_intersection_sizes':dict(cross)},'translation_closure_size':len(T)*144}
print('Historical',report,flush=True)
rb=ROOT/'data';data=json.load(open(rb/'four_axes_all.json'));flags=json.load(open(rb/'perfect_flags.json'));ext={}
for name in ['between','centre']:
 retained={};candidates=set();fx=collections.Counter();membership=[]
 for index,(entry,flag) in enumerate(zip(data[name],flags[name])):
  g=np.array([['VMO'.index(c) for c in row] for row in entry['g']],np.uint8)
  assert all(mirrors(g,11 if name=='between' else 0));assert np.array_equal(np.roll(g,(6,6),(0,1)),np.array(entry['pi'])[g]);candidates.add(g.tobytes())
  if flag:retained[g.tobytes()]=(index,g);fx[fixed(g)]+=1
 classes=collections.defaultdict(list)
 for raw,(index,g) in retained.items():classes[tk(g)].append((index,g))
 for number,(key,items) in enumerate(sorted(classes.items())):
  idx,g=items[0];normkey=tsk(g)
  membership.append({'class_index':number,'source_entry_index':idx,'grid_sha256':hashlib.sha256(g.tobytes()).hexdigest(),'in_512_fixed_coordinates':g.tobytes() in out,'historical_up_to_translation':key in histT,'historical_up_to_translation_and_renaming':normkey in histkeys,'level_grammar_family_and_word':None,'grid':[''.join('VMO'[c] for c in row) for row in g]})
 ext[name]={'candidates':len(candidates),'retained':len(retained),'retained_fixed_tint':dict(fx),'translation_classes':len(classes),'intersection_size_distribution':dict(collections.Counter(len(v) for v in classes.values())),'historical_named_fixed_coordinates':sum(raw in out for raw in retained),'historical_translation_classes':sum(m['historical_up_to_translation'] for m in membership),'historical_translation_renaming_classes':sum(m['historical_up_to_translation_and_renaming'] for m in membership)}
 (ROOT/f'{name}-membership.json').write_text(json.dumps(membership,indent=2));print(name,ext[name],flush=True)
report['extensions']=ext
# Exact combinatorial enumeration at side six: support choices and orientation words separately.
support_count=sum(1 for _ in itertools.combinations(range(18),6));orientation_count=sum(1 for _ in itertools.product([0,1],repeat=12))
report['general']={'M6':math.comb(18,6)*2**12,'M12':math.comb(72,24)*2**48,'enumerated_N6_supports':support_count,'enumerated_orientations_per_support':orientation_count,'scope':'Cartesian-factor enumeration, not a cellwise traversal of all 76,038,144 grids'}
# A distant second witness with an invariant support different from S.
rng=np.random.default_rng(358);pairs=[];seen=set()
for r in range(12):
 for c in range(12):
  if (r,c) not in seen:
   rr,cc=(r+6)%12,(c+6)%12;pairs.append(((r,c),(rr,cc)));seen|={(r,c),(rr,cc)}
selected=set(map(int,rng.choice(72,24,replace=False)));g=np.full((12,12),2,np.uint8)
for j,(p,q) in enumerate(pairs):
 if j not in selected:
  bit=int(rng.integers(2));g[p]=bit;g[q]=1-bit
assert all((g==t).sum()==48 for t in range(3))
assert np.array_equal(np.roll(g,(6,6),(0,1)),np.array([1,0,2])[g])
assert tsk(g) not in histkeys
report['second_witness']={'seed':358,'grid':[''.join('VMO'[c] for c in row) for row in g],'fixed_support_differs':not np.array_equal(g==2,next(iter(out.values()))==fixed(next(iter(out.values())))),'minimum_named_hamming_distance_to_512':min(int((g!=a).sum()) for a in out.values()),'scope':'outside historical corpus even up to translations and global tint renaming'}
# Recover historical family and selector for every member of the 288-class table.
lookup={}
for fam in sorted({k[0] for k in full}):
 for n in range(64):
  bits=np.array([(n>>i)&1 for i in range(6)]);a=np.where(bits[lev-1],full[fam,'YANG'],full[fam,'YANG-MUT']).astype(np.uint8)
  lookup[a.tobytes()]={'family':fam,'states':['YANG','YANG-MUT'],'word':n,'bits_level_1_to_6':bits.tolist(),'convention':'1 selects first image, 0 selects second'}
for name in ['between','centre']:
 path=ROOT/f'{name}-membership.json';items=json.loads(path.read_text())
 for m in items:
  a=np.array([['VMO'.index(c) for c in r] for r in m['grid']],np.uint8)
  m['level_grammar_family_and_word']=lookup.get(a.tobytes())
  m['family_status']='historical fixed-map selector recovered' if m['level_grammar_family_and_word'] else 'no historical fixed-coordinate selector; no extension-specific selector inferred'
 path.write_text(json.dumps(items,indent=2))
(ROOT/'results.json').write_text(json.dumps(report,indent=2));print('DONE',report['general'],flush=True)
