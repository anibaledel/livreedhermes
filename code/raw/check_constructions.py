# SPDX-License-Identifier: AGPL-3.0-only
# Independent finite tests of the stated subfamilies; not proofs at all orders.
from pathlib import Path
import runpy,itertools,json
import numpy as np
root=Path(__file__).resolve().parents[1];d=runpy.run_path(str(Path(__file__).with_name('check_dictionary.py')));seeds=np.array(d['seeds'],dtype=np.int8);K=np.array([1,0,2,3],np.int8);X=np.array([1,0,3,2],np.int8)
def validate(A):
 if A.ndim==2:A=A[None,:,:]
 b,n,_=A.shape;rr,cc=np.indices((n,n));B=n*rr+cc+1;V=n*rr+n-cc;C=n*n+1;M=n*C//2
 Q=np.where(A==0,B,np.where(A==1,C-B,np.where(A==2,V,C-V)))
 assert (np.sort(Q.reshape(b,-1),axis=1)==np.arange(1,n*n+1)).all()
 assert (Q.sum(1)==M).all() and (Q.sum(2)==M).all()
 assert (np.trace(Q,axis1=1,axis2=2)==M).all() and (np.trace(Q[:,:,::-1],axis1=1,axis2=2)==M).all()
 assert all(((A==k).sum((1,2))==[n*n//6,n*n//6,n*n//3,n*n//3][k]).all() for k in range(4))
 return Q
pr=(seeds.transpose(0,2,1)==K[seeds]).all((1,2));sec=(seeds[:,::-1,::-1].transpose(0,2,1)==K[seeds]).all((1,2));assert (pr^sec).all() and pr.sum()==128
can=lambda A:tuple(int(v) for v in A.ravel())
seedset={can(a) for a in seeds}
def canon(A,complement=False):
 ims=[A,A[::-1,:],A[:,::-1],A[::-1,::-1]]
 if complement:ims+=[X[x] for x in ims]
 return min(can(x) for x in ims)
assert all(can(a) in seedset for S in seeds for a in [S[::-1,:],S[:,::-1],X[S]])
assert len({canon(S) for S in seeds})==64 and len({canon(S,True) for S in seeds})==32
support6=np.equal.outer(np.minimum(np.arange(6)%6,5-np.arange(6)%6),np.minimum(np.arange(6)%6,5-np.arange(6)%6))
uniform=np.array([len(np.unique(S[support6]))==1 for S in seeds]);assert uniform.sum()==64
assert len({canon(S) for S in seeds[uniform]})==16 and len({canon(S,True) for S in seeds[uniform]})==8
transports={}
for t in [1,3,5,7,9,11]:
 n=6*t;r=np.arange(n);f=np.minimum(r%6,5-r%6);g=np.where(r<3*t,f,5-f);A=seeds[:,g[:,None],g[None,:]]
 validate(A);assert len({can(S) for S in A})==256
 assert ((A.transpose(0,2,1)==K[A]).all((1,2))==pr).all()
 assert ((A[:,::-1,::-1].transpose(0,2,1)==K[A]).all((1,2))==sec).all()
 transports[str(n)]=256
# t=3 mirror family, q=2: h00=0, other three folded bits free.
mirrors=[]
for bb in itertools.product([0,1],repeat=3):
 H=np.array([[0,bb[0]],[bb[1],bb[2]]])[np.minimum(np.arange(3),2-np.arange(3))[:,None],np.minimum(np.arange(3),2-np.arange(3))[None,:]]
 A=np.empty((256,18,18),np.int8)
 for a,b in itertools.product(range(3),repeat=2):A[:,6*a:6*a+6,6*b:6*b+6]=seeds[:,::(-1 if H[b,a] else 1),::(-1 if H[a,b] else 1)]
 validate(A);assert ((A.transpose(0,2,1)==K[A]).all((1,2))==pr).all();assert ((A[:,::-1,::-1].transpose(0,2,1)==K[A]).all((1,2))==sec).all();mirrors.extend(can(S) for S in A)
assert len(set(mirrors))==2048
# All two-seed mixtures, in chunks of 256, with T in the first block and A at centre.
allhash=set();common=0;covered=0;f=np.minimum(np.arange(18)%6,5-np.arange(18)%6);support18=f[:,None]==f[None,:]
for j,T in enumerate(seeds):
 A=np.empty((256,18,18),np.int8);U=T[::-1,::-1]
 for a,b in itertools.product(range(3),repeat=2):A[:,6*a:6*a+6,6*b:6*b+6]=seeds if (a,b)==(1,1) else (T if a%2==b%2 else U)
 validate(A);pp=(A.transpose(0,2,1)==K[A]).all((1,2));ss=(A[:,::-1,::-1].transpose(0,2,1)==K[A]).all((1,2));common+=int((pp|ss).sum());cc=(A[:,support18]==A[:,support18][:,0,None]).all(1);covered+=int(((pp|ss)&cc).sum())
 assert np.array_equal(pp,pr&pr[j]) and np.array_equal(ss,sec&sec[j]);allhash.update(S.tobytes() for S in A)
assert len(allhash)==65536 and common==32768 and covered==1024
report={'seed_mirror_classes':64,'seed_mirror_complement_classes':32,'uniform_covering_seeds':64,'uniform_covering_mirror_classes':16,'uniform_covering_mirror_complement_classes':8,'canonical_transports':transports,'synchronised_mirror_sources_order18':2048,'two_seed_sources_order18':65536,'two_seed_common_reflection':common,'two_seed_common_reflection_and_uniform_covering':covered,'scope':'finite construction checks at stated orders; no general proof replaced'}
(root/'reports/constructions-results.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
