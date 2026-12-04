# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Anibal Edelberto Amiot
# Date des travaux : 1er octobre 2026 (version V3) ; en-tête ajouté le 4 décembre 2026, code inchangé
from math import gcd


def D(n,k):
    r=(2*k)%n
    return min(r,n-r)


def v2(n):
    s=0
    while n and n%2==0:
        s+=1; n//=2
    return s


def canonical_tree_signature(root, f, nodes, cycle):
    nodes=set(nodes); cycle=set(cycle)
    children={u:[] for u in nodes}
    for u in nodes:
        w=f[u]
        if u!=w and not (u in cycle and w in cycle) and w in nodes:
            children[w].append(u)
    def sig(u):
        return tuple(sorted((sig(c) for c in children[u]), key=repr))
    return sig(root)


def B(h):
    if h==0: return ()
    x=B(h-1)
    return (x,x)


def T(s):
    return (B(s-1),)


def Z(s):
    if s==1: return ((),)
    return (T(s-1),)


def components(n):
    q=n//2+1
    f={k:D(n,k) for k in range(q)}
    seen=set(); out=[]
    for start in range(q):
        if start in seen: continue
        path=[]; pos={}; x=start
        while x not in pos and x not in seen:
            pos[x]=len(path); path.append(x); x=f[x]
        if x in pos:
            cyc=path[pos[x]:]
        else:
            # start reaches an already discovered component; recover its basin only
            cyc=[]
        comp=set(path)
        changed=True
        while changed:
            changed=False
            for u in range(q):
                if u not in comp and f[u] in comp:
                    comp.add(u); changed=True
        seen |= comp
        if cyc:
            out.append((cyc,comp,f))
    return out


def r_sign(d):
    if d==1: return 1
    x=2%d; r=1
    while x not in (1,d-1):
        x=(2*x)%d; r+=1
    return r


def phi(n):
    return sum(gcd(k,n)==1 for k in range(1,n+1))


def cycle_signature(m):
    sig=[1]
    for d in range(2,m+1):
        if m%d==0:
            r=r_sign(d)
            sig += [r]*(phi(d)//(2*r))
    return tuple(sorted(sig))


def verify(n):
    s=v2(n); m=n>>s
    comps=components(n)
    actual_cycles=[]
    for cyc,comp,f in comps:
        actual_cycles.append(len(cyc))
        for root in cyc:
            ts=canonical_tree_signature(root,f,comp,cyc)
            if root==0:
                if ts!=Z(s) if s else ts!=():
                    return False, f'zero-tree mismatch: {ts!r} != {Z(s)!r}'
            else:
                if ts!=T(s) if s else ts!=():
                    return False, f'nonzero-tree mismatch: {ts!r} != {T(s)!r}'
    if tuple(sorted(actual_cycles)) != cycle_signature(m):
        return False, f'cycle mismatch: {sorted(actual_cycles)} != {cycle_signature(m)}'
    return True, ''


if __name__=='__main__':
    mism=[]
    for n in range(1,201):
        ok,msg=verify(n)
        if not ok: mism.append((n,msg))
    print('checked',200,'graphs')
    print('mismatches',len(mism))
    if mism:
        for x in mism[:10]: print(x)
        raise SystemExit(1)
    print('0 structural mismatches for 1 <= n <= 200')
