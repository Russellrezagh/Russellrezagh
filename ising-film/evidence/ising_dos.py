# Exact density of states c[r][p] on the periodic L^3 cube: r = # minus spins, p = half the broken bonds.
# Z ~ sum c[r,p] t^r y^p  (t = e^{-2h}, y = e^{-4K}), matching Q_V of arXiv 2612.31314 eq (2.19).
import numpy as np, json, sys
from numba import njit
L=3; N=27
@njit
def dos():
    L=3; n=27
    nb=np.zeros((n,6),np.int64)
    for x in range(L):
        for y in range(L):
            for z in range(L):
                i=x+L*y+L*L*z
                nb[i]=np.array([(x+1)%L+L*y+9*z,(x-1)%L+L*y+9*z,x+L*((y+1)%L)+9*z,x+L*((y-1)%L)+9*z,x+L*y+9*((z+1)%L),x+L*y+9*((z-1)%L)])
    c=np.zeros((n+1,82),np.int64)
    s=np.zeros(n,np.int64); r=0; b=0
    c[0,0]=1
    for g in range(1,1<<n):           # Gray code walk: one flip per step
        k=0; m=g
        while m&1==0: m>>=1; k+=1
        d=0
        for j in range(6): d+= 1 if s[nb[k,j]]==s[k] else -1
        b+=d; r+=1-2*s[k]; s[k]=1-s[k]
        c[r,b//2]+=1
    return c
c=dos(); assert c.sum()==1<<27
np.save(sys.argv[1],c)
print("total ok; r=1:",{int(p):int(c[1,p]) for p in np.nonzero(c[1])[0]}," r=2:",{int(p):int(c[2,p]) for p in np.nonzero(c[2])[0]})
import mpmath as mp
mp.mp.dps=60
for K in (0.10,0.2216546,0.40):
    y=mp.e**(-4*mp.mpf(K)); co=[sum(int(c[r,p])*y**p for p in range(82)) for r in range(28)]
    z=mp.polyroots(co[::-1],maxsteps=500,extraprec=400)
    print("K=%.4f max||z|-1|=%s  smallest |arg|=%.4f rad"%(K,mp.nstr(max(abs(abs(w)-1) for w in z),3),min(abs(mp.arg(w)) for w in z)))
