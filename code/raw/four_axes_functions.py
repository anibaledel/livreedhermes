# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Anibal Edelberto Amiot
# Date des travaux : 4 décembre 2026
from pathlib import Path
import itertools,json,time,hashlib,collections
import numpy as np
ROOT=Path(__file__).resolve().parent;INPUT=ROOT/'data'
def generate(a):
 # Build mirror orbits by explicit closure, independently of enum4.py's union-find.
 unseen=set(itertools.product(range(12),repeat=2));orbits=[];owner={}
 fs=[lambda r,c:((a-r)%12,c),lambda r,c:(r,(a-c)%12),lambda r,c:(c,r),lambda r,c:((a-c)%12,(a-r)%12)]
 while unseen:
  todo=[min(unseen)];o=set()
  while todo:
   p=todo.pop()
   if p in o:continue
   o.add(p);todo.extend(f(*p) for f in fs)
  unseen-=o;i=len(orbits);orbits.append(sorted(o))
  for p in o:owner[p]=i
 shifts=[owner[((o[0][0]+6)%12,(o[0][1]+6)%12)] for o in orbits];paired=[];forced=[];seen=set()
 for i,j in enumerate(shifts):
  if i in seen:continue
  seen|={i,j}
  if i==j:forced.append(i)
  else:paired.append((i,j))
 basefixed=sum(len(orbits[i]) for i in forced);target=48-basefixed;fields=[]
 for mask in itertools.product([0,1],repeat=len(paired)):
  if sum(2*len(orbits[i])*v for (i,j),v in zip(paired,mask))!=target:continue
  mobile=[k for k,v in enumerate(mask) if not v]
  for orientation in itertools.product([0,1],repeat=len(mobile)):
   cols=np.full(len(orbits),2,np.uint8)
   for k,b in zip(mobile,orientation):i,j=paired[k];cols[i]=b;cols[j]=1-b
   g=np.empty((12,12),np.uint8)
   for o,col in zip(orbits,cols):
    for r,c in o:g[r,c]=col
   fields.append(g)
 base=np.array(fields);allg=np.concatenate([base,np.array([0,2,1],np.uint8)[base],np.array([2,1,0],np.uint8)[base]])
 return allg
def binary(a):
 # a: batch,row,col ; no call/import to original JavaScript implementation.
 O=a==2;v=np.stack([np.roll(a,1,1),np.roll(a,-1,2),np.roll(a,-1,1),np.roll(a,1,2)],axis=-1)
 t=np.where(v==2,-1,1-v.astype(np.int8));left=np.roll(t,1,-1);right=np.roll(t,-1,-1);missing=t<0;unique=(left>=0)^(right>=0)
 tri=np.where(missing,np.where(left>=0,left,right),t);bad=(missing&~unique).any(-1);allO=missing.all(-1)
 diags=np.stack([np.roll(a,(1,1),(1,2)),np.roll(a,(1,-1),(1,2)),np.roll(a,(-1,1),(1,2)),np.roll(a,(-1,-1),(1,2))],-1)
 hasV=(diags==0).any(-1);hasM=(diags==1).any(-1);good8=hasV^hasM
 tri=np.where(allO[...,None],hasV[...,None].astype(np.int8),tri);bad=np.where(allO,~good8,bad)
 tri=np.where(O[...,None],tri,(1-a.astype(np.int8))[...,None]);defined=~(O&bad).any((1,2))
 balance=tri.sum((1,2,3))==288;inverse=(tri+np.roll(tri,(6,6),(1,2))==1).all((1,2,3));return defined&balance&inverse,defined,tri
