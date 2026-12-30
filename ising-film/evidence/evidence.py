"""Everything numerical that appears on screen is computed here and written to evidence.json.
usage: python evidence.py dos3.npy evidence.json"""
import sys, json, numpy as np
from numba import njit
dos = np.load(sys.argv[1])

# 1. A real 48^3 Ising cube, heated and cooled. We film one slice of it.
@njit
def sweep(s, K, h, L):
    for _ in range(L*L*L):
        i, j, k = np.random.randint(L), np.random.randint(L), np.random.randint(L)
        n = s[(i+1)%L,j,k]+s[i-1,j,k]+s[i,(j+1)%L,k]+s[i,j-1,k]+s[i,j,(k+1)%L]+s[i,j,k-1]
        s[i,j,k] = 1 if np.random.random() < 1/(1+np.exp(-2*(K*n+h))) else -1
@njit
def seed(n): np.random.seed(n)
seed(7); L = 48; s = np.ones((L,L,L), np.int64); W, H = 12, 14; Tc = 4.51152326
def film(Ts, per, h=0.):
    out = []
    for T in Ts:
        for _ in range(per): sweep(s, 1/T, h, L)
        out.append(dict(T=round(float(T),3), m=round(float(s.mean()),3), g=''.join('1' if v>0 else '0' for v in s[:H,:W,0].ravel())))
    return out
for _ in range(60): sweep(s, 1/2.6, 0., L)
heat = film(np.concatenate([np.full(6,2.6), np.linspace(2.6,7.5,40)]), 3)
cool = film(np.linspace(7.5,2.4,44), 10, .004)      # a whisper of field picks the side, as in a real magnet

# 2. Exact Lee-Yang zeros of a 3x3x3 cube (all 2^27 states), as the coupling K grows.
def zeros(K):
    c = (dos*np.exp(-4*K*np.arange(dos.shape[1]))).sum(1)
    # self-reciprocal, zeros on the circle: solve the real cosine form by sign changes, which is stable
    n = 27; th = np.linspace(1e-4, np.pi, 400001); f = np.zeros_like(th)
    for r in range(14): f += 2*c[r]*np.cos((n/2-r)*th)
    k = np.nonzero(np.sign(f[:-1])*np.sign(f[1:])<0)[0]; return (th[k]-f[k]*(th[k+1]-th[k])/(f[k+1]-f[k])).tolist()
# below K~.06 the zeros crowd at -1 and double precision cannot separate them
Ks = np.linspace(.065,.40,58); Z = [zeros(K) for K in Ks]
assert all(len(z)==13 for z in Z), [len(z) for z in Z]     # 13 conjugate pairs + one at -1 = 27
# cross-check against the 60-digit root finder in ising_dos.py
print('edge angle at K=.2216546: %.4f (expect 0.1932), K=.40: %.4f (expect 0.1188)'%(min(zeros(.2216546)),min(zeros(.40))))

json.dump(dict(heat=heat, cool=cool, W=W, H=H, zeros=[[round(a,4) for a in z] for z in Z], Ks=[round(float(k),4) for k in Ks],
    pal=[[1,1,1],[3,6,9,8,7],[10,30,60,85,105,84,64]], paperTc=4.51151873, mcTc=4.51152326), open(sys.argv[2],'w'))
for n,f in (('heat',heat),('cool',cool)): print(n, [(x['T'],x['m']) for x in f[::7]])
