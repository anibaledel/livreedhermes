# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Anibal Edelberto Amiot
# Écrit à la demande de l'auteur ; l'IA n'est ni auteur ni co-auteur.
"""General construction for n=6t, t odd. Numerical tests support, but do
not replace, the proofs in Theoreme-general-6t-fr.md.
"""
from pathlib import Path
from itertools import product,combinations
from collections import Counter
from functools import lru_cache
from math import comb
import json,hashlib
import numpy as np
ROOT=Path(__file__).resolve().parent
SWAP=np.array([1,0,2,3],dtype=np.uint8);MERGE=np.array([0,0,1,2],dtype=np.uint8)

def geometry(t,sign=1):
 n=6*t;m=n//2;r,c=np.indices((m,m));f=lambda x:np.minimum(x%6,5-x%6)
 delta=(sign*(f(c)-f(r)))%3
 return np.where(delta==0,2,np.where(delta==1,0,1)).astype(np.uint8)

def source(F,bits,eta=1):
 m=len(F);n=2*m;L=np.full((n,n),3,dtype=np.uint8);vertical=list(zip(*np.where(F==1)));assert len(bits)==len(vertical)
 def put(i,j,A):L[np.ix_([i,n-1-i],[j,n-1-j])]=A
 for (i,j),b in zip(vertical,bits):
  A=np.array([[2,2],[0,0]] if b else [[0,0],[2,2]],dtype=np.uint8)
  put(i,j,A);put(j,i,SWAP[A.T])
 return L if eta==1 else L[::-1].copy()

def assemble(L,epsilon):
 A=MERGE[L];pi=np.array([1,0,2],dtype=np.uint8);C=pi[A[::-1]] if epsilon==-1 else A[::-1]
 return np.block([[A,pi[C]],[C,pi[A]]])

def canonical(A):
 order=sorted(range(3),key=lambda k:int(np.flatnonzero(A.ravel()==k)[0]));lut=np.empty(3,dtype=np.uint8)
 for i,k in enumerate(order):lut[k]=i
 return lut[A].tobytes()

def lift(A,F):
 m=len(F);n=2*m;L=np.full((n,n),3,dtype=np.uint8)
 for i in range(m):
  for j in range(m):
   ix=np.ix_([i,n-1-i],[j,n-1-j]);block=A[ix]
   if F[i,j]==1:L[ix]=np.where(block==0,0,2)
   elif F[i,j]==0:L[ix]=np.where(block==0,1,2)
 return L

def verify(F,L,G,t,eps,eta):
 n=6*t;m=n//2;r,c=np.indices((n,n));T=n*n+1;M=n*T//2;b=n*r+c+1;v=n*r+n-c
 def numerical(A):
  Q=np.stack([b,T-b,v,T-v])[A,r,c]
  assert np.array_equal(np.sort(Q.ravel()),np.arange(1,T))
  assert np.all(Q.sum(0)==M) and np.all(Q.sum(1)==M)
  assert np.trace(Q)==np.trace(Q[:,::-1])==M
  assert np.bincount(A.ravel(),minlength=4).tolist()==[6*t*t,6*t*t,12*t*t,12*t*t]
  h=Q+Q[:,::-1]==T;v0=Q+Q[::-1]==T;d=Q+Q[::-1,::-1]==T
  assert [int(x.sum()//2) for x in [h,v0,d]]==[6*t*t]*3
  assert np.array_equal(np.where(h[:m,:m],0,np.where(v0[:m,:m],1,2)),F)
  return Q
 Q=numerical(L)
 assert np.array_equal(L.T,SWAP[L]) if eta==1 else np.array_equal(L[::-1,::-1].T,SWAP[L])
 assert np.bincount(G.ravel(),minlength=3).tolist()==[48*t*t]*3
 assert np.array_equal(np.roll(G,(n,n),(0,1)),np.array([1,0,2])[G])
 contrast=(G==0).astype(int)-(G==1)
 assert np.array_equal(contrast[::-1],eps*contrast) and np.array_equal(contrast.T,eta*contrast)
 for rr,cc in [(0,0),(0,n),(n,0),(n,n)]:numerical(lift(G[rr:rr+n,cc:cc+n],F))
 return Q

def block_candidates(t):
 m=3*t;f=np.minimum(np.arange(m)%6,5-np.arange(m)%6);out=[]
 for bits in product([0,1],repeat=3):
  F=np.full((m,m),2,dtype=np.uint8)
  for (a,b),bit in zip([(0,1),(0,2),(1,2)],bits):
   F[np.ix_(f==a,f==b)]=bit;F[np.ix_(f==b,f==a)]=1-bit
  if np.all(((F==1).sum(1)+(F==2).sum(1))%2==0):out.append(F)
 assert len(out)==2 and {x.tobytes() for x in out}=={geometry(t,s).tobytes() for s in [1,-1]}
 return len(out)

def regular_count(t):
 # Independent labelled vertex elimination, only evaluated at t=1 and t=3.
 m=3*t;f=np.minimum(np.arange(m)%6,5-np.arange(m)%6);D=f[:,None]==f[None,:]
 @lru_cache(None)
 def rec(i,degrees):
  if i==m:return 1
  future=[j for j in range(i+1,m) if not D[i,j]];need=t-degrees[i]
  if not 0<=need<=len(future):return 0
  total=0
  for outgoing in combinations(future,need):
   out=set(outgoing);ds=list(degrees)
   for j in future:ds[j]+=int(j not in out)
   if any(ds[j]>t or ds[j]+sum(not D[j,k] for k in range(i+1,m) if k!=j)<t for j in range(i+1,m)):continue
   total+=rec(i+1,tuple(ds))
  return total
 return rec(0,(0,)*m)

def partition(t):
 # Z_t(t,...,t). Avoid an unrequested exponential computation at t>=7.
 if t>5:raise ValueError('Exact diagonal enumeration limited to t<=5.')
 pairs=[(i,j) for i in range(t) for j in range(i,t)];total=0
 for offset in range(0,1<<len(pairs),4096):
  ids=np.arange(offset,min(offset+4096,1<<len(pairs)),dtype=np.uint32);sums=np.zeros((len(ids),t),dtype=np.int16)
  for k,(i,j) in enumerate(pairs):
   z=2*((ids>>k)&1).astype(np.int16)-1;sums[:,i]+=z
   if i!=j:sums[:,j]+=z
  w=np.ones(len(ids),dtype=np.int64)
  for i in range(t):w*=np.array([comb(t,(t-int(s))//2) for s in sums[:,i]],dtype=np.int64)
  total+=int(w.sum())
 return total

def euler_figure(t,rng):
 m=3*t;f=np.minimum(np.arange(m)%6,5-np.arange(m)%6);adj=[set(j for j in range(m) if f[j]!=f[i]) for i in range(m)];stack=[0];tour=[]
 while stack:
  i=stack[-1]
  if adj[i]:
   j=int(rng.choice(sorted(adj[i])));adj[i].remove(j);adj[j].remove(i);stack.append(j)
  else:tour.append(stack.pop())
 F=np.full((m,m),2,dtype=np.uint8)
 for i,j in zip(tour[:-1],tour[1:]):F[i,j]=0;F[j,i]=1
 assert np.all((F==0).sum(1)==t) and np.all((F==1).sum(1)==t)
 return F

def main():
 rng=np.random.default_rng(6039);reports=[];saved=[];seen6=set();count=0
 for t in [1,3,5,7,9,11]:
  nc=block_candidates(t);sample_count=0;q=3*t*t
  for fi,sign in enumerate([1,-1]):
   F=geometry(t,sign);assert all(np.all((F==k).sum(1)==t) for k in [0,1,2])
   words=list(product([0,1],repeat=q-1)) if t==1 else [tuple(rng.integers(0,2,q-1).tolist()) for _ in range(8)]
   for eta,eps in product([1,-1],repeat=2):
    for word in words:
     bits=(0,)+word;L=source(F,bits,eta);G=assemble(L,eps);Q=verify(F,L,G,t,eps,eta);count+=1;sample_count+=1
     if t==1:seen6.add(canonical(G))
     p=(6*np.arange(t)[:,None]+np.array([0,2,1,4,3,5])).ravel();Lp=L[np.ix_(p,p)];Fp=geometry(t,-sign)
     Gp=assemble(Lp,eps);verify(Fp,Lp,Gp,t,eps,eta)
     pN=(6*np.arange(2*t)[:,None]+np.array([0,2,1,4,3,5])).ravel();assert np.array_equal(G[np.ix_(pN,pN)],Gp)
     if eta==eps==1 and len(saved)<12 and not any(x['t']==t and x['cross']==fi for x in saved):saved.append({'t':t,'n':6*t,'cross':fi,'bits':''.join(map(str,bits)),'labels':L.tolist(),'values':Q.tolist(),'unified_grid':G.tolist()})
  reports.append({'t':t,'n':6*t,'balanced_pairs_per_type':6*t*t,'constant_block_realizable_figures':nc,'free_bits_per_cross_group':q-1,'motif_count_two_crosses_exponent':q+2,'source_count_two_crosses_exponent':q+3,'checked_cases':sample_count})
 assert len(seen6)==32
 # Compare every checked order-18 gallery word to the generic construction.
 data_path=ROOT/'sources/gallery18-data.json'
 gallery=0
 if data_path.is_file():
  for z in json.loads(data_path.read_text())['records']:
   t=3;F=geometry(t,1 if z['cross']==1 else -1);word=z['word'];bits=[0]+[(word>>k)&1 for k in range(26)];L=source(F,bits,z['eta']);G=assemble(L,z['epsilon'])
   assert ''.join(map(str,L.ravel()))==z['source'] and ''.join(map(str,G.ravel()))==z['grid'];gallery+=1
  assert gallery==384
 Z={str(t):partition(t) for t in [1,3,5]};assert Z['1']==2 and Z['3']==992
 R={str(t):regular_count(t) for t in [1,3]};assert R=={'1':2,'3':17984}
 # Non-homogeneous regular figures also satisfy the constructive theorem.
 extras=set()
 for _ in range(24):
  F=euler_figure(3,rng);assert all(not np.array_equal(F,geometry(3,s)) for s in [1,-1]);extras.add(F.tobytes());bits=[0]+rng.integers(0,2,26).tolist()
  for eta,eps in product([1,-1],repeat=2):L=source(F,bits,eta);verify(F,L,assemble(L,eps),3,eps,eta)
 out={'scope':'n=6t with t odd, compatible local patterns, coloured diagonal reflection, periodic antipodal support; four explicit assembly sign groups','general_proof_is_in_note_not_inferred_from_tests':True,'orders_checked':reports,'source_and_four_quarter_checks':count,'cross_correspondence_checks':count,'order6_graphical_classes_exhaustively_checked':len(seen6),'order18_gallery_words_recovered':gallery,'regular_orientation_counts':R,'regular_Z_values':Z,'regular_order18_nonconstant_figures_tested':len(extras),'order18_all_regular_figures_assembly_classes':str(R['3']*2**28),'order30_full_fibre_one_cross_two_reflections':str(2**76*Z['5']**3),'all_checks_passed':True}
 (ROOT/'resultats.json').write_text(json.dumps(out,indent=2));(ROOT/'temoins.json').write_text(json.dumps(saved,separators=(',',':')));print(json.dumps(out,indent=2),flush=True)
if __name__=='__main__':main()
