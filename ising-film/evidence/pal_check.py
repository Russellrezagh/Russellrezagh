# Independent check of Pal_1..Pal_3 (eq. A.21 of arXiv 2612.31314): count clusters of up to 3 minus spins on a 7^3 torus.
import itertools, sympy as sp
from collections import Counter
y,t=sp.symbols('y t'); L=7; V=L**3
idx=lambda a,b,c:(a%L)+L*(b%L)+L*L*(c%L)
nb=[set() for _ in range(V)]
for a,b,c in itertools.product(range(L),repeat=3):
    nb[idx(a,b,c)]={idx(a+1,b,c),idx(a-1,b,c),idx(a,b+1,c),idx(a,b-1,c),idx(a,b,c+1),idx(a,b,c-1)}
# translation invariance: fix site 0 in the set, divide by r
cnt={1:Counter({3:V}),2:Counter(),3:Counter()}
for j in range(1,V): cnt[2][6-(j in nb[0])]+=1
for j,k in itertools.combinations(range(1,V),2): cnt[3][9-(j in nb[0])-(k in nb[0])-(k in nb[j])]+=1
q=[sp.Integer(1)]+[sum(sp.Rational(V*n if r>1 else n,r)*y**p for p,n in cnt[r].items()) for r in (1,2,3)]
q1,q2,q3=q[1:]
lg=[0,q1,q2-q1**2/2,q3-q1*q2+q1**3/3]
G=[0]+[sp.expand(-sp.Integer(m)/V*lg[m]) for m in (1,2,3)]
for n in (1,2,3):
    rhs=sp.Rational(1,2)*sp.binomial(2*n,n)+sum(sp.binomial(2*n,n+m)*G[m] for m in range(1,n+1))
    quo,rem=sp.div(sp.Poly(sp.expand(rhs),y),sp.Poly((1-y)**n,y)); print("Pal_%d"%n,quo.all_coeffs()[::-1],"remainder",rem.as_expr())
print("order-34 Kc =",1/4.51151873," MC Kc =",1/4.51152326," rel diff =",(4.51152326-4.51151873)/4.51152326)
