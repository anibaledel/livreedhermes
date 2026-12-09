#!/usr/bin/env python3
"""Symbolic checks for several fragile formulas used in the manuscript."""
import sympy as sp
h,w,r=sp.symbols('h w r', positive=True)
pi=sp.pi

# Exact mobile parameter: solve x_h(w)=x_{h-1}(w_-)
wm = (h-1)/2 - (h-1)**3/(2*h**2) + w*(1-1/h)**3
target = w+1-(3*w+sp.Rational(3,2))/h+(3*w+sp.Rational(1,2))/h**2-w/h**3
assert sp.simplify(wm-target)==0
print("PASS exact mobile parameter w_-")

# P3 audit: purely kinematic expansion quoted in research notes.
P3=lambda z:(sp.Rational(5,2)+pi**2/3)*z**3-pi**2*z**2/2+pi**2*z/6
Omega=lambda H,z: z+sp.Rational(3,2)*z**2/H+P3(z)/H**2
eps=sp.symbols('eps')
# Use eps=1/h and expand h-1 denominator exactly in eps.
wm_eps=target.subs(h,1/eps)
expr=Omega(1/eps-1,wm_eps)-Omega(1/eps,w)-1
ser=sp.series(expr,eps,0,4).removeO().expand()
coef2=sp.simplify(ser.coeff(eps,2))
assert sp.simplify(coef2-pi**2*w**2)==0
print("PASS P3 kinematic coefficient at h^-2 = pi^2 w^2")

# Right edge: Q1=n, Q2=n(n-1)/2 forces S(y)=1+y+0*y^2+...
n,s1,s2=sp.symbols('n s1 s2')
assert sp.solve(sp.Eq(n*s1,n),s1)==[1]
s2sol=sp.solve(sp.Eq(sp.binomial(n,2)+n*s2,n*(n-1)/2),s2)
assert s2sol==[0]
print("PASS right-edge s1=1, s2=0")

# TN4 determinant
M=sp.Matrix([[6,8,0,0],[6,20,16,0],[4,40,56,32],[1,68,152,144]])
assert M.det()==-44032
print("PASS TN4 counterexample determinant = -44032")

# Critical/Riccati normalization audit.
sym_s,R,x=sp.symbols('s R x', nonzero=True)
eta=(sp.exp(sym_s/h**2)-1)/2
u=1/(2*h*R)
u_next=u+sp.Rational(1,2)*u**2+eta
R_next=sp.simplify(1/(2*h*u_next))
A=h*(sp.exp(sym_s/h**2)-1)
R_target=sp.simplify(R/(1+1/(4*h*R)+A*R))
assert sp.simplify(R_next-R_target)==0
print("PASS corrected inverse Riccati recurrence: 1/(4hR), A_h=h(e^{s/h^2}-1)")

# Exact-height terminal observable with x = exp(s/h^2)/4.
Rh=R_next
Rprev=R
u_h=1/(2*h*Rh)
u_prev=1/(2*h*Rprev)
N=sp.simplify((u_h-u_prev)/(2*x))
obs=sp.simplify(1/(16*x*Rprev**2)+h*A/(4*x))
assert sp.simplify(h**2*N-obs)==0
print("PASS exact terminal observable h^2 N = 1/(16 x R^2) + h A_h/(4x)")

# Continuous convention audit: v=-2 sqrt(s) cot(sqrt(s)t/2) solves v'=s+v^2/4.
t=sp.symbols('t')
ss=sp.symbols('ss', positive=True)
v=-2*sp.sqrt(ss)*sp.cot(sp.sqrt(ss)*t/2)
assert sp.simplify(sp.diff(v,t)-(ss+v**2/4))==0
print("PASS continuous Riccati convention v'=s+v^2/4")
