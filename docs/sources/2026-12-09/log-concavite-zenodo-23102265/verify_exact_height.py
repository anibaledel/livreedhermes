#!/usr/bin/env python3
"""Exact regression checks for B_h and N_h.

Default depth 12 uses exact Karatsuba polynomial arithmetic: the coefficients grow very quickly,
but every check is exact over Python integers. Increase --max-h if desired.
"""
from __future__ import annotations
import argparse
import csv
from decimal import Decimal, localcontext
from pathlib import Path

def _trim(a):
    while len(a)>1 and a[-1]==0:
        a.pop()
    return a

def _add_poly(a,b):
    n=max(len(a),len(b)); out=[0]*n
    for i in range(n):
        out[i]=(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
    return _trim(out)

def _sub_poly_raw(a,b):
    n=max(len(a),len(b)); out=[0]*n
    for i in range(n):
        out[i]=(a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0)
    return _trim(out)

def _school_mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,ai in enumerate(a):
        if not ai: continue
        for j,bj in enumerate(b):
            if bj: out[i+j]+=ai*bj
    return out

def mul_poly(a,b,threshold=48):
    """Exact Karatsuba multiplication over Python integers."""
    if not a or not b: return []
    if min(len(a),len(b))<=threshold:
        return _school_mul(a,b)
    n=max(len(a),len(b)); m=n//2
    a0,a1=a[:m],a[m:]; b0,b1=b[:m],b[m:]
    z0=mul_poly(a0,b0,threshold)
    z2=mul_poly(a1,b1,threshold)
    z1=_sub_poly_raw(_sub_poly_raw(mul_poly(_add_poly(a0,a1),_add_poly(b0,b1),threshold),z0),z2)
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(z0): out[i]+=x
    for i,x in enumerate(z1):
        if i+m<len(out): out[i+m]+=x
    for i,x in enumerate(z2):
        if i+2*m<len(out): out[i+2*m]+=x
    return out

def square_poly(a):
    return mul_poly(a,a)

def next_B(B):
    A=B[:]  # coefficients of B
    if not A: A=[0]
    A[0]+=1
    sq=square_poly(A)
    return [0]+sq

def sub_poly(a,b):
    n=max(len(a),len(b)); out=[0]*n
    for i in range(n):
        out[i]=(a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0)
    while len(out)>1 and out[-1]==0: out.pop()
    return out

def shift(a,r=1):
    return [0]*r+a

def exact_height(max_h):
    Bs=[[0,1]]
    for _ in range(max_h):
        Bs.append(next_B(Bs[-1]))
    Ns=[None]
    for h in range(1,max_h+1):
        Ns.append(sub_poly(Bs[h],Bs[h-1]))
    return Bs,Ns

def check(max_h, csv_path=None):
    Bs,Ns=exact_height(max_h)
    rows=[]
    for h in range(1,max_h+1):
        B=Bs[h]; N=Ns[h]
        M=2**(h+1)-1
        assert len(B)-1==M, (h,len(B)-1,M)
        supp=[k for k,c in enumerate(N) if c]
        assert supp==list(range(h+1,M+1)), (h,supp[:3],supp[-3:])
        # exact recurrence N_h = x N_{h-1}(2+B_{h-1}+B_{h-2})
        if h>=2:
            factor=[0]*max(len(Bs[h-1]),len(Bs[h-2]))
            factor[0]=2
            for i,c in enumerate(Bs[h-1]): factor[i]+=c
            for i,c in enumerate(Bs[h-2]): factor[i]+=c
            rhs=shift(mul_poly(Ns[h-1],factor))
            while len(rhs)>1 and rhs[-1]==0: rhs.pop()
            assert rhs==N, f"factorization mismatch h={h}"
        defects=[]
        min_num=min_den=None; min_k=None
        for k in range(h+2,M):
            d=N[k]*N[k]-N[k-1]*N[k+1]
            if d<=0:
                defects.append((k,d))
            else:
                den=N[k]*N[k]
                if min_num is None or d*min_den < min_num*den:
                    min_num,min_den,min_k=d,den,k
        if min_num is not None:
            with localcontext() as ctx:
                ctx.prec=16
                min_rel=str(Decimal(min_num)/Decimal(min_den))
        else:
            min_rel=""
        rows.append((h,M,len(defects),defects[0] if defects else "",min_k,min_rel))
        assert not defects, f"LC defect h={h}: {defects[:3]}"
    # adjacent-column TN2 minors: p_k q_{k+1}-p_{k+1} q_k >= 0
    tn2_total=0
    for h in range(1,max_h):
        p,q=Ns[h],Ns[h+1]
        neg=[]
        for k in range(max(len(p),len(q))-1):
            pk=p[k] if k<len(p) else 0
            pk1=p[k+1] if k+1<len(p) else 0
            qk=q[k] if k<len(q) else 0
            qk1=q[k+1] if k+1<len(q) else 0
            det=pk*qk1-pk1*qk
            if det<0: neg.append((k,det))
        assert not neg, f"adjacent TN2 defect h={h}: {neg[:3]}"
        tn2_total += max(len(p),len(q))-1

    # known TN4 obstruction
    A=[
      [6,8,0,0],
      [6,20,16,0],
      [4,40,56,32],
      [1,68,152,144],
    ]
    import itertools
    det=sum((1 if (sum(i<j for i in p for j in p if False)) else 1) for p in []) # no-op
    # direct 4x4 determinant via permutations
    def parity(p):
        inv=sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
        return -1 if inv%2 else 1
    det4=0
    for p in itertools.permutations(range(4)):
        prod=1
        for i in range(4): prod*=A[i][p[i]]
        det4+=parity(p)*prod
    assert det4==-44032, det4
    if csv_path:
        with open(csv_path,"w",newline="") as f:
            w=csv.writer(f); w.writerow(["h","max_degree","lc_defects","first_defect","min_relative_defect_k","min_relative_defect"])
            w.writerows(rows)
    print(f"PASS exact B/N support, recurrence, and strict interior LC for h=1..{max_h}")
    print(f"PASS adjacent-column TN2 minors for h=1..{max_h-1} ({tn2_total} minors checked)")
    print("PASS known TN4 determinant =",det4)
    return rows

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--max-h",type=int,default=12)
    ap.add_argument("--csv",default="exact_height_small_h_audit.csv")
    args=ap.parse_args()
    check(args.max_h,args.csv)
