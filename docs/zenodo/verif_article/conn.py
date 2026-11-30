import audit297 as A, sys, pickle, itertools
a=int(sys.argv[1])
perfect,allr=A.audit(a)
cubes=[]
for chosen,support,readings,active in perfect:
    U=len(active)
    base=readings[0]
    masks=[readings[1<<i]^base for i in range(U)]
    cubes.append(dict(U=U,masks=masks,support=sorted(support),active=[(sorted(o),sorted(p)) for o,p in active],base=base))
pickle.dump(cubes,open(f'conn{a}.pkl','wb'))
def connected(c1,c2):
    # units of c1: 0..U1-1 ; c2: U1..U1+U2-1
    n=c1['U']+c2['U']; par=list(range(n))
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    lab1={};lab2={}
    for i,m in enumerate(c1['masks']):
        for t in range(576):
            if m>>t&1: lab1[t]=i
    for j,m in enumerate(c2['masks']):
        for t in range(576):
            if m>>t&1: lab2[t]=j
    assert len(lab1)==576 and len(lab2)==576
    for t in range(576):
        x,y=f(lab1[t]),f(c1['U']+lab2[t])
        if x!=y: par[x]=y
    return len({f(i) for i in range(n)})
res={}
for i,j in itertools.combinations(range(len(cubes)),2):
    res[i,j]=connected(cubes[i],cubes[j])
conn=[k for k,v in res.items() if v==1]
print('PLACEMENT',a,'cubes',len(cubes),'pairs',len(res),'connected pairs',len(conn))
print('connected list',conn[:40])
print('U',[c['U'] for c in cubes])
