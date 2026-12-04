# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Anibal Edelberto Amiot
# Date des travaux : 3 décembre 2026
# Auteur : Anibal Edelberto Amiot — 3 déc. 2026 — Licence : AGPL-3.0-only.
# Écrit à la demande de l'auteur ; l'IA n'est ni auteur ni co-auteur.
"""Independent audit of the statements selected for revision 221.

Uses NumPy and the supplied reference labels only, not the old constructors.
Run from this directory: python check_sources.py --reference PATH
An exhaustive run checks one numerical witness per periodic figure at n=18;
it does not enumerate every colouring in those figures' fibres.
"""
import argparse
import itertools as it
import json
from pathlib import Path
from math import comb
import numpy as np

SWAP=np.array([1,0,2,3],dtype=np.uint8)

def check(L):
    if L.ndim==2: L=L[None]
    b,n,_=L.shape
    r,c=np.indices((n,n)); C=n*n+1; M=n*C//2
    direct=n*r+c+1; vert=n*r+n-c
    Q=np.take_along_axis(np.stack([direct,C-direct,vert,C-vert])[None],L[:,None],1)[:,0]
    assert np.all(np.sort(Q.reshape(b,-1),axis=1)==np.arange(1,C))
    assert np.all(Q.sum(1)==M) and np.all(Q.sum(2)==M)
    assert np.all(Q.diagonal(axis1=1,axis2=2).sum(1)==M)
    assert np.all(Q[:,:,::-1].diagonal(axis1=1,axis2=2).sum(1)==M)
    expected=np.array([n*n//6,n*n//6,n*n//3,n*n//3])
    assert np.all(np.stack([(L==k).sum((1,2)) for k in range(4)],axis=1)==expected)
    assert np.all(np.stack([(Q+T==C).sum((1,2))//2 for T in [Q[:,:,::-1],Q[:,::-1,:],Q[:,::-1,::-1]]],axis=1)==n*n//6)
    assert np.all(L.transpose(0,2,1)==SWAP[L]) or np.all(L[:,::-1,:].transpose(0,2,1)==SWAP[L[:,::-1,:]])
    return Q

def seeds(reference):
    n=6; F=np.array([[2,0,1],[1,2,0],[0,1,2]],dtype=np.uint8)
    out=[]
    for F0 in [F,F.T]:
      vs=list(zip(*np.where(F0==1)))
      for diag in it.product([2,3],repeat=3):
       for bits in it.product([0,1],repeat=3):
        L=np.empty((6,6),dtype=np.uint8)
        for i,z in enumerate(diag): L[np.ix_([i,5-i],[i,5-i])]=z
        for (i,j),bit in zip(vs,bits):
         # Vertical epsilon must cancel the constant diagonal epsilon.
         choices=([ [1,1],[3,3] ],[ [3,3],[1,1] ]) if diag[i]==2 else ([ [0,0],[2,2] ],[ [2,2],[0,0] ])
         A=np.array(choices[bit],dtype=np.uint8)
         L[np.ix_([i,5-i],[j,5-j])]=A
         L[np.ix_([j,5-j],[i,5-i])]=SWAP[A.T]
        out.extend([L.copy(),L[::-1].copy()])
    Ls=np.array(out); check(Ls[:128:2]); check(Ls[1:128:2]); check(Ls[128::2]); check(Ls[129::2])
    refs=[]
    for obj in json.loads(Path(reference).read_text())['forms']:
      A=np.full((6,6),255,dtype=np.uint8)
      for k,key in enumerate(['bleu_positions','rouge_positions','vert_positions','jaune_positions']):
       for r,c in obj[key]: A[r,c]=k
      assert np.all(A<4); refs.append(A.tobytes())
    assert len(set(refs))==len(set(A.tobytes() for A in Ls))==256
    assert set(refs)==set(A.tobytes() for A in Ls)
    def orbit(A,complement=False):
      vals=[A,A[::-1],A[:,::-1],A[::-1,::-1]]
      if complement: vals += [np.array([1,0,3,2],dtype=np.uint8)[x] for x in vals]
      return min(x.tobytes() for x in vals)
    assert len({orbit(A) for A in Ls})==64
    assert len({orbit(A,True) for A in Ls})==32
    mono=[A for A in Ls if len({int(A[i,i]) for i in range(6)})==1]
    assert len(mono)==64
    assert len({orbit(A) for A in mono})==16
    for t in [1,3,5,7,9,11]:
      n=6*t; f=np.minimum(np.arange(n)%6,5-np.arange(n)%6)
      g=np.where(np.arange(n)<n//2,f,5-f)
      for A in Ls:
       B=A[np.ix_(g,g)]
       check(B)
      assert len({A[np.ix_(g,g)].tobytes() for A in Ls})==256
    return Ls

def exhaustive18():
    m=9;n=18;f=np.minimum(np.arange(m)%6,5-np.arange(m)%6)
    edges=[(i,j) for i in range(m) for j in range(i+1,m) if f[i]!=f[j]]
    # Breadth-first tree, independent free edges, then leaf elimination.
    seen={0}; tree=[]
    while len(seen)<m:
      for e,(i,j) in enumerate(edges):
       if (i in seen)!=(j in seen):
        parent,child=(i,j) if i in seen else (j,i)
        seen.add(child);tree.append((e,parent,child)); break
    free=[e for e in range(len(edges)) if e not in {x[0] for x in tree}]
    assert len(free)==19
    regular=0;profiles=set(); fibre_sizes=set(); count=0; first=None
    # 64 symmetric sign matrices for each of the three diagonal blocks.
    upper=list(zip(*np.triu_indices(3)))
    signs=[]
    for bits in it.product([-1,1],repeat=6):
      A=np.empty((3,3),dtype=int)
      for (i,j),v in zip(upper,bits): A[i,j]=A[j,i]=v
      signs.append(A.sum(1))
    def Z(k):
      return sum(np.prod([comb(int(ki),(int(ki)-int(si))//2) if 0<=(int(ki)-int(si))//2<=ki else 0 for ki,si in zip(k,s)],dtype=object) for s in signs)
    zcache={k:int(Z(k)) for k in it.product([1,3,5],repeat=3)}
    for off in range(0,1<<19,1024):
      ids=np.arange(off,off+1024,dtype=np.uint32); b=len(ids)
      x=np.zeros((b,27),dtype=np.uint8); parity=np.zeros((b,m),dtype=np.uint8)
      for q,e in enumerate(free):
       i,j=edges[e]; x[:,e]=(ids>>q)&1
       parity[:,i]^=x[:,e]; parity[:,j]^=1-x[:,e]
      for e,p,c in tree[::-1]:
       i,j=edges[e]; required=1^parity[:,c]
       x[:,e]=required if c==i else 1-required
       parity[:,i]^=x[:,e];parity[:,j]^=1-x[:,e]
      assert np.all(parity==1)
      F=np.full((b,m,m),2,dtype=np.uint8)
      for e,(i,j) in enumerate(edges): F[:,i,j]=1-x[:,e]; F[:,j,i]=x[:,e]
      kv=(F==1).sum(2);kh=(F==0).sum(2)
      assert np.all(kv%2==1) and np.all(kh%2==1)
      regular+=int(np.all(kv==3,axis=1).sum())
      profiles.update(map(tuple,kv.tolist()))
      for ks in np.unique(kv,axis=0):
       fibre_sizes.add(2**27*np.prod([zcache[tuple(ks[f==a])] for a in range(3)],dtype=object))
      # Symmetric diagonal epsilon matrix with row sum +1, t=3.
      L=np.empty((b,n,n),dtype=np.uint8)
      for i in range(m):
       peers=np.flatnonzero(f==f[i]); pi=int(np.flatnonzero(peers==i)[0])
       for j in peers:
        pj=int(np.flatnonzero(peers==j)[0]); val=3 if pi==pj else 2
        L[:,i,j]=L[:,i,n-1-j]=L[:,n-1-i,j]=L[:,n-1-i,n-1-j]=val
      # Above epsilon row sum is +1, so vertical epsilon signs sum -1.
      before=np.zeros((b,m),dtype=int)
      for j in range(m):
       for i in range(m):
        mask=F[:,i,j]==1
        sig=np.where(before[:,i]<(kv[:,i]-1)//2,1,-1)
        before[:,i]+=mask
        # Epsilon vertical equals sig: choose (B,B,V,V) for +.
        top=np.where(sig==1,0,1).astype(np.uint8);bot=np.where(sig==1,2,3).astype(np.uint8)
        for rr,cc,v in [(i,j,top),(i,n-1-j,top),(n-1-i,j,bot),(n-1-i,n-1-j,bot)]:
         L[mask,rr,cc]=v[mask];L[mask,cc,rr]=SWAP[v[mask]]
      Q=check(L)
      # Check specified figure, beyond its global three counts.
      actual=np.where(Q[:,:m,:m]+Q[:,:m,::-1][:,:,:m]==325,0,np.where(Q[:,:m,:m]+Q[:,::-1,:m][:,:m,:]==325,1,2))
      assert np.array_equal(actual,F)
      if first is None:
       non=np.flatnonzero(np.any(kv!=3,axis=1))[0]
       first={'labels':L[non].tolist(),'figure':F[non].tolist(),'vertical_degrees':kv[non].tolist()}
      count+=b
    assert count==524288 and regular==17984 and len(profiles)==2653 and len(fibre_sizes)==23
    assert zcache[(3,3,3)]==992
    return dict(figures=count,witnesses_checked=count,regular_figures=regular,degree_profiles=len(profiles),fibre_sizes=len(fibre_sizes),Z3=992,nonregular_witness=first)

def local_checks():
    # The four available values are distinct; all 24 permutations are admissible readings.
    for n in [6,8,10,18]:
      m=n//2
      for r in range(m):
       for c in range(m):
        x=n*r+c+1;y=x+n-1-2*c;z=x+n*(n-1-2*r);w=n*n+1-x
        assert len({x,y,z,w})==4
        hist=[0,0,0]
        for p in it.permutations([x,y,z,w]):
         typ=0 if p[0]+p[1]==n*n+1 else 1 if p[0]+p[2]==n*n+1 else 2
         hist[typ]+=1
        assert hist==[8,8,8]
    return {'permutations_per_orbit':24,'per_type':8,'orders':[6,8,10,18]}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--reference',required=True);args=p.parse_args()
    result={'scope':'independent finite checks, not a substitute for general proofs','local':local_checks()}
    S=seeds(args.reference);result['seeds']={'exact_reference_match':256,'mirror_classes':64,'mirror_complement_classes':32,'monochrome_support_sources':64,'transport_orders_checked':[6,18,30,42,54,66]}
    result['order18']=exhaustive18()
    Path(__file__).with_name('audit-results.json').write_text(json.dumps(result,indent=2))
    print(json.dumps({k:v if k!='order18' else {kk:vv for kk,vv in v.items() if kk!='nonregular_witness'} for k,v in result.items()},indent=2))
