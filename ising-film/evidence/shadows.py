"""Where the whole numbers come from. Drop each zero's shadow onto a ruler from 0 (far left of the circle) to 1 (far right):
shadow = cos^2(angle/2). The paper's eq. B.1 says the average of shadow^n is 2 ((1-y)/4)^n Pal_n(y), once the cube is wider than 2n.
In our 3x3x3 cube a straight row of three already wraps round and meets itself, so rows 1 and 2 should hold exactly and row 3 should not.
usage: python shadows.py dos3.npy evidence.json"""
import sys, json, mpmath as mp, numpy as np
mp.mp.dps = 60; dos = np.load(sys.argv[1]); E = json.load(open(sys.argv[2])); worst = [0,0,0]
for K in (.05,.1,.15,.2,.2216,.25,.3):
    y = mp.e**(-4*mp.mpf(K)); c = [mp.fsum(int(d)*mp.e**(-4*mp.mpf(K)*j) if d else 0 for j,d in enumerate(row)) for row in dos]     # weight of each number of flipped magnets
    # averages of the zeros come straight from the polynomial's coefficients (Newton's identities), no root-finding needed
    c = [x/c[0] for x in c]; p1 = -c[1]; p2 = c[1]**2-2*c[2]; p3 = -c[1]**3+3*c[1]*c[2]-3*c[3]; a1,a2,a3 = p1/27,p2/27,p3/27; m1 = (1+a1)/2; m2 = (3+4*a1+a2)/8; m3 = (10+15*a1+6*a2+a3)/32
    for n,(m,row) in enumerate(zip((m1,m2,m3),E['rows']),1): worst[n-1] = max(worst[n-1], abs(m-2*((1-y)/4)**n*sum(a*y**k for k,a in enumerate(row))))
print('worst mismatch, rows 1-3:', [mp.nstr(w,3) for w in worst]); assert max(worst[:2]) < 1e-50 and worst[2] > 1e-6
