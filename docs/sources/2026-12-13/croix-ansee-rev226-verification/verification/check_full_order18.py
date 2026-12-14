# SPDX-License-Identifier: AGPL-3.0-only
# Additional independent audit, 11 December 2026. Anibal Edelberto Amiot.
from pathlib import Path
import runpy,json,time,hashlib
import numpy as np
start=time.monotonic();root=Path(__file__).resolve().parents[1]
state=runpy.run_path(str(Path(__file__).with_name('check_counts.py')))
bits=state['bits'];edges=state['edges'];degree=state['deg'];profiles=state['profiles'];fibres=state['fibres']
assert len(bits)==524288 and int((degree==3).all(1).sum())==17984 and len(profiles)==2653 and len(fibres)==23
n=18;m=9;t=3;C=325;M=2925
f=lambda i:min(i%6,5-i%6)
groups=[[r for r in range(m) if f(r)==a] for a in range(3)];vertex=[r for group in groups for r in group];inverse=np.argsort(vertex)
rr,cc=np.indices((n,n));B=n*rr+cc+1;VV=n*rr+n-cc;K=np.array([1,0,2,3],np.int8)
samples={};digest=hashlib.sha256()
for lo in range(0,len(bits),1024):
 bb=bits[lo:lo+1024];bs=len(bb);F=np.full((bs,m,m),2,np.int8)
 for j,(u,v) in enumerate(edges):
  r,c=vertex[u],vertex[v];F[:,r,c]=np.where(bb[:,j]==1,1,0);F[:,c,r]=1-F[:,r,c]
 L=np.full((bs,n,n),-1,np.int8)
 def put(mask,r,c,word):
  for (i,j),value in zip([(r,c),(r,n-1-c),(n-1-r,c),(n-1-r,n-1-c)],word):L[mask,i,j]=value
 for group in groups:
  for i,r in enumerate(group):
   for j,c in enumerate(group):put(slice(None),r,c,[2 if i==j else 3]*4)
 for r in range(m):
  count=(F[:,r,:]==1).sum(1);assert np.array_equal(count,degree[lo:lo+bs,inverse[r]])
  rank=np.zeros(bs,int)
  for c in range(m):
   mask=F[:,r,c]==1
   plus=mask&(rank<(count-1)//2);minus=mask&~plus
   for selected,word in [(plus,[3,3,1,1]),(minus,[0,0,2,2])]:
    if selected.any():
     put(selected,r,c,word);put(selected,c,r,K[np.array(word).reshape(2,2).T.flatten()])
   rank+=mask
 assert (L>=0).all() and np.array_equal(L.transpose(0,2,1),K[L])
 Q=np.where(L==0,B,np.where(L==1,C-B,np.where(L==2,VV,C-VV))).astype(np.int16)
 assert (np.sort(Q.reshape(bs,-1),axis=1)==np.arange(1,n*n+1)).all()
 assert (Q.sum(1)==M).all() and (Q.sum(2)==M).all()
 assert (np.trace(Q,axis1=1,axis2=2)==M).all() and (np.trace(Q[:,:,::-1],axis1=1,axis2=2)==M).all()
 assert all(((L==a).sum((1,2))==[54,54,108,108][a]).all() for a in range(4))
 tl=Q[:,:m,:m];tr=Q[:,:m,::-1][:,:,:m];bl=Q[:,::-1,:m][:,:m,:];br=Q[:,::-1,::-1][:,:m,:m]
 assert np.where(F==0,tl+tr,np.where(F==1,tl+bl,tl+br)).min()==C
 assert np.where(F==0,tl+tr,np.where(F==1,tl+bl,tl+br)).max()==C
 assert all(((F==a).sum((1,2))*2==54).all() for a in range(3))
 digest.update(Q.astype('<i2').tobytes())
 regular=(F==1).sum(2)==3
 for label,mask in [('regular',regular.all(1)),('nonregular',~regular.all(1))]:
  if label not in samples and mask.any():
   k=int(np.flatnonzero(mask)[0]);samples[label]={'generated_orientation_id':lo+k,'quotient_pairing_types':F[k].tolist(),'type_codes':{'h':0,'v':1,'d':2},'labels':L[k].tolist(),'values':Q[k].tolist(),'label_codes':{'B':0,'R':1,'V':2,'J':3}}
 if lo and lo%131072==0:print('Numerical witnesses checked:',lo,flush=True)
(root/'data/order18-witnesses.json').write_text(json.dumps(samples,indent=2))
report={'figures':len(bits),'numerical_witnesses_checked':len(bits),'regular_figures':17984,'ordered_degree_profiles':len(profiles),'distinct_fibre_sizes':len(fibres),'checks':['normality','all row sums','all column sums','both diagonals','label reflection','four colour totals','prescribed complementary pairings','H=V=D'],'witness_stream_sha256':digest.hexdigest(),'seconds':round(time.monotonic()-start,3),'scope':'one constructed colouring per figure, fixed principal reflection; not exhaustive in colourings'}
(root/'reports/full-order18-results.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
