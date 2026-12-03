# Auteur : Anibal Edelberto Amiot — 3 déc. 2026 — Licence : AGPL-3.0-only.
# Écrit à la demande de l'auteur ; l'IA n'est ni auteur ni co-auteur.
from pathlib import Path
import json,itertools,numpy as np

def paires(n):
 seen=set();out=[]
 for r in range(n):
  for c in range(n):
   if (r,c) not in seen:
    q=((r+n//2)%n,(c+n//2)%n);seen.update([(r,c),q]);out.append(((r,c),q))
 return out

def construire(n,fixed_pairs,bits):
 ps=paires(n);g=np.full((n,n),-1,dtype=np.int8);mobile=[]
 for i,(p,q) in enumerate(ps):
  if i in fixed_pairs:g[p]=g[q]=2
  else:mobile.append((p,q))
 for (p,q),b in zip(mobile,bits):g[p]=b;g[q]=1-b
 assert np.all(g>=0)
 return g

def verifier(g):
 n=len(g);assert [(g==t).sum() for t in range(3)]==[n*n//3]*3
 assert np.array_equal(np.array([1,0,2])[g],np.roll(g,(n//2,n//2),(0,1)))
 f=(g==0).astype(float)-(g==1).astype(float);s=(g==2).astype(float)
 odd=(np.indices((n,n)).sum(0)%2)==1
 assert np.max(np.abs(np.fft.fft2(s)[odd]))<1e-8
 assert np.max(np.abs(np.fft.fft2(f)[~odd]))<1e-8
rng=np.random.default_rng(20261203);log=[]
for n in [6,12,18,24,30]:
 fixed=set(map(int,rng.choice(n*n//2,n*n//6,replace=False)))
 for _ in range(100):verifier(construire(n,fixed,rng.integers(0,2,n*n//3)))
 log.append(f'N={n}: 100 champs construits, tiers, demi-deplacement et loi de Fourier verifies.')
fixed=set(range(6));outs=set()
for bits in itertools.product([0,1],repeat=12):
 g=construire(6,fixed,bits);verifier(g);outs.add(g.tobytes())
assert len(outs)==4096
log.append('N=6, socle fixe: les 2^12=4096 orientations reconstruites et distinctes.')
Path('verification-type-motifs.txt').write_text('\n'.join(log)+'\n');print('\n'.join(log))
