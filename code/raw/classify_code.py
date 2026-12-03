# Auteur : Anibal Edelberto Amiot — 3 déc. 2026 — Licence : AGPL-3.0-only.
# Écrit à la demande de l'auteur ; l'IA n'est ni auteur ni co-auteur.
exec(open('check_six_levels.py').read())
from pathlib import Path
# Normalize the fixed tint to O=2 and the exchanged tints to V=0,M=1.
S=full['YANG','YANG']==2;mobile=~S
A0=full['YANG','YANG'];q0=(A0==1)[mobile].astype(np.uint8)
u=((full['YANG-MUT','YANG']==1)[mobile].astype(np.uint8)^q0)
v=((full['YIN+YANG','YANG']==1)[mobile].astype(np.uint8)^q0)
level=lev[mobile]
B=np.array([(level==i).astype(np.uint8) for i in range(1,7)]+[u,v])
words=np.array([[((w>>i)&1) for i in range(8)] for w in range(256)],dtype=np.uint8)
C=(words@B)%2
assert len({a.tobytes() for a in C})==256
normalized=set()
for raw in out:
 g=np.frombuffer(raw,dtype=np.uint8).reshape(12,12)
 h=np.roll(g,(6,6),(0,1));fx=next(i for i in range(3) if np.array_equal(g==i,h==i));assert np.array_equal(g==fx,S)
 others=[i for i in range(3) if i!=fx];normalized.add((g[mobile]==others[1]).astype(np.uint8).tobytes())
assert normalized=={(q0^a).tobytes() for a in C}
from collections import Counter
weights=dict(sorted(Counter(map(int,C.sum(1))).items()))
print('Normalized code: [96,8,16]; weights',weights)
for i in range(1,7):
 print('level',i,'types',dict(Counter(zip(u[level==i].tolist(),v[level==i].tolist()))))
# Criterion uses 72 within-group equalities, 6 parities, 10 shared-slope equalities.
groups=[]
for i in range(1,7):groups.append([[j for j in range(96) if level[j]==i and u[j]==a and v[j]==b] for a,b in [(0,0),(1,0),(0,1),(1,1)]])
H=[]
for gs in groups:
 for ids in gs:
  for j in ids[1:]:
   row=np.zeros(96,dtype=np.uint8);row[ids[0]]=row[j]=1;H.append(row)
 row=np.zeros(96,dtype=np.uint8)
 for ids in gs:row[ids[0]]=1
 H.append(row)
for k in range(1,6):
 for j in [1,2]:
  row=np.zeros(96,dtype=np.uint8)
  for idx in [groups[k][0][0],groups[k][j][0],groups[0][0][0],groups[0][j][0]]:row[idx]^=1
  H.append(row)
H=np.array(H);assert H.shape==(88,96) and not np.any((C@H.T)%2)
def rank(a):
 a=a.copy();r=0
 for j in range(a.shape[1]):
  ix=next((i for i in range(r,len(a)) if a[i,j]),None)
  if ix is None:continue
  a[[r,ix]]=a[[ix,r]]
  for i in range(len(a)):
   if i!=r and a[i,j]:a[i]^=a[r]
  r+=1
 return r
assert rank(H)==88
# Full named corpus has only fixed M or O in its supplied palette.
def classify(g,named=False):
 fixed=[t for t in range(3) if np.array_equal(g==t,S)]
 if len(fixed)!=1:return False
 fx=fixed[0]
 if named and fx not in [1,2]:return False
 o=[t for t in range(3) if t!=fx];q=(g[mobile]==o[1]).astype(np.uint8)
 return not np.any((H@(q^q0))%2)
assert all(classify(np.frombuffer(raw,dtype=np.uint8).reshape(12,12),True) for raw in out)
root=Path('chladni216/axes-chladni-v2.16/supplement-quatre-axes/verification/rb');ds=json.loads((root/'four_axes_all.json').read_text());fl=json.loads((root/'perfect_flags.json').read_text());checks={}
for name in ['between','centre']:
 vals=[]
 for e,flag in zip(ds[name],fl[name]):
  g=np.array([['VMO'.index(t) for t in row] for row in e['g']],dtype=np.uint8)
  if classify(g):vals.append((e,flag))
 checks[name]={'historical_up_to_tint_renaming':len(vals),'historical_binary_O':sum(bool(flag) for _,flag in vals)}
print('extensions:',checks)
Path('classification-code-historique.json').write_text(json.dumps(dict(fixed_support=S.astype(int).tolist(),level_mobile=level.tolist(),q0=q0.tolist(),u=u.tolist(),v=v.tolist(),groups=groups,generator=B.tolist(),parity_check=H.tolist(),weight_distribution=weights,extension_checks=checks),indent=2))
