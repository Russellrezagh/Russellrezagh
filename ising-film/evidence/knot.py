"""The shortest knot that fits on a cubic lattice. Start from a loose trefoil and let random BFACF moves tighten it;
those moves can never pass one strand through another, so the loop stays a trefoil. Theory (Diao, 1993) says it must stop at 24 steps.
usage: python knot.py evidence.json"""
import sys, json, random, math
D = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]; add = lambda a,b: (a[0]+b[0],a[1]+b[1],a[2]+b[2]); neg = lambda a: (-a[0],-a[1],-a[2]); dif = lambda a,b: (a[0]-b[0],a[1]-b[1],a[2]-b[2])
def start(s=4, n=6000):                                                    # trace a smooth trefoil on the lattice
    P = []; f = lambda u: (s*(math.sin(u)+2*math.sin(2*u)), s*(math.cos(u)-2*math.cos(2*u)), -s*1.2*math.sin(3*u))
    for i in range(n):
        q = tuple(round(c) for c in f(2*math.pi*i/n))
        if not P: P = [q]
        while P[-1] != q: d = dif(q,P[-1]); k = max(range(3), key=lambda j: abs(d[j])); e = [0,0,0]; e[k] = 1 if d[k]>0 else -1; P.append(add(P[-1],tuple(e)))
    while P[-1] == P[0]: P.pop()
    out = []                                                               # erase tiny back-tracks
    for p in P:
        if p in out: out = out[:out.index(p)+1]
        else: out.append(p)
    return out
def alexander(P):                                                          # |Alexander polynomial at -1|: 1 for no knot, 3 for a trefoil
    import numpy as np
    A = np.linalg.qr(np.random.default_rng(4).normal(size=(3,3)))[0]; Q = np.array(P,float)@A.T; n = len(Q); X = []
    for i in range(n):
        for j in range(i+1,n):
            a,b,c,d = Q[i],Q[(i+1)%n],Q[j],Q[(j+1)%n]
            if j == i or (j+1)%n == i or (i+1)%n == j: continue
            M = np.array([[b[0]-a[0],c[0]-d[0]],[b[1]-a[1],c[1]-d[1]]])
            if abs(np.linalg.det(M)) < 1e-9: continue                      # parallel steps never cross
            s,t = np.linalg.solve(M,(c-a)[:2])
            if 0<s<1 and 0<t<1: o = a[2]+s*(b[2]-a[2]) > c[2]+t*(d[2]-c[2]); X.append((i+s,j+t) if not o else (j+t,i+s))   # (under, over)
    if len(X) < 3: return 1
    u = sorted(x[0] for x in X); arc = lambda z: sum(v<z for v in u)%len(u); m = np.zeros((len(X),len(X)))
    for r,(under,over) in enumerate(X): k = u.index(under); m[r,arc(over)] += 2; m[r,k] -= 1; m[r,(k+1)%len(u)] -= 1
    return round(abs(np.linalg.det(m[1:,1:])))
def shrink(P, steps, seed):
    R = random.Random(seed); P = P[:]; S = set(P); best = P[:]
    for it in range(steps):
        n = len(P); i = R.randrange(n); a,b = P[i],P[(i+1)%n]; d = dif(b,a); e = R.choice(D)
        if e == d or e == neg(d): continue
        p,q = P[i-1],P[(i+2)%n]; back,fwd = dif(p,a)==e, dif(q,b)==e
        if back and fwd: [S.discard(x) for x in (a,b)]; P = [x for x in P if x not in (a,b)]                # shorten by two
        elif back:                                                                                          # flip a corner
            if add(b,e) not in S: S.discard(a); S.add(add(b,e)); P[i] = add(b,e)
        elif fwd:
            if add(a,e) not in S: S.discard(b); S.add(add(a,e)); P[(i+1)%n] = add(a,e)
        elif add(a,e) not in S and add(b,e) not in S and R.random() < .012: j = i+1; P[j:j] = [add(a,e),add(b,e)]; S |= {add(a,e),add(b,e)}
        if len(P) < len(best): best = P[:]
    return best
if __name__ == '__main__':
    P = start(); assert len(set(P)) == len(P) and all(sum(map(abs,dif(P[i],P[i-1]))) == 1 for i in range(len(P))); print('start', len(P), 'steps, determinant', alexander(P)); assert alexander(P) == 3
    B = min((shrink(P, 700000, s) for s in range(4)), key=len); print('tightest', len(B), 'steps, determinant', alexander(B)); assert len(B) == 24 and alexander(B) == 3
    E = json.load(open(sys.argv[1])); E['knot'] = B; json.dump(E, open(sys.argv[1],'w'))
