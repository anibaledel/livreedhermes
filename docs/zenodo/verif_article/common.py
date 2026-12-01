import audit297 as A, pickle, sys
a=int(sys.argv[1])
perfect,allr=A.audit(a)
sets=[set(p[2]) for p in perfect]
common=set.intersection(*sets)
pickle.dump((sorted(common),[ (sorted(p[1]),) for p in perfect]),open(f'common{a}.pkl','wb'))
print('COMMON',a,len(common))
for r in sorted(common):
    # 144 cells x 4 bits (N,E,S,W) ; bit j=4*cellindex+side
    print('reading weight',r.bit_count())
    for row in range(12):
        print(' '.join(''.join(str((r>>(4*(12*row+c)+s))&1) for s in range(4)) for c in range(12)))
    print()
