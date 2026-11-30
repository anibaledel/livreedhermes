import audit297 as A
N=12
SIDE={'N':0,'E':1,'S':2,'W':3}
def support_from(reps,a):
    S=set()
    for c in reps:
        o=A.orbit(c,a); S|=o; S|={A.shift(x) for x in o}
    return frozenset(S)
def cube(reps,a):
    S=support_from(reps,a)
    assert len(S)==48,len(S)
    sources,special=A.reading_spec(S)
    assert sources is not None
    orbits=sorted({A.orbit(c,a) for c in A.CELLS if c not in S},key=min)
    seen=set();units=[]
    for o in orbits:
        if o in seen: continue
        p=frozenset(map(A.shift,o)); assert p!=o
        seen|={o,p}; units.append(o|p)
    units.sort(key=min)
    uid={c:i+1 for i,u in enumerate(units) for c in u}
    return S,sources,units,uid
def unit_of_triangle(cb,cell,side):
    S,sources,units,uid=cb
    j=4*(12*cell[0]+cell[1])+SIDE[side]
    cells=sources[j]
    us={uid[c] for c in cells}
    assert len(us)==1
    return us.pop()
def check(name,repsA,repsB,a,witnesses):
    A_=cube(repsA,a);B_=cube(repsB,a)
    print(name,'units',len(A_[2]),len(B_[2]),'unit sizes',sorted(len(u) for u in A_[2]),sorted(len(u) for u in B_[2]))
    par=list(range(len(A_[2])+len(B_[2])))
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    ok=True
    for (i,j,cell,side) in witnesses:
        ia=unit_of_triangle(A_,cell,side); ib=unit_of_triangle(B_,cell,side)
        good=(ia==i and ib==j)
        if not good: ok=False
        print('  witness',cell,side,'claimed',(i,j),'computed',(ia,ib),'OK' if good else 'MISMATCH')
        par[f(ia-1)]=f(len(A_[2])+ib-1)
    comps=len({f(x) for x in range(len(par))})
    print(name,'witnesses all match:',ok,'| components of the graph from witnesses:',comps)
W_B=[(1,3,(0,2),'N'),(2,4,(0,3),'N'),(3,5,(0,4),'N'),(5,6,(1,2),'N'),(7,7,(2,2),'N'),(4,1,(0,0),'N'),(1,2,(0,1),'N'),(4,2,(0,1),'S'),(4,6,(1,1),'E'),(6,4,(1,3),'N'),(6,6,(1,3),'S'),(6,5,(1,4),'S'),(6,7,(2,3),'N')]
W_C=[(1,1,(0,1),'N'),(3,4,(0,5),'N'),(4,5,(1,2),'N'),(5,6,(1,3),'N'),(6,7,(1,4),'N'),(8,8,(2,3),'N'),(4,2,(0,2),'N'),(2,2,(0,2),'E'),(1,2,(0,2),'W'),(2,6,(0,3),'N'),(2,3,(0,3),'E'),(6,3,(0,4),'N'),(3,3,(0,4),'E'),(7,5,(2,2),'N'),(7,8,(2,2),'E')]
B1=[(0,0),(0,1),(0,5),(1,4),(2,3)];B5=[(0,5),(1,1),(1,3),(1,4),(2,3)]
C1=[(0,0),(0,2),(0,4),(0,6),(1,1),(1,5),(2,4),(3,3)];C6=[(0,0),(0,3),(0,6),(1,1),(1,5),(2,2),(2,4),(3,3)]
check('B1-B5',B1,B5,11,W_B)
check('C1-C6',C1,C6,0,W_C)
