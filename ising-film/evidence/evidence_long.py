"""The extra evidence behind the long cut, in stages that do not depend on each other. `merge` checks them together and adds them to evidence.json.
usage: python evidence_long.py rows|pressure|fade|pull|zoom dos3.npy evidence.json   (any order, or side by side), then
       python evidence_long.py merge dos3.npy evidence.json"""
import sys, json, numpy as np
from math import comb, log, tanh
from fractions import Fraction
from numba import njit, prange
STAGE = sys.argv[1]; dos = np.load(sys.argv[2]); EV = json.load(open(sys.argv[3])); part_file = lambda s: sys.argv[3].replace('.json', f'.{s}.json')
def save(**k): json.dump(k, open(part_file(STAGE),'w'))
M = 7; Y = 3*M+1; KC = 1/4.51152326

# 1. ROWS 1-7, counted from scratch. Every connected cluster C of up to 7 flipped magnets contributes
#    phi(C) = sum over B in C of (-1)^|C-B| log Q_B, where a flipped set S weighs t^|S| y^(broken links / 2).
def clusters(n):
    out, lev = [], {((0,0,0),)}
    for k in range(1, n+1):
        out += [np.array(c) for c in lev]; nxt = set()
        if k == n: break
        for c in lev:
            s = set(c)
            for x,y,z in c:
                for d in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
                    q = (x+d[0],y+d[1],z+d[2])
                    if q not in s: p = sorted(s|{q}); m = [min(a[i] for a in p) for i in range(3)]; nxt.add(tuple((a[0]-m[0],a[1]-m[1],a[2]-m[2]) for a in p))
        lev = nxt
    return out
@njit(parallel=True)
def total(sites, size, M, Y):
    acc = np.zeros((len(size), M+1, Y), np.int64)
    for i in prange(len(size)):
        n = size[i]; nb = np.zeros(n,np.int64)
        for a in range(n):
            for b in range(n):
                if np.abs(sites[i,a]-sites[i,b]).sum() == 1: nb[a] |= 1<<b
        N = 1<<n; pc = np.zeros(N,np.int64); ex = np.zeros(N,np.int64)
        for s in range(1,N):
            k = 0
            while not (s>>k)&1: k += 1
            r = s&(s-1); q = r&nb[k]; e = 0
            while q: q &= q-1; e += 1
            pc[s] = pc[r]+1; ex[s] = ex[r]+3-e
        for B in range(1,N):
            q = np.zeros((M+1,Y),np.int64); s = B
            while s: q[pc[s],ex[s]] += 1; s = (s-1)&B
            L = np.zeros((M+1,Y),np.int64)                                  # L_m = m [t^m] log Q, an integer recurrence
            for m in range(1,M+1):
                L[m] = m*q[m]
                for k in range(1,m):
                    for a in range(3*k+1):
                        if L[k,a]:
                            for b in range(Y-a): L[m,a+b] -= L[k,a]*q[m-k,b]
            acc[i] += L if (n-pc[B])%2 == 0 else -L
    out = np.zeros((M+1,Y),np.int64)
    for i in range(len(size)): out += acc[i]
    return out
if STAGE == 'rows':
    C = clusters(M); size = np.array([len(c) for c in C]); sites = np.zeros((len(C),M,3),np.int64)
    for i,c in enumerate(C): sites[i,:len(c)] = c
    print('fixed clusters by size', np.bincount(size)[1:].tolist())             # 1 3 15 86 534 3481 23502
    G = -total(sites, size, M, Y); rows = []
    for n in range(1, M+1):
        c = [0]*(3*n+1); c[0] = comb(2*n,n)//2
        for m in range(1,n+1):
            for k in range(3*m+1): c[k] += comb(2*n,n+m)*int(G[m,k])
        for _ in range(n):                                                       # divide by (1-y), n times; it must be exact
            q, r = [], 0
            for a in c: r += a; q.append(r)
            assert q[-1] == 0, 'not divisible'; c = q[:-1]
        rows.append(c); assert c[0] == comb(2*n,n)//2 and len(c) == 2*n+1
    print(*rows, sep='\n'); assert rows[:3] == EV['pal']                         # the three rows printed in the paper
    save(rows=rows)

# Independent check: these rows must reproduce the textbook high-temperature series of the cubic Ising model.
def series(n, a):                                                           # v^n sum a_k (1-v)^2k (1+v)^(-2n-2k), to order M
    out = [0]*(M+1)
    for k,ak in enumerate(a):
        for i in range(M+1-n):
            for j in range(M+1-n-i): out[n+i+j] += ak*(-1)**i*comb(2*k,i)*(-1)**j*comb(2*n+2*k+j-1,j)
    return out

# 2. DOES THE FORMULA WORK? Partial sums at the critical temperature, against our own simulation.
@njit
def run(L, K, h, eq, ms, seed, hot):
    np.random.seed(seed); s = np.ones((L,L,L),np.int64); e = 0.; mm = 0.
    if hot:
        for i in range(L):
            for j in range(L):
                for k in range(L): s[i,j,k] = 1 if np.random.random()<.5 else -1
    p = np.array([1/(1+np.exp(-2*(K*n+h))) for n in range(-6,7)])
    for sw in range(eq+ms):
        E = 0; T = 0
        for col in range(2):
            for i in range(L):
                for j in range(L):
                    for k in range((i+j+col)%2, L, 2):
                        n = s[(i+1)%L,j,k]+s[i-1,j,k]+s[i,(j+1)%L,k]+s[i,j-1,k]+s[i,j,(k+1)%L]+s[i,j,k-1]
                        v = 1 if np.random.random()<p[n+6] else -1; s[i,j,k] = v
                        if col: E += v*n
                        T += v
        if sw >= eq: e += E/(3*L**3); mm += abs(T)/L**3
    return e/ms, mm/ms
@njit(parallel=True)
def many(L, Ks, hs, eq, ms, hot):
    o = np.zeros((len(Ks),2))
    for i in prange(len(Ks)): o[i] = np.array(run(L,Ks[i],hs[i],eq,ms,100+i,hot))
    return o
if STAGE == 'pressure':
    x,w = np.polynomial.legendre.leggauss(20); Ks = KC*(1-((1-x)/2)**2); W = KC*w/2*(1-x)    # nodes crowd towards the critical point
    e = many(32, Ks, 0*Ks, 400, 1600, True)[:,0]; sim = log(2)+float((W*3*e).sum())
    save(simPressure=sim); print('pressure', sim)

# 3. How the magnet fades: |m| of a 48^3 cube on the way to Tc, and the 0.326 power law
if STAGE == 'fade':
    Ts = np.r_[np.linspace(3.9,4.5,13), 4.6, 4.7, 4.8, 4.9]; m = many(48, 1/Ts, 0*Ts, 500, 700, False)[:,1]; f = (Ts>4.05)&(Ts<4.45); t = 1-Ts/(1/KC)
    B = float(np.exp(np.mean(np.log(m[f])-.3264*np.log(t[f])))); slope = np.polyfit(np.log(t[f]),np.log(m[f]),1)[0]; print('magnetisation', np.round(m,3).tolist(), 'measured power %.3f'%slope, 'amplitude %.3f'%B)
    save(fadeT=Ts.tolist(), fadeM=[round(float(v),4) for v in m], fadeB=B, fadePower=float(slope))

# 4. Magnetisation against outside pull: 27 magnets (exact) and a big cube (simulated), both at T = 3.6
if STAGE == 'pull':
    K = 1/3.6; hs = np.linspace(-.35,.35,71); c = (dos*np.exp(-4*K*np.arange(dos.shape[1]))).sum(1); r = np.arange(28)
    small = [float(((27-2*r)*c*np.exp(-2*h*r)).sum()/(c*np.exp(-2*h*r)).sum()/27) for h in hs]; hb = np.linspace(.005,.35,12); big = many(32, np.full(12,K), hb, 200, 300, False)[:,1]
    save(h=hs.tolist(), mSmall=[round(v,4) for v in small], hBig=hb.tolist(), mBig=[round(float(v),4) for v in big])

# 5. A 192^3 cube at the critical temperature (Swendsen-Wang), then the same cube seen from further and further away
@njit
def find(p,i):
    while p[i] != i: p[i] = p[p[i]]; i = p[i]
    return i
@njit
def sw(L, K, n, seed):
    np.random.seed(seed); N = L**3; s = np.where(np.random.random(N)<.5,1,-1).astype(np.int8); p = np.zeros(N,np.int64); q = 1-np.exp(-2*K); f = np.zeros(N,np.int8)
    for _ in range(n):
        for i in range(N): p[i] = i
        for x in range(L):
            for y in range(L):
                for z in range(L):
                    i = (x*L+y)*L+z
                    for j in (((x+1)%L*L+y)*L+z, (x*L+(y+1)%L)*L+z, (x*L+y)*L+(z+1)%L):
                        if s[i]==s[j] and np.random.random()<q:
                            a,b = find(p,i),find(p,j)
                            if a<b: p[b] = a
                            elif b<a: p[a] = b
        for i in range(N): f[i] = 1 if np.random.random()<.5 else -1
        for i in range(N): s[i] = f[find(p,i)]
    return s
if STAGE == 'zoom':
    s = sw(192, KC, 45, 12).reshape(192,192,192).astype(int); s = s*(1 if s.sum()>0 else -1); rng = np.random.default_rng(1); zoom = []
    for lev in range(4):
        zoom.append(''.join('1' if v>0 else '0' for v in s[:24,:24,0].ravel())); print('zoom',2**lev,'up fraction in view %.2f, whole cube %.2f'%((s[:24,:24,0]>0).mean(),(s>0).mean()))
        if lev<3: L = len(s)//2; b = s.reshape(L,2,L,2,L,2).sum((1,3,5)); s = np.where(b==0,rng.choice([-1,1],b.shape),np.sign(b))
    save(zoom=zoom)

# 6. Bring the stages together, and test the rows against both the textbook series and the simulation
if STAGE == 'merge':
    for s in ('rows','pressure','fade','pull','zoom'): EV.update(json.load(open(part_file(s))))
    rows, sim = EV['rows'], EV['simPressure']; assert rows[:3] == EV['pal']
    U = [series(n+1,a) for n,a in enumerate(rows)]; chi = [1]+[2*sum(u[k] for u in U) for k in range(1,M+1)]
    psi = [sum(Fraction(-u[k],n+1) for n,u in enumerate(U)) for k in range(M+1)]
    print('susceptibility', chi); assert chi == [1,6,30,150,726,3510,16710,79494]
    # psi = log2 + 3K - ...; 3K = 3 log cosh K + 3 log(1+v): what is left over must be 3v^4 + 22v^6
    print('zero-field loops', [str(psi[k]+3*Fraction((-1)**(k+1),k)) for k in range(1,M+1)])
    assert [psi[k]+3*Fraction((-1)**(k+1),k) for k in range(1,M+1)] == [0,0,0,3,0,22,0]
    y = np.exp(-4*KC)
    part = [log(2)+3*KC]; 
    for n,a in enumerate(rows,1): part.append(part[-1]-((1-y)/4)**n/n*sum(c*y**k for k,c in enumerate(a)))
    print('pressure at Tc: simulation %.5f, partial sums'%sim, [round(p,4) for p in part]); assert all(a>b>sim for a,b in zip(part,part[1:])); assert all(0<=p-sim<=1/n**.5 for n,p in enumerate(part[1:],1))
    EV.update(chi=chi, partial=part); json.dump(EV, open(sys.argv[3],'w'))
