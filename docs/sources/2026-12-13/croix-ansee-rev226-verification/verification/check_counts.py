# Independent supplementary check, revision 225. Code: AGPL-3.0-only.
import numpy as np,itertools,math
for t in [1,3,5]:
 z=0;e=list(itertools.combinations(range(t),2))
 for b in range(1<<len(e)):
  deg=[0]*t
  for j,(u,v) in enumerate(e):
   if b>>j&1:deg[u]+=1;deg[v]+=1
  z+=math.prod(math.comb(t+1,k+1) for k in deg)
 assert z=={1:2,3:992,5:980967552}[t]
 print('Z',t,z)
print('fibre18',2**27*992**3)
t=3;n=9;edges=[(u,v) for u in range(n) for v in range(u+1,n) if u//t!=v//t];adj=[[] for _ in range(n)]
for j,(u,v) in enumerate(edges):adj[u].append((v,j));adj[v].append((u,j))
order=[0];parents={0:None};tree=[]
for u in order:
 for v,j in adj[u]:
  if v not in parents:parents[v]=(u,j);tree.append(j);order.append(v)
free=[j for j in range(len(edges)) if j not in tree];ids=np.arange(1<<len(free),dtype=np.uint32);bits=np.zeros((len(ids),len(edges)),dtype=np.uint8)
for k,j in enumerate(free):bits[:,j]=(ids>>k)&1
par=np.zeros((len(ids),n),np.uint8)
for j,(u,v) in enumerate(edges):
 if j in free:par[:,u]^=bits[:,j];par[:,v]^=1-bits[:,j]
for v in order[:0:-1]:
 u,j=parents[v];need=1^par[:,v];bits[:,j]=need if edges[j][0]==v else 1-need;par[:,u]^=1-need;par[:,v]^=need
assert (par==1).all()
deg=np.zeros((len(ids),n),np.uint8)
for j,(u,v) in enumerate(edges):deg[:,u]+=bits[:,j];deg[:,v]+=1-bits[:,j]
print('figures',len(ids),'regular',int((deg==3).all(1).sum()),'ordered_profiles',len(np.unique(deg,axis=0)))
profiles=np.unique(deg,axis=0);zs={}
for ks in itertools.product([1,3,5],repeat=3):
 total=0
 for b in range(64):
  S=np.ones((3,3),int);pairs=[(i,j) for i in range(3) for j in range(i,3)]
  for l,(i,j) in enumerate(pairs):S[i,j]=S[j,i]=1 if b>>l&1 else -1
  ss=S.sum(1);term=1
  for k,s in zip(ks,ss):
   lo=(k-int(s))//2;term*=math.comb(k,lo) if 0<=lo<=k else 0
  total+=term
 zs[ks]=total
fibres={2**27*math.prod(zs[tuple(int(x) for x in row[a:a+3])] for a in [0,3,6]) for row in profiles}
print('distinct fibre sizes',len(fibres))
