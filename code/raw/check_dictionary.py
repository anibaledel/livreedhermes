# Independent supplementary check, revision 225. Code: AGPL-3.0-only.
import itertools,numpy as np,json
from pathlib import Path
K=np.array([1,0,2,3]) # B R V J
words={0:[(0,3,0,3),(3,0,3,0),(1,2,1,2),(2,1,2,1)],1:[(0,0,2,2),(2,2,0,0),(1,1,3,3),(3,3,1,1)]}
def fill(L,r,c,w):
 n=len(L)
 for (i,j),v in zip([(r,c),(r,n-1-c),(n-1-r,c),(n-1-r,n-1-c)],w):L[i,j]=v
seeds=[]
for cross in [0,1]:
 typ=lambda a,b: 2 if a==b else (0 if (b-a)%3==(1 if cross==0 else 2) else 1)
 vs=[(r,c) for r in range(3) for c in range(3) if typ(r,c)==1]
 for db in itertools.product([2,3],repeat=3):
  for choices in itertools.product(range(4),repeat=3):
   L=np.full((6,6),-1)
   for r in range(3):fill(L,r,r,[db[r]]*4)
   for (r,c),b in zip(vs,choices):
    w=words[1][b];fill(L,r,c,w);fill(L,c,r,K[np.array(w).reshape(2,2).T.flatten()])
   eps=np.array([1,-1,1,-1])[L]
   if (eps.sum(1)==0).all():seeds.extend([L,L[:,::-1]])
assert len(seeds)==256 and len({tuple(L.flatten()) for L in seeds})==256
for L in seeds:
 rr,cc=np.indices((6,6));B=6*rr+cc+1;VV=6*rr+6-cc
 vals=np.stack([B,37-B,VV,37-VV],axis=2);Q=np.take_along_axis(vals,L[:,:,None],axis=2)[:,:,0]
 assert np.array_equal(np.sort(Q,axis=None),np.arange(1,37))
 assert (Q.sum(0)==111).all() and (Q.sum(1)==111).all()
 assert np.trace(Q)==111 and np.trace(Q[:,::-1])==111
D={tuple(L[r:r+3,c:c+3].flatten()) for L in seeds for r in [0,3] for c in [0,3]};print('seeds',len(seeds),'D',len(D))
data_dir=Path(__file__).resolve().parents[1]/'data'
data_dir.mkdir(exist_ok=True)
records=[]
for seed_id,L in enumerate(seeds):
 rr,cc=np.indices((6,6));B=6*rr+cc+1;VV=6*rr+6-cc
 vals=np.stack([B,37-B,VV,37-VV],axis=2);Q=np.take_along_axis(vals,L[:,:,None],axis=2)[:,:,0]
 records.append(dict(generated_id=seed_id,labels=L.tolist(),values=Q.tolist()))
(data_dir/'reconstructed-order6-sources.json').write_text(json.dumps({'label_codes':{'B':0,'R':1,'V':2,'J':3},'id_convention':'Generated enumeration IDs; not historical catalogue identifiers','sources':records},indent=2))
(data_dir/'dictionary-496.json').write_text(json.dumps({'label_codes':{'B':0,'R':1,'V':2,'J':3},'tiles':[np.array(x).reshape(3,3).tolist() for x in sorted(D)]},indent=2))
# Test all folding-direction pairs using distinct quotient blocks at t=5.
results=[]
for cross in [0,1]:
 for da,db in itertools.product([0,1],repeat=2):
  # pairs of block indices of required parity, distinct, for t=5 (m=15)
  p=da;q=2+db;n=30;m=15
  f=lambda i:min(i%6,5-i%6)
  typ=lambda a,b:2 if a==b else (0 if (b-a)%3==(1 if cross==0 else 2) else 1)
  ok=[]
  for x in itertools.product([0,1],repeat=3):
   for y in itertools.product([0,1],repeat=3):
    L=np.full((n,n),-1)
    for a,b,trip in [(p,q,x),(q,p,y)]:
     for j in range(3):
      r=3*a+j;c=next(3*b+k for k in range(3) if typ(f(r),f(3*b+k))==1)
      w=[(0,0,2,2),(2,2,0,0)][trip[j]];fill(L,r,c,w);fill(L,c,r,K[np.array(w).reshape(2,2).T.flatten()])
    # antipodal same-class cells within both 3x3 quotient blocks
    for a,b in [(p,q),(q,p)]:
     for j,k in itertools.product(range(3),repeat=2):
      if f(3*a+j)==f(3*b+k):fill(L,3*a+j,3*b+k,[3]*4)
    # check eight 3x3 full-grid tiles corresponding to these two quotient blocks
    valid=True
    for a,b in [(p,q),(q,p)]:
     for r in [3*a,n-3*a-3]:
      for c in [3*b,n-3*b-3]:
       if tuple(L[r:r+3,c:c+3].flatten()) not in D:valid=False
    rho=list(range(3)) if da==db else [2,1,0]
    pred=any(all(y[j]==(x[rho[j]]^z) for j in range(3)) for z in [0,1])
    if valid!=pred:raise AssertionError((cross,da,db,x,y,valid,pred))
    if valid:ok.append([list(x),list(y)])
  results.append(dict(cross=cross,directions=[da,db],accepted=len(ok),pairs=ok))
print('all8cases',[(r['cross'],r['directions'],r['accepted']) for r in results]);open(Path(__file__).with_name('dictionary-results.json'),'w').write(json.dumps(results,indent=2))
