import audit297 as A, pickle
perfect,allr=A.audit(11)
pickle.dump([(sorted(p[1]),[(sorted(o),sorted(q)) for o,q in p[3]]) for p in perfect],open('perf11.pkl','wb'))
for k,(chosen,support,readings,active) in enumerate(perfect):
    print('CUBE',k+1,'U',len(active),'support reps',sorted(support)[:6])
# historical = U=6
for k,(chosen,support,readings,active) in enumerate(perfect):
    if len(active)==6:
        D=lambda r,c: abs(r-5.5)+abs(c-5.5)<6
        for r in range(12):
            print(''.join('O' if (r,c) in support else ('V' if D(r,c) else 'M') for c in range(12)))
