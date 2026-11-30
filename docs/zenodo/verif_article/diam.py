import audit297 as A, sys, collections
a=int(sys.argv[1])
perfect,allr=A.audit(a)
common=set.intersection(*[set(p[2]) for p in perfect])
N=12
cellsV=collections.defaultdict(set)   # cell -> set of statuses across cubes
res=[]
for rd in sorted(common):
    status={}
    for chosen,support,readings,active in perfect:
        m=readings.index(rd)
        V=set();M=set()
        for i,(o,p) in enumerate(active):
            if (m>>i)&1: v,mm=o,p     # flipped: violet = unit[0]
            else: v,mm=p,o
            V|=set(v);M|=set(mm)
        for c in A.CELLS:
            st='O' if c in support else ('V' if c in V else 'M')
            status.setdefault(c,set()).add(st)
    conflict=[c for c,s in status.items() if 'V' in s and 'M' in s]
    print('COMMON READING weight',rd.bit_count(),'cells with V in one cube and M in another:',len(conflict))
    # print the region: V if only V/O ; M if only M/O ; ? conflict ; O if always O
    for r in range(N):
        print(''.join('?' if (r,c) in conflict else ('V' if 'V' in status[(r,c)] else ('M' if 'M' in status[(r,c)] else 'O')) for c in range(N)))
    print()
