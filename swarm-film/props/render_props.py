"""Studio photographs for the swarm film. A worker is a typewriter; the lead is a typewriter with a bowler hat on.
usage: python render_props.py OUTDIR [prop ...]"""
import bpy, sys, os, math, random
from mathutils import Vector
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../paper-studio'))
import photo; from photo import *
photo.OUT = sys.argv[1]; WANT = sys.argv[2:]

def box(x, y, z, w, d, h, m, bevel=.04, rot=(0,0,0)):
    o = mesh('box', [(sx*w/2, sy*d/2, sz*h/2) for sz in (-1,1) for sx,sy in ((-1,-1),(1,-1),(1,1),(-1,1))], [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], m, smooth=False, bevel=bevel); o.location = (x,y,z); o.rotation_euler = rot; return o
def rod(a, b, r, m): return tube([a, tuple((p+q)/2 for p,q in zip(a,b)), b], r, m)
def disc(x, y, z, r, h, m, rot=(0,0,0), n=48): o = lathe([(r*.93,-h/2),(r,-h/2+.02),(r,h/2-.02),(r*.93,h/2)], m, n); o.location = (x,y,z); o.rotation_euler = rot; return o

def typewriter():
    s = reset(); body, dk, key, steel, paper = mat(.10,.28), mat(.02,.45), mat(.86,.35), mat(.7,.2,1.), mat(.95,.8)
    side = [(-1.55,0),(1.5,0),(1.5,.95),(1.05,1.28),(.35,1.28),(-.05,.98),(-1.5,.34)]                     # profile: front is -y
    for sx in (-1,1):
        o = extrude(side, .22, body, .07); o.rotation_euler = (0,0,math.pi/2); o.location = (sx*1.62,0,0)
    box(0,.75,.62,3.1,1.45,1.15,body,.1); box(0,-.75,.1,3.1,1.6,.22,dk,.03)
    box(0,.02,.98,2.5,.35,.34,body,.12,(.5,0,0))
    for r in range(4):                                                                                     # four rising rows of round keys
        n = (9,10,10,1)[3-r] if r else 1
        y, z = -1.42+.29*r, .30+.15*r
        if r == 0: box(0,y,z,1.7,.17,.09,key,.04); continue
        for i in range(10): x = (i-4.5)*.285+(r%2)*.09-.04; disc(x,y,z+.05,.115,.05,steel,(.12,0,0),28); disc(x,y,z+.078,.092,.03,key,(.12,0,0),28); rod((x,y,z),(x,y+.05,z-.22),.022,steel)
    disc(0,.85,1.52,.27,3.35,dk,(0,math.pi/2,0)); box(0,1.08,1.42,3.5,.3,.2,body,.06)                        # platen and carriage
    for sx in (-1,1): disc(sx*1.86,.85,1.52,.25,.2,dk,(0,math.pi/2,0),24)
    rod((-1.9,.8,1.55),(-2.25,.3,1.9),.04,steel); disc(-2.27,.27,1.92,.09,.1,steel)
    n = 12; pts = []                                                                                        # a sheet of paper curling out of the top
    for i in range(n+1):
        u = i/n; pts.append((.60+.42*u**1.6, 1.50+1.75*u))
    mesh('page', [(sx*1.02,y,z) for y,z in pts for sx in (-1,1)], [(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)], paper)
    for j in range(5): box(-.08*(j%3),.655+.055*j*1.1,1.98+.19*j,1.5-.16*(j%3),.012,.035,dk,.0,(-.2,0,0))
    shoot(s, 'typewriter', (2.3,-9.2,4.6), (0,.1,1.28), 66, 1500)

def hat():
    s = reset(); felt = mat(.055,.72,0,.05); band = mat(.015,.35)
    o = lathe([(1.0,.02),(1.02,.35)]+[(1.02*math.cos(a)**.62,.4+1.0*math.sin(a)**.92) for a in (i*math.pi/2/25 for i in range(25))]+[(.01,1.4)], felt, 128); o.scale = (1.0,1.18,1); lathe([(1.03,.03),(1.045,.05),(1.05,.28),(1.03,.3)], band, 128).scale = (1.0,1.18,1)
    n, v, f = 128, [], []; prof = [(.98,.03),(1.25,.0),(1.5,.05),(1.62,.16),(1.6,.21),(1.5,.11),(1.25,.05),(.98,.07)]
    for r,z in prof:
        for k in range(n): a = 2*math.pi*k/n; v.append((r*math.cos(a), r*1.15*math.sin(a), z+.16*(r-.98)*abs(math.cos(a))**2*1.6))
    for i in range(len(prof)-1):
        for k in range(n): f.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    mesh('brim', v, f, felt); shoot(s, 'hat', (.8,-8.6,2.2), (0,0,.55), 82, 2300)

def telephone():
    s = reset(); m, dk, white, steel = mat(.035,.18), mat(.01,.3), mat(.9,.4), mat(.75,.2,1.)
    v = []; 
    for z,(w,d,y) in ((0,(1.35,1.15,0)),(.16,(1.36,1.16,0)),(.9,(.78,.62,.32)),(1.25,(.66,.42,.42)),(1.34,(.6,.36,.42))): v += [(w*math.copysign(abs(math.cos(a))**.55,math.cos(a)), y+d*math.copysign(abs(math.sin(a))**.55,math.sin(a)), z) for a in (2*math.pi*k/64 for k in range(64))]
    mesh('body', v, [(i*64+k,i*64+(k+1)%64,(i+1)*64+(k+1)%64,(i+1)*64+k) for i in range(4) for k in range(64)]+[tuple(4*64+k for k in range(64))], m)
    tilt = (.86,0,0); c = Vector((0,-.52,.62)); up = Vector((0,-math.sin(.86),math.cos(.86))); rt = Vector((1,0,0)); fw = rt.cross(up)*-1
    d = disc(*(c+up*.05),.66,.08,steel,tilt,64); disc(*(c+up*.09),.60,.06,white,tilt,64); disc(*(c+up*.13),.25,.05,m,tilt,48)
    for i in range(10): a = .5+i*.5; p = c+up*.13+rt*(.43*math.cos(a))+(up.cross(rt))*(.43*math.sin(a)); disc(*p,.095,.03,dk,tilt,24)
    for sx in (-1,1): box(sx*.42,.42,1.42,.12,.5,.3,m,.05)
    pts = [(-1.05,.42,1.62),(-.7,.42,1.78),(0,.42,1.86),(.7,.42,1.78),(1.05,.42,1.62)]; tube(pts,.17,m,taper=[1.1,.95,.9,.95,1.1])
    for sx in (-1,1): o = lathe([(.2,-.3),(.4,-.28),(.42,-.12),(.3,.05),(.18,.16)], m, 48); o.location = (sx*1.12,.42,1.54); o.rotation_euler = (0,sx*-.12,0)
    shoot(s, 'telephone', (1.6,-9,4.2), (0,.1,.98), 78, 1700)

def frame():                                                                                               # the notice board's frame; its cork is kraft paper
    s = reset(); m = mat(.42,.5,0,.12)
    for sz in (-1,1): box(0,0,sz*1.85,5.44,.24,.24,m,.04)
    for sx in (-1,1): box(sx*2.6,0,0,.24,.24,3.5,m,.04)
    shoot(s, 'frame', (.9,-13,.6), (0,0,0), 72, 1900)

def coins():
    s = reset(); random.seed(5); m = mat(.72,.25,1.)
    for i in range(11): z = i*.17; o = lathe([(1.0,0),(1.06,.02),(1.06,.13),(1.0,.15),(.93,.15),(.92,.12),(.05,.12)], m, 90, lambda k,q: 1+.012*(k%2)); o.location = (random.uniform(-.05,.05),random.uniform(-.05,.05),z)
    shoot(s, 'coins', (1.0,-8.6,4.0), (0,0,.95), 76, 1000)

def stopwatch():
    s = reset(); m, face, ink = mat(.7,.18,1.), mat(.95,.6), mat(.01,.5); R = (math.pi/2,0,0)
    o = lathe([(1.2,-.2),(1.42,-.12),(1.45,.05),(1.38,.18),(1.24,.2),(1.2,.12),(.02,.12)], m, 128); o.rotation_euler = R; disc(0,-.13,0,1.21,.03,face,R,96)
    for i in range(60): a = i*math.pi/30; r = 1.08; L = .16 if i%5==0 else .07; box(r*math.sin(a),-.155,r*math.cos(a),.045 if i%5==0 else .02,.02,L,ink,0,(0,a,0))
    disc(0,-.19,0,.09,.05,m,R,32)                                                                          # no hand: the film draws it, so it can run
    disc(0,0,1.62,.15,.42,m,(0,0,0),32); disc(0,0,1.88,.25,.2,m,(0,0,0),32); o = tube([(.0,0,1.95),(.36,0,2.15),(0,0,2.55),(-.36,0,2.15)],.055,m,cyclic=True)
    for sx in (-1,): disc(sx*1.1,0,1.1,.12,.34,m,(0,sx*math.pi/4,0),24)
    shoot(s, 'stopwatch', (1.1,-9.2,.8), (0,0,.42), 72, 1200)

def lamp():
    s = reset(); m, dk, bulb = mat(.10,.3), mat(.02,.4), mat(1.,.2); lathe([(.8,0),(.86,.03),(.86,.12),(.7,.2),(.1,.26)], m, 96)
    rod((0,0,.2),(-.55,0,1.75),.06,m); rod((-.55,0,1.75),(.45,0,2.85),.06,m); disc(-.55,0,1.75,.13,.2,dk,(math.pi/2,0,0),24); disc(.45,0,2.85,.11,.2,dk,(math.pi/2,0,0),24)
    o = lathe([(.72,-.75),(.74,-.73),(.62,-.4),(.36,-.08),(.2,.08),(.16,.2),(.04,.24)], m, 96); o.location = (.72,0,2.72); o.rotation_euler = (0,-.5,0)
    b = lathe([(.02,-.72),(.25,-.62),(.3,-.45),(.2,-.25)], bulb, 48); b.location = (.72,0,2.72); b.rotation_euler = (0,-.5,0)
    shoot(s, 'lamp', (1.2,-10,2.4), (.15,0,1.5), 74, 1300)

def ring3(R, r, m, loc=(0,0,0), rot=(math.pi/2,0,0), sc=(1,1,1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=96, minor_segments=20); o = bpy.context.object; o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.data.materials.append(m); o.location = loc; o.rotation_euler = rot; o.scale = sc; return o

def engine():                                                                                              # the flywheel is shot apart, so that it can turn
    s = reset(); body, dk, steel, brass = mat(.12,.35), mat(.03,.4), mat(.7,.2,1.), mat(.5,.25,1.)
    box(0,0,-1.35,5.2,1.7,.32,dk,.06); box(0,0,-1.08,4.7,1.4,.24,body,.05)
    R = (0,math.pi/2,0); o = lathe([(.02,-1.35),(.55,-1.3),(.76,-1.12),(.8,-1.05),(.8,1.05),(.76,1.12),(.55,1.3),(.02,1.35)], body, 96); o.rotation_euler = R; o.location = (-.75,0,.05)
    for x in (-1.45,-.75,-.05): ring3(.815,.05,brass,(x,0,.05),(0,math.pi/2,0))
    for x in (-1.5,0): box(x,0,-.72,.36,1.1,.62,dk,.04)
    lathe([(.24,.7),(.24,1.75),(.34,1.8),(.36,2.05),(.27,2.1),(.02,2.1)], dk, 64).location = (-1.55,0,0); lathe([(.3,.75),(.3,.95),(.22,1.12),(.05,1.22)], brass, 64).location = (-.45,0,0)
    disc(-1.0,-.83,.15,.3,.1,mat(.93,.5),(math.pi/2,0,0),48); ring3(.3,.045,brass,(-1.0,-.87,.15)); rod((-1.0,-.93,.15),(-.86,-.93,.32),.02,dk)
    rod((.5,-.35,.05),(1.55,-.35,.05),.09,steel); box(1.62,-.35,.05,.3,.3,.36,steel,.04); box(1.9,0,-.55,.5,.9,.9,body,.05); disc(1.9,-.3,-.02,.2,.9,steel,(math.pi/2,0,0),32)
    shoot(s, 'engine', (.7,-11,1.9), (0,0,.22), 62, 1700)

def wheel():
    s = reset(); m, st = mat(.10,.35), mat(.65,.22,1.); ring3(1.5,.17,m); ring3(1.5,.1,st,(0,-.12,0)); disc(0,0,0,.33,.4,m,(math.pi/2,0,0),48); disc(0,-.2,0,.16,.12,st,(math.pi/2,0,0),32)
    for i in range(6): a = i*math.pi/3+.2; rod((.25*math.cos(a),0,.25*math.sin(a)),(1.42*math.cos(a),0,1.42*math.sin(a)),.075,m)
    shoot(s, 'wheel', (0,-9.5,0), (0,0,0), 82, 1300)

def cog():
    s = reset(); m = mat(.45,.3,1.); n = 14; p = []
    for i in range(n):
        for da,r in ((-.13,1.36),(-.085,1.68),(.085,1.68),(.13,1.36)): a = 2*math.pi*(i/n)+da*1.05; p.append((r*math.cos(a), r*math.sin(a)))
    o = extrude(p, .46, m, .035); ring3(1.02,.05,m,(0,-.23,0)); disc(0,-.1,0,.42,.6,m,(math.pi/2,0,0),48); disc(0,-.36,0,.2,.12,mat(.01,.6),(math.pi/2,0,0),40)
    for i in range(5): a = i*2*math.pi/5+.3; disc(.72*math.cos(a),-.2,.72*math.sin(a),.16,.1,mat(.01,.7),(math.pi/2,0,0),32)
    shoot(s, 'cog', (.5,-9.5,.5), (0,0,0), 82, 1500)

def lens():                                                                                                # no glass: the hole is left open, to look through
    s = reset(); st, wood = mat(.7,.2,1.), mat(.09,.35); ring3(1.0,.11,st,(0,0,.75)); a = -math.pi/2+.55
    d = Vector((math.cos(a),0,math.sin(a))); c = Vector((0,0,.75)); rod(tuple(c+d*1.08),tuple(c+d*1.45),.09,st); p = [tuple(c+d*k) for k in (1.42,1.75,2.3,2.8,3.05)]; tube(p,.17,wood,taper=[.75,1.05,1.0,1.15,.8])
    shoot(s, 'lens', (.2,-10,.2), (.75,0,-.25), 74, 1300)

def pin():
    s = reset(); m, st = mat(.42,.22), mat(.8,.15,1.); o = lathe([(.02,1.15),(.5,1.12),(.56,1.02),(.5,.92),(.3,.8),(.25,.45),(.3,.2),(.62,.08),(.68,-.02),(.62,-.1),(.05,-.12)], m, 72); o.rotation_euler = (.35,.42,0)
    q = lathe([(.055,-.1),(.05,-1.0),(.004,-1.35)], st, 24); q.rotation_euler = (.35,.42,0); shoot(s, 'pin', (0,-9,1.4), (0,0,-.05), 100, 1300)

def scissors():
    s = reset(); st, dk = mat(.7,.18,1.), mat(.03,.35)
    for sx in (-1,1):
        th = .30*sx; o = extrude([(-.13,-.2),(.16,-.25),(.17,.6),(.02,3.0),(-.06,3.0),(-.15,.7)][::1] if sx>0 else [(.13,-.2),(-.16,-.25),(-.17,.6),(-.02,3.0),(.06,3.0),(.15,.7)][::-1], .09, st, .02); o.rotation_euler = (0,th,0); o.location = (0,-.05*sx,0)
        c = Vector((-math.sin(th),0,-math.cos(th))); rod(tuple(c*.15),tuple(c*.95+Vector((-.05*sx,0,0))),.12,dk); ring3(.46,.12,dk,tuple(c*1.45+Vector((-.12*sx,0,0))),(math.pi/2,0,0),(.8,1.15,1))
    disc(0,-.13,0,.13,.08,st,(math.pi/2,0,0),32); shoot(s, 'scissors', (.4,-11,.5), (0,0,.55), 72, 1300)

def books():                                                                                               # diaries: other days' work, waiting to be read
    s = reset(); random.seed(8); page = mat(.85,.8); z = 0
    for i in range(9):
        w,d,h = random.uniform(2.5,3.1), random.uniform(1.9,2.2), random.uniform(.24,.42); a = random.uniform(-.13,.13); x = random.uniform(-.14,.14); c = mat(random.choice((.03,.08,.2,.42)),.55,0,.08)
        box(x,.04,z+h/2,w-.1,d-.1,h-.08,page,.0,(0,0,a)); box(x,0,z+.03,w,d,.06,c,.02,(0,0,a)); box(x,0,z+h-.03,w,d,.06,c,.02,(0,0,a)); q = box(x+math.sin(a)*(d/2),-math.cos(a)*(d/2)+.0,z+h/2,w,.07,h,c,.03,(0,0,a)); z += h
        box(x+math.sin(a)*(d/2+.04),-math.cos(a)*(d/2+.04),z-h/2,.7,.012,h*.45,page,.0,(0,0,a))
    shoot(s, 'books', (2.2,-9.5,4.2), (0,0,1.38), 70, 1400)

for f in WANT or ['typewriter','hat','telephone','frame','coins','stopwatch','lamp','engine','wheel','cog','lens','pin','scissors','books']: globals()[f]()
