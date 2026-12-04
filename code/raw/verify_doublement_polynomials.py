# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Anibal Edelberto Amiot
# Date des travaux : 1er octobre 2026 (version V3) ; en-tête ajouté le 4 décembre 2026, code inchangé
from math import gcd
from collections import defaultdict


def D(n,k):
    r=(2*k)%n
    return min(r,n-r)

def add(a,b):
    c=[0]*max(len(a),len(b))
    for i,x in enumerate(a): c[i]+=x
    for i,x in enumerate(b): c[i]+=x
    return c

def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c

def power(a,e):
    r=[1]
    while e:
        if e&1:r=mul(r,a)
        a=mul(a,a);e//=2
    return r

def phi(n):
    return sum(gcd(k,n)==1 for k in range(1,n+1))

def r_sign(d):
    if d==1:return 1
    x=2%d; r=1
    while x not in (1,d-1):
        x=(2*x)%d; r+=1
    return r

def T_poly(s):
    # B_0=x; B_{h+1}=x(1+B_h)^2
    B=[0,1]
    for _ in range(s-1):
        B=mul([0,1],mul(add([1],B),add([1],B)))
    return mul([0,1],add([1],B))

def Z_poly(s):
    if s==1:return [0,1,1]
    return mul([0,1],add([1],T_poly(s-1)))

def formula(n):
    s=0;m=n
    while m%2==0:
        s+=1;m//=2
    if s==0:
        p=[1,1]
        T=[0,1]
    else:
        p=add([1],Z_poly(s))
        T=T_poly(s)
    for d in range(2,m+1):
        if m%d==0:
            rr=r_sign(d)
            e=phi(d)//(2*rr)
            p=mul(p,power(add([1],power(T,rr)),e))
    return tuple(p)

def tree_selected_poly(root, children, memo):
    if root in memo:return memo[root]
    p=[0,1]
    for c in children[root]:
        p=mul(p,add([1],tree_selected_poly(c,children,memo)))
    memo[root]=p
    return p

def component_polynomial(nodes, f):
    nodes=set(nodes)
    # indegree within component; find cycles by iterative pruning
    indeg={v:0 for v in nodes}
    for v in nodes: indeg[f[v]]+=1
    q=[v for v in nodes if indeg[v]==0]
    qi=0
    while qi<len(q):
        v=q[qi];qi+=1
        w=f[v];indeg[w]-=1
        if indeg[w]==0:q.append(w)
    cycle=[v for v in nodes if indeg[v]>0]
    # order cycle following f
    cyc=[cycle[0]]
    while f[cyc[-1]]!=cyc[0]:cyc.append(f[cyc[-1]])
    cycset=set(cyc)
    children=defaultdict(list)
    for v in nodes:
        w=f[v]
        if v!=w and not (v in cycset and w in cycset):
            children[w].append(v)
    memo={}
    factors=[]
    for c in cyc:
        factors.append(tree_selected_poly(c,children,memo))
    p=add([1], [1]) # dummy overwritten below
    prod=[1]
    for a in factors:prod=mul(prod,a)
    return add([1],prod), cyc

def graph_poly(n):
    q=n//2+1
    f={k:D(n,k) for k in range(q)}
    seen=set(); total=[1]
    comps=[]
    for v in range(q):
        if v in seen:continue
        path=[]; pos={}; x=v
        while x not in pos and x not in seen:
            pos[x]=len(path);path.append(x);x=f[x]
        if x in pos:
            cyc=path[pos[x]:]
            nodes=set(path)
            # collect all basin nodes by reverse traversal later
        # easier build weak component from path and cycle
        comp=set(path)
        # all nodes eventually reaching any comp node
        changed=True
        while changed:
            changed=False
            for u in range(q):
                if u not in comp and f[u] in comp:
                    comp.add(u);changed=True
        seen|=comp
        cp,cyc=component_polynomial(comp,f)
        total=mul(total,cp)
        comps.append((len(cyc),len(comp),cyc))
    return tuple(total),comps

if __name__=='__main__':
    mism=[]
    rows=[]
    for n in range(1,201):
        a=formula(n); b, comps=graph_poly(n)
        if a!=b:
            mism.append((n,a,b))
        rows.append((n,sum(a),len(a)-1,len(comps)))
    print('checked',200,'polynomials')
    print('mismatches',len(mism))
    if mism:
        for x in mism[:10]:print(x)
        raise SystemExit(1)
    print('max degree',max(r[2] for r in rows))
    print('P_1..10 totals:',[(n,t) for n,t,_,_ in rows[:10]])
    with open('/mnt/data/doublement_polynomial_verification_n1_200.csv','w') as f:
        f.write('n,P_n(1),degree,components\n')
        for row in rows:f.write(','.join(map(str,row))+'\n')
