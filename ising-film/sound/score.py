"""Foley and a small paper-shop band, both driven by the film's own cue sheet.
usage: python score.py cues.json evidence.json out.wav"""
import sys, json, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR = 48000; C = json.load(open(sys.argv[1])); EV = json.load(open(sys.argv[2])); N = int((C['total']+.5)*SR); rng = np.random.default_rng(5)
fx, mus = np.zeros((N,2)), np.zeros((N,2)); scene = {n:(a,a+d) for n,a,d,_ in C['scenes']}; HOLD = {n:h for n,_,_,h in C['scenes']}
def add(bus, t, x, gain=1., pan=0.):
    i = int(t*SR); x = x[:max(0,N-i)]
    if i >= 0 and len(x): bus[i:i+len(x),0] += x*gain*np.cos((pan+1)*np.pi/4); bus[i:i+len(x),1] += x*gain*np.sin((pan+1)*np.pi/4)
T = lambda d: np.arange(int(d*SR))/SR
band = lambda x,lo,hi: sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
noise = lambda d: rng.normal(0,1,int(d*SR))
def slap(d=.09, lo=500, hi=5200, body=150): t = T(d); return band(noise(d),lo,hi)*np.exp(-t*70)*.9+np.sin(2*np.pi*body*t*(1-t*2))*np.exp(-t*55)*.5
def swish(d=.42, lo=700, hi=4200): t = T(d); return band(noise(d),lo,hi)*np.sin(np.pi*(t/d)**.6)**2*.42
def thud(f=78): t = T(.35); return np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*30))/30*2))*np.exp(-t*17)+slap(.35)*.45
def scratch(d): d = max(.15,float(d)); t = T(d); return band(noise(d),1900,7800)*(.35+.65*np.abs(np.sin(2*np.pi*(6.5*t+.4*np.sin(5*t)))))*np.minimum(1,np.minimum(t/.03,(d-t)/.04))*.17
def bell(f, d=1.1, g=(1,.42,.2,.1), r=(1,2.76,5.4,8.9)): t = T(d); return sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*(4+3*i)) for i,(a,k) in enumerate(zip(g,r)))*.4
def pluck(f, d=.9, bright=.5):                       # Karplus-Strong string
    n = round(SR/f-.5); b = rng.uniform(-1,1,n); b = np.convolve(np.r_[b,b],np.ones(5)/5,'same')[:n]*(1-bright)+b*bright; m = int(d*SR); y = np.empty(m+n); y[:n] = b; k = n
    while k < m+n: e = min(n-1,m+n-k); y[k:k+e] = .497*(y[k-n:k-n+e]+y[k-n+1:k-n+1+e]); k += e
    y = y[:m]*np.minimum(1,(m-np.arange(m))/(.05*SR)); return y
penta = [0,2,4,7,9]; pin = 0
for kind,t,v in C['cues']:
    p = rng.uniform(-.35,.35)
    if kind == 'paste': add(fx,t,slap(body=rng.uniform(130,190)),.30*v,p)
    elif kind in ('slide','page'): add(fx,t-.03,swish(.55 if kind=='page' else .4),.42 if kind=='page' else .3,p)
    elif kind == 'thud': add(fx,t,thud(),.42,p*.4)
    elif kind == 'stamp': add(fx,t,thud(60),.72); add(fx,t+.012,slap(.12,300,2600,95),.55); add(fx,t+.2,slap(.06,900,6000,300),.12)
    elif kind == 'scratch': add(fx,t,scratch(v if v>.12 else .3),1.,p)
    elif kind == 'tick': add(fx,t,slap(.03,2500,9000,900),.20,p)
    elif kind == 'flip': add(fx,t,slap(.05,1200,7000,420),.30,0)
    elif kind == 'clink': [add(fx,t+a+.55,bell(f,.5,(1,.7,.4,.3),(1,1.51,2.63,3.9)),.10,q) for a,f,q in ((0,2350,-.3),(.07,2780,-.2),(.13,2510,.3),(.22,3050,.25))]
    elif kind == 'pin': n = pin; pin += 1; add(fx,t,bell(330*2**((12*(n//5)+penta[n%5])/12/1.9),.8),.17,np.sin(n*.9)*.5); add(fx,t,slap(.04,1500,8000,500),.10)
    elif kind == 'fire': d = 4.8; x = band(noise(d),120,900)*.10; k = rng.integers(0,len(x)-900,120); [x.__setitem__(slice(i,i+300), x[i:i+300]+band(noise(300/SR+1e-6),1500,8000)[:300]*np.exp(-np.arange(300)/60)*rng.uniform(.1,.7)) for i in k]; tt = T(d); add(fx,t,x*np.minimum(1,np.minimum(tt/.4,(d-tt)/.4)),.55)
    elif kind == 'steam': tt = T(v); add(fx,t,band(noise(v),2600,9000)*np.minimum(1,np.minimum(tt/.8,(v-tt)/.8))*.05,1.)
    elif kind == 'shuffle': [add(fx,t+a,slap(.05,900,6000,rng.uniform(200,340)),.09,rng.uniform(-.6,.6)) for a in np.sort(rng.uniform(0,v,46))]
    elif kind == 'fidget': [add(fx,t+a,slap(.03,1400,8000,rng.uniform(300,600)),.055,rng.uniform(-.7,.7)) for a in rng.uniform(0,1.1,int(26*v))]
    elif kind == 'creep': tt = T(v); f = 220*2**(tt/v*1.0); add(fx,t,np.sin(2*np.pi*np.cumsum(f)/SR)*(.6+.4*np.sin(2*np.pi*5.5*tt))*np.minimum(1,np.minimum(tt/.5,(v-tt)/.3))*.045)
    elif kind == 'splat': tt = T(.3); add(fx,t,band(noise(.3),150,1500)*np.exp(-tt*14),.75); add(fx,t+.02,np.sin(2*np.pi*(190-260*tt)*tt)*np.exp(-tt*16),.42)

# THE BAND: pizzicato, upright bass, brushes. Each scene decides who plays. The harmony never fully resolves, because neither does the story.
B = .5; note = lambda m: 440*2**((m-69)/12)
CH = [(48,[60,64,67,71]),(45,[60,64,67,69]),(50,[62,65,69,72]),(43,[59,62,65,69])]; RIFF = [0,2,1,3,2,1,3,2]
PLAY = dict(magnet=(1,0,0),title=(1,1,1),crowd=(1,1,1),dimensions=(1,1,1),circle=(.8,.6,0),claim=(1,1,1),stakes=(1,1,1),homework=(.55,1,0),syllogism=(1,1,.8),close=(.9,.7,0),
    price=(.9,1,0),balance=(.8,1,.6),sum=(1,1,1),walls=(1,1,1),loops=(.9,.8,0),pull=(.8,.6,0),snap=(.8,.8,.5),shadows=(.9,.6,0),recipe=(1,1,1),test=(1,1,.8),zoom=(.7,.5,0))          # the long cut
SHIFT = dict(balance=5,sum=-2,walls=3,loops=-4,pull=5,snap=-2,shadows=3,recipe=0,test=5,zoom=-4); FIGURE = dict(price=[0,1,2,3,2,1,2,1],balance=[3,2,0,2,3,2,1,0],loops=[0,2,3,2,0,2,3,1],pull=[0,3,2,3,1,3,2,3],shadows=[3,1,2,0,3,1,2,1],zoom=[0,1,0,2,0,1,0,3])   # six minutes needs more than one tune
HUSH = dict(sum=[(12.9,14.2)],snap=[(5.7,7.6)],balance=[(14.9,15.9)])          # breaths before the stamp, after the snap, as the balance tips
def who(t):
    for n,(a,b) in scene.items():
        if a <= t < b:
            u = t-a                                                              # film time -> scene time, as in scenes.js
            for h,e in HOLD[n]:
                if u <= h: break
                u = max(h,u-e)
                if u == h: break
            return n,u
    return None,0
heat = np.array([x['m'] for x in EV['heat']])
for k in range(int(C['total']/(B/2))):
    t = k*B/2; n,u = who(t)
    if n is None: continue
    piz,bas,bru = PLAY[n]; root,ch = CH[(k//16)%4]; sh = SHIFT.get(n,0); root,ch = root+(sh if sh < 5 else sh-12),[c+sh for c in ch]; m = ch[FIGURE.get(n,RIFF)[k%8]]; sw = (.045 if k%2 else 0)+rng.normal(0,.004); wob = 0
    if any(a < u < b for a,b in HUSH.get(n,())): continue
    if n == 'magnet' and u >= 5.45: continue                                     # the music dies with the magnet
    if n == 'dimensions' and 10.7 < u < 12.2: continue                           # a held breath before "82"
    if n == 'syllogism' and 9.3 < u < 10.6: continue                             # …and before the stamp lands
    if n == 'crowd' and u > 9.9:                                                 # agreement falls apart: the band loses its place as the real magnetisation does
        dis = 1-heat[min(len(heat)-1,int((u-9.9)*7.2))]; wob = dis; m += int(round(rng.normal(0,3.2*dis))); sw += rng.normal(0,.05*dis); piz *= 1-.35*dis; bru *= 1-dis; bas *= 1-.7*dis
    if n == 'close' and u > 9.6: piz,bas,bru = 0,0,0
    if piz and (k%8 in (0,2,3,5,6) or (n in ('stakes','claim','title') and k%2==0)): add(mus,max(0,t+sw),pluck(note(m),.8,.45),.26*piz*(1 if k%4==0 else .78),-.25+.1*(k%5))
    if bas and k%4 == 0: add(mus,max(0,t+rng.normal(0,.03*wob)),pluck(note(root+(7 if k%8==4 else 0)-12),1.0,.08),.85*bas)
    if bru and k%4 == 2: d = .11; add(mus,t+.01,band(noise(d),2500,9000)*np.exp(-T(d)*34),.055*bru,.2)
    if n in ('stakes','circle') and k%8 == 0: add(mus,t,bell(note(ch[(k//8)%4]+12),1.8),.085,.4)
t0 = scene['title'][0]; [add(mus,t0+.9+i*.012,pluck(note(m),1.6,.6),.3,-.3+.15*i) for i,m in enumerate((48,55,60,64,67))]
s,e = scene['magnet']; [add(mus,s+7.95+i*.62,pluck(note(m),1.4,.3),.32) for i,m in enumerate((60,59,55))]   # three lonely notes
s,e = scene['close']; [add(mus,s+10.95+i*.05,pluck(note(m),3.6,.4),.34,-.3+.15*i) for i,m in enumerate((43,55,59,62,65,72))]; add(mus,s+11.35,bell(note(84),3),.12)  # an unanswered chord: G7sus, left hanging
def room(x, g):                                      # a small wooden room
    y = x.copy()
    for d,a in ((.011,.30),(.019,.24),(.031,.19),(.047,.14),(.071,.10),(.103,.06)): i = int(d*SR); y[i:] += g*a*x[:-i,::-1]
    return y
hiss = np.stack([band(rng.normal(0,1,N),300,6000) for _ in range(2)],1)*.0016; mix = room(mus,1.)*.78+room(fx,.7)*.95+hiss
f = np.ones(N); q = int(1.6*SR); f[-q:] = np.linspace(1,0,q)**1.5; mix *= f[:,None]; k = .89/np.abs(mix).max()
for stem,x in (('band',room(mus,1.)*.78+hiss),('foley',room(fx,.7)*.95)): wavfile.write(sys.argv[3].replace('.wav',f'.{stem}.wav'),SR,(np.clip(x*f[:,None]*k*1.3,-1,1)*32767).astype('int16'))   # for the narrator to duck separately
mix = np.tanh(mix/np.abs(mix).max()*1.5)/np.tanh(1.5)*.89
wavfile.write(sys.argv[3],SR,(mix*32767).astype('int16')); print('seconds',N/SR,'rms',mix.std().round(4),'clipped',int((np.abs(mix)>.999).sum()))
for n,(a,b) in scene.items(): x = mix[int(a*SR):int(b*SR)]; print('%-11s rms %.3f peak %.2f'%(n,x.std(),np.abs(x).max()))
