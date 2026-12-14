#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# Anibal Edelberto Amiot, 2026. Verification implementation prepared with AI assistance.
"""Exact finite checks of the periodic Jacquard classification; no solver or data files.

Run: python checks/verify.py --max-period 30
Python >=3.10, standard library only. This checks identities and finite sets,
not the analytic rigidity or unique-continuation theorems.
"""
from fractions import Fraction as F
from functools import reduce
from math import gcd
import argparse,json,sys
from pathlib import Path

def add(*polys):
    d={}
    for poly in polys:
        for k,v in poly.items():d[k]=d.get(k,0)+v
    return {k:v for k,v in d.items() if v}
def scale(a,p):return {k:a*v for k,v in p.items() if a*v}
def mul(p,q):
    d={}
    for (x,y),v in p.items():
        for (a,b),w in q.items():d[x+a,y+b]=d.get((x+a,y+b),0)+v*w
    return {k:v for k,v in d.items() if v}
# Store sine as (exp(i mX)-exp(-i mX))/2, i.e. i*sin(mX).
# Products of two such factors are negated to give true sine-sine functions.
def cs(m,axis):
    if m==0:return {(0,0):F(1)}
    k=(m,0) if axis==0 else (0,m)
    return {k:F(1,2),(-k[0],-k[1]):F(1,2)}
def sn(m,axis):
    if m==0:return {}
    k=(m,0) if axis==0 else (0,m)
    return {k:F(1,2),(-k[0],-k[1]):F(-1,2)}
def G(m,n,sign):return add(mul(cs(m,0),cs(n,1)),scale(sign,mul(cs(n,0),cs(m,1))))
def S(m,n,sign):return scale(-1,add(mul(sn(m,0),sn(n,1)),scale(sign,mul(sn(n,0),sn(m,1)))))
def trig_linear(m,n,sine=False):
    return {(m,n):F(1,2),(-m,-n):F(-1 if sine else 1,2)}
def product(*ps):return reduce(mul,ps,{(0,0):F(1)})
def identity_checks():
    A=G(0,2,-1);B=G(0,2,1)
    C=scale(-1,mul(sn(2,0),sn(2,1)));D=mul(cs(2,0),cs(2,1))
    factors=dict(A=A,B=B,C=C,D=D)
    rows=[('A',G(0,2,-1),4),('B',G(0,2,1),4),('C',scale(F(1,2),S(2,2,1)),8),
          ('D',scale(F(1,2),G(2,2,1)),8),('AB',scale(F(1,2),G(0,4,-1)),16),
          ('AC',scale(F(1,2),S(2,4,-1)),20),('BC',scale(F(1,2),S(2,4,1)),20),
          ('CD',scale(F(1,8),S(4,4,1)),32),('ABC',scale(F(1,4),S(2,6,-1)),40),
          ('ABD',scale(F(1,4),G(2,6,-1)),40),('ABCD',scale(F(1,16),S(4,8,-1)),80)]
    for word,rhs,K in rows:
        lhs=product(*(factors[c] for c in word))
        assert lhs==rhs,(word,'identity')
        assert {a*a+b*b for a,b in lhs}=={K},(word,'shell')
    for word in ['AD','BD','ACD','BCD']:
        lhs=product(*(factors[c] for c in word))
        assert len({a*a+b*b for a,b in lhs})>1
    # Four mixed identities, checked without floating arithmetic for three scales.
    for p in [2,4,6]:
        OS=scale(-1,mul(sn(p,0),sn(p,1)));OC=mul(cs(p,0),cs(p,1))
        for d,orth,diag,rhs,fac in [
            (p//2,OS,'s',S(p,2*p,-1),F(1,4)),
            (p//2,OS,'c',S(p,2*p,1),F(1,4)),
            (p,OS,'s',S(p,3*p,-1),F(1,4)),
            (p,OC,'s',G(p,3*p,-1),F(1,4))]:
            df=mul(trig_linear(d,d,diag=='s'),trig_linear(-d,d,diag=='s'))
            if diag=='s':df=scale(-1,df)
            lhs=mul(orth,df)
            assert lhs==scale(fac,rhs) or lhs==scale(-fac,rhs),(p,d,diag,'mixed')
    return {'first_depth_exact_identities':11,'excluded_multishell_products':4,'mixed_exact_identities':12}

def coset(a,mod):
    if not a:return False
    s=sorted(a);gaps=[(s[(i+1)%len(s)]-s[i])%mod or mod for i in range(len(s))]
    return len(set(gaps))==1
def crossing_checks():
    rows=[]
    for horizontal,other_diagonal in [(False,False),(True,False),(False,True),(True,True)]:
        directions=sorted({1,2}|({0} if horizontal else set())|({3} if other_diagonal else set()))
        gaps=[(directions[(i+1)%len(directions)]-v)%4 for i,v in enumerate(directions)]
        possible=len(set(gaps))==1
        assert possible==(horizontal and other_diagonal)
        rows.append(dict(horizontal=horizontal,other_diagonal=other_diagonal,
                         directions_in_pi_over_4=directions,gaps_in_pi_over_4=gaps,compatible=possible))
    return rows

def mask_parameters(mask,mod,orthogonal):
    n=len(mask);assert mod%n==0
    step=mod//n
    if 0 in mask:
        kind='s';offset=0
    else:
        assert step%2==0
        kind='c';offset=step//2
    rebuilt=frozenset((offset+k*step)%mod for k in range(n))
    assert rebuilt==mask,('parameter reconstruction',mask,n,kind)
    if orthogonal:assert n%2==0
    return n,kind

def equal_up_to_scale(a,b):
    assert a and b and set(a)==set(b),'Fourier support mismatch'
    k=next(iter(a));c=a[k]/b[k]
    assert c and a==scale(c,b),'Fourier coefficient mismatch'

def orth_factor(p,kind):
    return scale(-1,mul(sn(p,0),sn(p,1))) if kind=='s' else mul(cs(p,0),cs(p,1))
def diag_factor(d,kind):
    f=mul(trig_linear(d,d,kind=='s'),trig_linear(-d,d,kind=='s'))
    return scale(-1,f) if kind=='s' else f

def certify_mask(N,orth,diag,olevels,dlevels):
    mod=2*N
    op,ok=mask_parameters(orth,mod,True) if orth else (None,None)
    dp,dk=mask_parameters(diag,mod,False) if diag else (None,None)
    if orth and not diag:
        lhs=orth_factor(op,ok);rhs=S(op,op,1) if ok=='s' else G(op,op,1)
        label=f"{'S' if ok=='s' else 'G'}+({op},{op})";K=2*op*op
    elif diag and not orth:
        lhs=diag_factor(dp,dk);rhs=G(0,2*dp,-1 if dk=='s' else 1)
        label=f"G{'-' if dk=='s' else '+'}(0,{2*dp})";K=4*dp*dp
    else:
        lhs=mul(orth_factor(op,ok),diag_factor(dp,dk))
        if 2*dp==op and ok=='s' and dk in ('s','c'):
            sign=-1 if dk=='s' else 1;rhs=S(op,2*op,sign)
            label=f"S{'-' if sign==-1 else '+'}({op},{2*op})";K=5*op*op
        elif dp==op and dk=='s' and ok in ('s','c'):
            rhs=S(op,3*op,-1) if ok=='s' else G(op,3*op,-1)
            label=f"{'S' if ok=='s' else 'G'}-({op},{3*op})";K=10*op*op
        else:raise AssertionError(('unclassified compatible pair',N,op,ok,dp,dk))
    equal_up_to_scale(lhs,rhs)
    assert {x*x+y*y for x,y in lhs}=={K},'constructed polynomial is not single-shell'
    return dict(orthogonal_levels=[j for j,lev in enumerate(olevels) if lev<=orth],
                diagonal_levels=[j for j,lev in enumerate(dlevels) if lev<=diag],
                orthogonal_positions=[str(F(x,mod)) for x in sorted(orth)],
                diagonal_positions=[str(F(x,mod)) for x in sorted(diag)],
                p=op,orthogonal_type=ok,d=dp,diagonal_type=dk,representative=label,K=K)

def enumerate_period(N,certificates=None):
    # Both line position sets are represented on one circle of modulus 2*N.
    # O levels: +/-j, +/-j+N. D levels: +/-2*j.
    mod=2*N
    O=[frozenset((v%mod) for v in (j,-j,j+N,-j+N)) for j in range(N//2+1)]
    D=[frozenset((v%mod) for v in (2*j,-2*j)) for j in range(N//2+1)]
    ol=[];dl=[]
    for levels,out in [(O,ol),(D,dl)]:
        # Recurrence constructs every union without any divisor information.
        sets=[frozenset()]
        for lev in levels:sets.extend(a|lev for a in sets[:])
        assert len(set(sets))==len(sets),'level independence'
        out.extend(a for a in sets[1:] if coset(a,mod))
    good=[]
    for a in ol:
        for b in dl:
            if all((s-x)%mod in a and (s-2*x)%mod in b for s in b for x in a):
                good.append((a,b))
    certified=[certify_mask(N,a,frozenset(),O,D) for a in ol]
    certified += [certify_mask(N,frozenset(),b,O,D) for b in dl]
    certified += [certify_mask(N,a,b,O,D) for a,b in good]
    if certificates is not None:certificates.extend(certified)
    tau=lambda k:sum(k%d==0 for d in range(1,k+1))
    actual=[len(ol),len(dl),len(good)]
    expected=[tau(N)+tau(N//2)]*2+[tau(N)+3*tau(N//2)]
    assert actual==expected,(N,actual,expected)
    return dict(N=N,generators=N+2,orthogonal=actual[0],diagonal=actual[1],mixed=actual[2],total=sum(actual),representatives_certified=len(certified))
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--max-period',type=int,default=30);ap.add_argument('--output');ap.add_argument('--certificates-output')
    args=ap.parse_args()
    result={'scope':'exact identities and finite coset/crossing checks; analytic lemma is not computationally proved',
            'identities':identity_checks(),'crossing_configurations':crossing_checks(),'periods':[enumerate_period(N) for N in range(2,args.max_period+1,2)]}
    if args.certificates_output:
        cert=[];enumerate_period(12,cert)
        assert len(cert)==38
        Path(args.certificates_output).write_text(json.dumps({'N':12,'count':len(cert),'certificates':cert},indent=2)+'\n')
    print(json.dumps(result,indent=2))
    if args.output:Path(args.output).write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
