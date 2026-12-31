"""The world of the film. Five things, and every act is written in these words:
Step (a machine), Result (a glowing dot), Plan (machines in a row), Tree (every plan that could happen) and Board."""
import json, os, hashlib, wave
from contextlib import contextmanager
import numpy as np
from manim import *

HERE = os.path.dirname(os.path.abspath(__file__)); WORK = os.environ.get('WORK', '.')
SCRIPT = json.load(open(f'{HERE}/script.json'))
if 'SCRIPT' in os.environ: SCRIPT.update(json.load(open(os.environ['SCRIPT'])))          # a longer film brings its own lines, and may borrow these acts
FIXED, CHOSEN, SHARED, RESULT, DEAD = BLUE_C, RED_C, ManimColor(os.environ.get('SHARED', '#5CD0B3')), YELLOW_C, GREY_D       # one colour for each idea, all the way through
config.background_color = '#000000'
Tex.set_default(font_size=44)

def seconds(line):
    f = f"{WORK}/takes/{hashlib.md5(line.encode()).hexdigest()[:10]}.wav"
    if not os.path.exists(f): return .6 + len(line) * .062
    with wave.open(f) as w: return w.getnframes() / w.getframerate()

class Act(MovingCameraScene):
    """An act takes its timing from the narrator, and writes down when each line was spoken."""
    key = ''
    def setup(self): super().setup(); self.caps = []
    @property
    def now(self): return self.renderer.time
    @contextmanager
    def say(self, i, gap=.35):
        line = SCRIPT[self.key][i]; t0, d = self.now, seconds(line); self.caps.append([round(t0, 3), round(d, 3), line])
        def until(q): (t := t0 + d * q - self.now) > .02 and self.wait(t)
        yield type('Beat', (), dict(until=staticmethod(until), d=d, left=lambda s, q=1: max(.2, t0 + d * q - self.now)))()
        (t := t0 + d + gap - self.now) > .02 and self.wait(t)
    def tear_down(self): os.makedirs(f'{WORK}/acts', exist_ok=True); json.dump(dict(total=self.now, captions=self.caps), open(f'{WORK}/acts/{self.key}.json', 'w')); super().tear_down()
    def clear_stage(self, t=.6, keep=()): self.play(*[FadeOut(m) for m in self.mobjects if m not in keep and m is not self.camera.frame], run_time=t)

def tint(c, q=.2): return interpolate_color(ManimColor('#000000'), ManimColor(c), q)
def glow(p, c=RESULT, r=.09, k=1.): return VGroup(*[Circle(r * s, stroke_width=0, fill_color=c, fill_opacity=o * k) for s, o in ((3.6, .07), (2.5, .12), (1.7, .22), (1, 1))]).move_to(p)
def ss(u): u = np.clip(u, 0, 1); return u * u * (3 - 2 * u)

class Step(VGroup):
    """A machine: something goes in on the left, one job is done, something comes out on the right."""
    def __init__(self, name, color=FIXED, w=1.35, h=1.1, size=42):
        super().__init__(); self.color_ = color; self.body = RoundedRectangle(corner_radius=.15, width=w, height=h, stroke_color=color, stroke_width=3.5, fill_color=tint(color), fill_opacity=1)
        self.ports = VGroup(*[Circle(.06, stroke_width=0, fill_color=color, fill_opacity=1).move_to(self.body.get_edge_center(s)) for s in (LEFT, RIGHT)]); self.name_ = Tex(name, font_size=size) if name else VGroup(); self.name_.width > w - .2 and self.name_.set(width=w - .2); self.add(self.body, self.ports, self.name_); self.set_z_index(5)
    def hot(self, q): self.body.set_fill(tint(self.color_, .2 + .45 * q), 1).set_stroke(width=3.5 + 3 * q)
    @property
    def inn(self): return self.body.get_left()
    @property
    def out(self): return self.body.get_right()

def bez(a, b, c, d, u): v = 1 - u; return v**3 * a + 3 * v * v * u * b + 3 * v * u * u * c + u**3 * d
def through(p, m, q, u):                                   # from p, in at one side of machine m, out at the other, and on to q
    a, b = m.inn, m.out; k = RIGHT * .45
    return bez(p, p + k, a - k, a, u / .46) if u < .46 else a + (b - a) * (u - .46) / .08 if u < .54 else bez(b, b + k, q - k, q, (u - .54) / .46)

class Flats(VGroup):
    """Thirty results on their way through a plan. One number, s, says how far they have got: machine k works while s goes from k to k + 1."""
    N, KEPT, BEST = 30, 12, 5
    def __init__(self, plan, seed):
        super().__init__(); r = np.random.default_rng(seed); self.plan = plan; n = self.N; self.rent, self.score = r.random(n), .12 + .88 * r.random(n); order = np.argsort(self.rent); self.kept = np.zeros(n, bool); self.kept[order[:self.KEPT]] = True
        self.slot = {i: j for j, i in enumerate(np.flatnonzero(self.kept))}; best = sorted(self.slot, key=lambda i: -self.score[i]); self.rank = {i: j for j, i in enumerate(best)}; self.fall = r.random(n)
        self.dots = VGroup(*[Circle(.062, stroke_width=0, fill_opacity=0) for _ in range(n)]); self.halo = VGroup(*[Circle(.17, stroke_width=0, fill_color=RESULT, fill_opacity=0) for _ in range(self.BEST)]); self.stems = VGroup(*[Line(ORIGIN, UP * .01, stroke_width=2.5, stroke_opacity=0) for _ in range(self.KEPT)]); self.add(self.stems, self.halo, self.dots); self.put(0)
    def gap(self, k): return self.plan[k].out + RIGHT * (.675 if k < 4 else .8)
    def place(self, i, k):                                 # where dot i rests after machine k - 1, or None if it has left the plan
        if k == 0: return self.plan[0].get_center()
        c = self.gap(k - 1)
        if k <= 2: return c + np.array([(i % 5 - 2) * .17, (2.5 - i // 5) * .17, 0])
        if not self.kept[i] or (k == 5 and self.rank[i] >= self.BEST): return None
        j = self.slot[i]
        if k == 3: return c + np.array([(j % 3 - 1) * .19, (1.5 - j // 3) * .19, 0])
        if k == 4: return c + np.array([(j - 5.5) * .088, -.55 + 1.35 * self.score[i], 0])
        return c + UP * (.72 - .36 * self.rank[i])
    def tone(self, i, k): return WHITE if k < 2 else interpolate_color(GREEN_C, RED_C, ss(self.rent[i] * 1.5 - .1)) if k == 2 or not self.kept[i] else GREEN_C if k < 5 else RESULT
    def put(self, s):
        k = min(int(s), 4); f = s - k
        for j, m in enumerate(self.plan): m.hot(np.sin(np.pi * np.clip(f, 0, 1)) if j == k and 0 < s < 5 else 0)
        for i, d in enumerate(self.dots):
            u = ss(f * 1.5 - .5 * i / self.N); p, q = self.place(i, k), self.place(i, k + 1)
            if p is None: d.set_fill(opacity=0); continue
            if q is None:                                  # dropped: it goes in, and falls out of the bottom
                m = self.plan[k]; pos = through(p, m, m.out, min(u, .5)); g = max(0, u - .5) * 2; pos = pos + DOWN * (g * g * 4.2) + RIGHT * (self.fall[i] - .5) * g * 1.1; op = 1 - ss(g * 1.15)
            else: pos = through(p, self.plan[k], q, u) if k else bez(p, p + RIGHT * .5, q - RIGHT * .2, q, u); op = 1 if k else float(u > .02)
            d.move_to(pos).set_fill(self.tone(i, k if u < .5 else k + 1), op)
            if i in self.rank and self.rank[i] < self.BEST: self.halo[self.rank[i]].move_to(pos).set_fill(RESULT, .25 * ss((s - 4.5) * 2))
            if i in self.slot:
                h = ss((s - 3.62) * 4) * (1 - ss((s - 4.02) * 5)); L = self.stems[self.slot[i]]; base = np.array([pos[0], self.gap(3)[1] - .55, 0]); L.put_start_and_end_on(base, np.array([pos[0], max(pos[1], base[1] + .02), 0])); L.set_stroke(GREEN_C, opacity=.6 * h)
        return self
def run(flats, a, b, t, rf=linear): return UpdateFromAlphaFunc(flats, lambda m, q: m.put(a + (b - a) * q), run_time=t, rate_func=rf)

def Plan(names, x0=-5.9, dx=2.65, y=0, **o):
    P = VGroup(*[Step(n, **o).move_to([x0 + dx * i, y, 0]) for i, n in enumerate(names)]); P.wires = VGroup(*[Line(a.out, b.inn, stroke_width=2.5, color=GREY_D) for a, b in zip(P, P[1:])]); return P

class Tree(VGroup):
    """Every plan that could happen, when each result has three possible values. The root is in the middle, one ring for each step."""
    R = [0, .85, 1.62, 2.3, 2.9, 3.42]
    def __init__(self, depth=5, scale=1.):
        super().__init__(); self.depth, self.k = depth, scale; self.rings = VGroup()
        for d in range(1, depth + 1): self.rings.add(VGroup(*[Line(self.at(d - 1, i // 3), self.at(d, i), stroke_width=[0, 5, 3.6, 2.6, 1.9, 1.3][d], color=interpolate_color(WHITE, RED_C, [0, 0, .2, .4, .6, .8][d])) for i in range(3 ** d)]))
        self.add(self.rings)
    def at(self, d, i): a = PI / 2 - TAU * ((i + .5) / 3 ** d) + PI / 3; r = self.R[d] * self.k; return np.array([r * np.cos(a), r * np.sin(a), 0]) + (self.get_center() * 0)
    def trail(self, leaf, d): return [self.at(j, leaf // 3 ** (d - j)) for j in range(d + 1)]                 # the nodes from the root to one ending
    def under(self, branch): return VGroup(*[r[i] for d, r in enumerate(self.rings, 1) for i in range(3 ** d) if i // 3 ** (d - 1) == branch])
def poly(pts, **o): return VMobject(**o).set_points_as_corners(pts)

class Walker(VGroup):
    """Someone searching the tree. It leaves a thread behind it."""
    def __init__(self, pts, c): super().__init__(); self.c = c; self.thread = VMobject(stroke_color=c, stroke_width=5); self.head = glow(pts[0], c, .085); self.add(self.thread, self.head); self.pts = pts; self.set_z_index(8)
    def go(self, q, pts=None):
        P = np.array(pts if pts is not None else self.pts); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; x = q * L[-1]; j = min(np.searchsorted(L, x, 'right') - 1, len(P) - 2); u = (x - L[j]) / max(L[j + 1] - L[j], 1e-9); p = P[j] + (P[j + 1] - P[j]) * u
        self.thread.set_points_as_corners([*P[:j + 1], p + 1e-4]); self.head.move_to(p); return self
    def walk(self, a, b, t, rf=smooth): return UpdateFromAlphaFunc(self, lambda m, q: m.go(a + (b - a) * q), run_time=t, rate_func=rf)

def Board(w=1.3, h=.85, c=SHARED):
    B = VGroup(RoundedRectangle(corner_radius=.08, width=w, height=h, stroke_color=c, stroke_width=4, fill_color=tint(c, .25), fill_opacity=1)); r = np.random.default_rng(4)
    for i in range(6): B.add(Rectangle(width=w * .2, height=h * .24, stroke_width=0, fill_color=[WHITE, RESULT, c][i % 3], fill_opacity=.9).move_to(B[0].get_center() + np.array([(i % 3 - 1) * w * .28, (.5 - i // 3) * h * .42, 0])).rotate((r.random() - .5) * .3))
    return B.set_z_index(9)
def Cross(p, s=.2, c=CHOSEN, w=7): return VGroup(Line([-s, -s, 0], [s, s, 0]), Line([-s, s, 0], [s, -s, 0])).set_stroke(c, w).move_to(p).set_z_index(10)
def Tick(p, s=.22, c=GREEN_C, w=7): return poly([[-s, 0, 0], [-s * .3, -s * .7, 0], [s, s * .8, 0]], stroke_color=c, stroke_width=w).move_to(p).set_z_index(10)
