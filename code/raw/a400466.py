#!/usr/bin/env python3
# © Anibal Edelberto Amiot 2026 — AGPL v3
"""a400466.py — OEIS A400466: number of subsets S of Z/nZ such that S = -S and 2S ⊆ S.

Equivalently: subsets of the levels {0, ..., floor(n/2)} closed under
j -> min(2j mod n, n - (2j mod n)). Tree formula over the functional graph
(see the OEIS entry); brute force for n <= 20 as a check.

    python3 a400466.py            # prints n = 1..45 and checks n <= 20
    python3 a400466.py 200 > b400466.txt   # b-file to n = 200
"""
import sys

def a(n):
    lv = lambda j: min(j % n, (-j) % n)
    L = list(range(n//2 + 1)); f = {j: lv(2*j) for j in L}
    ch = {j: [] for j in L}
    for j in L: ch[f[j]].append(j)
    cyc = set()
    for j in L:
        s = []; x = j
        while x not in s: s.append(x); x = f[x]
        cyc |= set(s[s.index(x):])
    def g(v):
        r = 1
        for c in ch[v]:
            if c not in cyc: r *= 1 + g(c)
        return r
    done = set(); tot = 1
    for j in L:
        if j in cyc and j not in done:
            c = []; x = j
            while x not in c: c.append(x); x = f[x]
            done |= set(c); p = 1
            for v in c: p *= g(v)
            tot *= 1 + p
    return tot

def a_brute(n):
    return sum(1 for m in range(1 << n)
               if all(((-x) % n in S) and ((2*x) % n in S)
                      for S in [{x for x in range(n) if m >> x & 1}] for x in S))

if __name__ == '__main__':
    if len(sys.argv) > 1:
        N = int(sys.argv[1])
        for n in range(1, N + 1): print(n, a(n))
    else:
        print(', '.join(str(a(n)) for n in range(1, 46)))
        assert all(a(n) == a_brute(n) for n in range(1, 21)), 'brute-force check failed'
        print('brute-force check n <= 20: ok')
