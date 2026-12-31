"""The background: a slow lo-fi band in a sunny greenhouse. Warm electric piano, pads, round bass, brushed drums, a little kalimba, tape wobble.
It is meant to be forgotten. It follows the film only in big gestures: it thins out, it breathes in ("hush" cues), it ends.
usage: python lofi.py cues.json out.wav [seed]      writes out.band.wav (music) and out.foley.wav (soft paper sounds) for narrate.py to mix"""
import sys, json, numpy as np
from functools import lru_cache
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve
from scipy.io import wavfile
SR = 48000; C = json.load(open(sys.argv[1])); TOTAL = C['total']; N = int((TOTAL + .5) * SR); SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 7; rng = np.random.default_rng(SEED)
BPM = 74; BEAT = 60 / BPM; BAR = 4 * BEAT; SWING = .17                       # how late the off-beat sixteenths fall, in sixteenths
f0 = lambda m: 440 * 2 ** ((m - 69) / 12); T = lambda d: np.arange(int(d * SR)) / SR
def filt(x, lo=None, hi=None, order=2, axis=0): return sosfilt(butter(order, *(([lo, hi], 'band') if lo and hi else (lo, 'high') if lo else (hi, 'low')), fs=SR, output='sos'), x, axis=axis)
def add(bus, t, x, g=1., pan=0.):
    i = max(0, int(t * SR)); x = x[:max(0, N - i)]
    if len(x): bus[i:i+len(x), 0] += x * g * np.cos((pan + 1) * np.pi / 4); bus[i:i+len(x), 1] += x * g * np.sin((pan + 1) * np.pi / 4)
fade = lambda x, a=.004, r=.05: x * np.minimum(1, np.arange(len(x)) / (a * SR)) * np.minimum(1, np.arange(len(x))[::-1] / (r * SR))

# INSTRUMENTS -----------------------------------------------------------------------------------------------------------
@lru_cache(None)
def keys(m, d, soft):                                                         # electric piano: a sine bent by a sine, softer when played softer
    t = T(d + .5); f = f0(m); i = (1.15 - .55 * soft) * np.exp(-t * 2.6) + .16; x = np.sin(2*np.pi*f*t + i * np.sin(2*np.pi*f*t)) + .035 * np.sin(2*np.pi*f*7*t) * np.exp(-t * 16)
    return fade(x * np.exp(-t * (.75 + (m - 48) * .018)), .006, .45)
@lru_cache(None)
def pad(m, d):
    t = T(d + 1.6); x = sum(np.sin(2*np.pi*f0(m)*k*(1+c)*t + k*7*c*100) / k ** 2.1 for k in range(1, 6) for c in (-.0021, .0004, .0024)); return x / 3 * np.minimum(1, t / 1.4) * np.minimum(1, t[::-1] / 1.6)
@lru_cache(None)
def bass(m, d): t = T(d); f = f0(m); return fade(np.tanh(1.3 * (np.sin(2*np.pi*f*t) + .22 * np.sin(4*np.pi*f*t) * np.exp(-t * 5))) * np.exp(-t * 1.1), .012, .09)
@lru_cache(None)
def kalimba(m): t = T(1.9); f = f0(m); return fade(np.sin(2*np.pi*f*t) * np.exp(-t * 3.4) + .10 * np.sin(2*np.pi*f*5.4*t) * np.exp(-t * 22), .003, .3)
def kick(): t = T(.34); return fade(np.sin(2*np.pi*(47*t + 5.2*(1 - np.exp(-t*26))/2.6*.8)) * np.exp(-t * 11), .003)
def brush(): t = T(.26); return filt(rng.normal(0, 1, len(t)), 260, 2600) * np.minimum(1, t / .012) * np.exp(-t * 17) * .8 + .22 * np.sin(2*np.pi*182*t) * np.exp(-t * 26)
def hat(d=.05): t = T(d * 2.2); return filt(rng.normal(0, 1, len(t)), 5200, 9000) * np.minimum(1, t / .004) * np.exp(-t / d * 2.4)

# HARMONY: (root, voicing) for each bar. Everything floats on major sevenths and ninths; nothing ever quite lands.
A = [(41, (57, 60, 64, 67)), (40, (55, 59, 62, 67)), (38, (57, 60, 64, 65)), (36, (55, 59, 62, 64))]        # Fmaj9  Em7  Dm9  Cmaj9
B = [(45, (55, 59, 60, 64)), (41, (57, 60, 64, 67)), (36, (55, 59, 62, 64)), (43, (57, 60, 62, 65))]        # Am9  Fmaj9  Cmaj9  G9sus
D = [(38, (57, 60, 64, 65)), (43, (57, 59, 64, 65)), (36, (55, 59, 62, 67)), (45, (55, 59, 62, 64))]        # Dm9  G13  Cmaj9  Am11
TUNES = {id(A): [[(1.5, 76, 1), (2.5, 74, .8), (3.25, 72, .9), (6.5, 71, .8), (7.5, 74, 1), (10, 72, .9), (11.5, 69, .7), (13, 67, .9), (14.5, 71, .7)], [(.5, 72, .8), (2, 76, 1), (3.5, 79, .8), (6, 74, .9), (9.5, 72, .8), (10.5, 69, .8), (13.5, 71, .9)]],
         id(B): [[(1, 71, .9), (2.5, 72, .9), (3.5, 76, .8), (6, 72, .8), (7.5, 69, .8), (9.5, 71, .9), (10.5, 74, .9), (13.5, 72, .8), (14.5, 69, .7)]], id(D): [[(1.5, 69, .8), (2.5, 72, .9), (5.5, 71, .9), (6.5, 69, .7), (9, 67, .9), (10.5, 71, .8), (13, 72, .9), (15, 74, .7)]]}
FORM = [A, A, B, A, D, D, B, A]                                               # four bars each
KEYS = [0, 0, 0, 0, 3, 3, 3, 3, -2, -2, -2, -2, 0, 0, 0, 0]                   # drifts to a new key every four phrases or so
FORM = FORM[(SEED - 7) % 8:] + FORM[:(SEED - 7) % 8]; KEYS = [k + (SEED - 7) % 5 for k in KEYS]        # another seed, another tune by the same band
#         drums tune arp pad    who plays in each phrase; the first is the band waking up
LAYERS = [(0,0,0,1), (1,0,0,1), (1,1,0,1), (1,0,1,1), (1,1,0,1), (0,0,1,1), (1,0,0,1), (1,1,1,1)]

harm, soft, drum, pulse = (np.zeros((N, 2)) for _ in range(4)); jit = lambda s=.007: rng.normal(0, s)
for bar in range(int(TOTAL / BAR) + 1):
    ph = bar // 4; prog = FORM[ph % len(FORM)]; root, ch = prog[bar % 4]; k = KEYS[ph % len(KEYS)]; dr, tune, arp, pd = LAYERS[ph % len(LAYERS)]; t0 = bar * BAR; at = lambda b: t0 + (b + (SWING / 4 if round(b * 4) % 2 else 0)) * BEAT
    for i, m in enumerate(ch): add(harm, at(0) + i * .013 + jit(), keys(m + k, BAR * .8, .3), .17, -.3 + .2 * i)
    if ph and rng.random() < .85: b = rng.choice([1.5, 2.5, 2.75]); [add(harm, at(b) + i * .008 + jit(), keys(m + k, .9, .8), .075, -.3 + .2 * i) for i, m in enumerate(ch[1:])]
    if pd: [add(soft, t0 - .5, pad(m + k + (12 if i < 2 else 0), BAR), .06, (-.6, .5, -.2, .6)[i]) for i, m in enumerate(ch)]
    if ph: add(harm, at(0) + jit(), bass(root + k, BEAT * 1.6), .17); add(harm, at(2.5) + jit(), bass(root + k + (7 if bar % 2 else 0), BEAT * 1.1), .12)
    if arp: [add(soft, at(b) + jit(), kalimba(ch[[0, 2, 1, 3, 2, 1][i]] + 12 + k), .06, -.5 + .2 * i) for i, b in enumerate((.5, 1.25, 2, 2.75, 3.25, 3.75)) if rng.random() < .8]
    if dr:
        for b, g in ((0, 1), (2.5, .75), (1.75, .35)):
            if g > .5 or rng.random() < .4: x = kick(); add(drum, at(b) + jit(.004), x, .21 * g); add(pulse, at(b), np.exp(-T(.3) * 12), g)
        for b in (1, 3): add(drum, at(b) + .012 + jit(.005), brush(), .11 * rng.uniform(.85, 1.1), .08)
        for i in range(8): add(drum, at(i * .5) + (SWING * BEAT / 2 if i % 2 else 0) + jit(.005), hat(.06 if i % 2 else .035), (.030 if i % 2 else .018) * rng.uniform(.7, 1.2), .3)
    if tune and bar % 4 == 0: L = TUNES[id(prog)]; [add(soft, t0 + b * BEAT + jit(.012), kalimba(m + k), .13 * g, rng.uniform(-.25, .35)) for b, m, g in L[(ph // 2) % len(L)] if t0 + b * BEAT < TOTAL - 6]

# THE ROOM AND THE TAPE -------------------------------------------------------------------------------------------------
def reverb(x, d=2.4, tone=3200): n = int(d * SR); ir = np.stack([filt(rng.normal(0, 1, n), 180, tone) for _ in range(2)], 1) * np.exp(-np.arange(n) / SR * 3.1)[:, None]; ir /= np.sqrt((ir ** 2).sum(0)); return fftconvolve(x, ir, axes=0)[:N]
q = int(BEAT * .75 * SR); echo = soft.copy(); echo[q:] += .33 * soft[:-q, ::-1]; echo[2*q:] += .14 * soft[:-2*q]
dip = 1 - .22 * np.minimum(1, pulse); mus = harm * dip + echo * dip + drum; mus += .30 * reverb(harm * .6 + echo + drum * .25)
t = np.arange(N) / SR; wob = t + .0011 * np.sin(2*np.pi*.43*t) + .0005 * np.sin(2*np.pi*.17*t + 1) + .00007 * np.sin(2*np.pi*6.1*t); mus = np.stack([np.interp(wob - .002, t, mus[:, i]) for i in (0, 1)], 1)   # wow and flutter
breeze = filt(np.cumsum(rng.normal(0, 1, (N, 2)), 0), 220, 1500); breeze *= (.5 + .5 * np.sin(2*np.pi*t/17) * np.sin(2*np.pi*t/7.3 + 1))[:, None]; mus += breeze / breeze.std() * .0016
mus = filt(mus, 45, 7000); mus = mus + .5 * filt(mus, 500, 2200);          # a little warmth where small speakers can find it
mus = np.tanh(mus * 1.5)
env = np.ones(N)                                                              # hushes: the band breathes in, and the tape goes dull for a moment
for kind, at, v in C['cues']:
    if kind == 'hush': a, b = int(max(0, at - .25) * SR), int(min(TOTAL, at + v) * SR); r1, r2 = int(.45 * SR), int(1.1 * SR); w = np.ones(N); w[a:a+r1] = np.linspace(1, 0, len(w[a:a+r1])); w[a+r1:b] = 0; w[b:b+r2] = np.linspace(0, 1, r2)[:len(w[b:b+r2])]; env = np.minimum(env, w)
dull = filt(mus, None, 420); mus = mus * env[:, None] + dull * (1 - env[:, None]) * .55
z = int(4.5 * SR); mus[-z:] *= np.linspace(1, 0, z)[:, None] ** 1.4; mus[:int(1.5*SR)] *= np.linspace(0, 1, int(1.5*SR))[:, None]; mus *= .11 / np.sqrt(np.mean(mus ** 2))

# PAPER: only the hands you would really hear, far away and rounded off. No ticks, scratches or bells.
fx = np.zeros((N, 2)); LOUD = dict(paste=.10, slide=.30, page=.42, thud=.34, stamp=.5, shuffle=.12, flip=.10); last = -9
for kind, at, v in C['cues']:
    if kind not in LOUD or (kind in ('paste', 'flip') and at - last < .3): continue
    g, p = LOUD[kind] * min(1, v), rng.uniform(-.35, .35)
    if kind in ('slide', 'page', 'shuffle'): d = .5; x = filt(rng.normal(0, 1, int(d * SR)), 300, 1500) * np.sin(np.pi * T(d) / d) ** 2 * .3
    else: x = filt(rng.normal(0, 1, int(.12 * SR)), 180, 1300) * np.exp(-T(.12) * 45) * .6; x[:int(.12*SR)] += np.sin(2*np.pi*105*T(.12)) * np.exp(-T(.12) * 38) * (.8 if kind in ('thud', 'stamp') else .25)
    add(fx, at, fade(x, .002, .02), g, p); last = at
fx = filt(fx + .25 * reverb(fx, 1.2, 1500), None, 1800)
for stem, x in (('band', mus), ('foley', fx)): wavfile.write(sys.argv[2].replace('.wav', f'.{stem}.wav'), SR, (np.clip(x, -1, 1) * 32767).astype('int16'))
def share(x, lo, hi): return float((filt(x, lo, hi) ** 2).mean() / (x ** 2).mean())
print('music %.0f s, peak %.2f, energy above 2 kHz %.2f%% | paper sounds kept %d of %d' % (N / SR, np.abs(mus).max(), 100 * share(mus, 2000, 12000), sum(k in LOUD for k, _, _ in C['cues']), len(C['cues'])))
