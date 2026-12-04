# Auteur : Anibal Edelberto Amiot — 3 déc. 2026 — Licence : AGPL-3.0-only.
# Écrit à la demande de l'auteur ; l'IA n'est ni auteur ni co-auteur.
import json,itertools,numpy as np
x=json.load(open('upload/jeu-unifie-96.json'));lev=np.array(x['layer_of']);full={}
for p in x['plaques']:
 k=p['famille'],p['couche'];a=full.setdefault(k,np.full((12,12),-1,dtype=int))
 for j,col in enumerate(x['colors']):
  for r,c in p[col+'_positions']:assert a[r,c]<0;a[r,c]=j
assert all(np.all(a>=0) for a in full.values())
out=set();pairs=0
for fam in sorted({k[0] for k in full}):
 for ca,cb in [('YANG','YANG-MUT'),('YIN','YIN-MUT')]:
  a,b=full[fam,ca],full[fam,cb];assert np.array_equal(np.roll(a,(6,6),(0,1)),b);pairs+=1
  for bits in itertools.product([0,1],repeat=6):
   g=np.where(np.array(bits)[lev-1],b,a)
   assert all((g==j).sum()==48 for j in range(3))
   h=np.roll(g,(6,6),(0,1))
   ps=[p for p in itertools.permutations(range(3)) if np.array_equal(np.array(p)[g],h)]
   assert len(ps)==1 and sum(ps[0][j]==j for j in range(3))==1
   out.add(g.astype('uint8').tobytes())
print('Paires',pairs,'mots',pairs*64,'grilles distinctes',len(out),'equilibre 48/48/48 et demi-decalage par transposition : tous verifies')
def canonical(raw):
 a=np.frombuffer(raw,dtype='uint8').astype(int)
 return min(np.array(p,dtype='uint8')[a].tobytes() for p in itertools.permutations(range(3)))
print('Classes sous renommage global',len({canonical(g) for g in out}))
