"""The world of the long film, in its own words:
Person and Crew (a lead and workers, joined by wires), Grid (rows speak, columns listen, a lit square can hear), Traffic (news on the wires),
Strip (a desk: the context), Land (every idea, with height for how good it is), Roads (who is still walking towards a closed road), Clockline (time you can zoom into)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{HERE}/../two-dependencies')
os.environ.setdefault('SCRIPT', f'{HERE}/script.json'); os.environ.setdefault('SHARED', '#6FDC8C')      # greener than in the short film, because here it stands beside blue
from world import *
ROOMS, RECIPE, BOARD, NEWS = ManimColor('#C58BE8'), FIXED, SHARED, RESULT
CLAUDE, ASTRA, GEMINI = ManimColor('#FF9E66'), GREY_A, PINK
PARTS = ['One desk', 'Who can hear whom', 'When does a recipe work?', 'The engine test', 'Why early news wins', 'The memory test', 'The bill', 'What to do with it']

def words(s, size=44, c=WHITE, at=None, **k): m = Tex(s, font_size=size, color=c, **k); return m if at is None else m.move_to([*at, 0][:3])
def star(n): return [(0, j) for j in range(1, n + 1)] + [(j, 0) for j in range(1, n + 1)]
def full(n): return [(i, j) for i in range(n + 1) for j in range(n + 1) if i != j]
def part(self, k):
    t = words(PARTS[k - 1], 76); row = VGroup(*[Square(.2, stroke_color=GREY_C, stroke_width=2, fill_color=NEWS, fill_opacity=float(i < k)) for i in range(8)]).arrange(RIGHT, buff=.12).next_to(t, DOWN, .55); row[:k - 1].set_fill(GREY_C)
    self.play(FadeIn(t, shift=UP * .2), FadeIn(row), run_time=.6); self.wait(1); self.play(FadeOut(t, shift=UP * .2), FadeOut(row), run_time=.5)
Act.part = part

class Person(VGroup):
    def __init__(self, name='', c=GREY_B, r=.34, lead=False):
        super().__init__(); self.c = ManimColor(WHITE if lead else c); self.r = r; self.body = Circle(r, stroke_color=self.c, stroke_width=4, fill_color=tint(self.c, .22), fill_opacity=1); self.add(self.body)
        if lead: self.add(Circle(r * 1.24, stroke_color=self.c, stroke_width=2))
        self.name_ = Tex(name, font_size=r * 125) if name else VGroup(); self.add(self.name_); self.set_z_index(6)
    def knows(self, c=NEWS): return self.body.animate.set_fill(tint(c, .75)).set_stroke(c)

class Crew(VGroup):
    """Seat 0 is the lead. The rest are workers."""
    def __init__(self, n=4, R=1.9, at=ORIGIN, r=.34, names=True, seats=None):
        super().__init__(); self.n = n; at = np.array([*at, 0][:3], float)
        self.seats = [np.array([*s, 0][:3], float) for s in seats] if seats else [at + R * np.array([np.cos(a), np.sin(a), 0]) for a in PI / 2 - TAU * np.arange(n + 1) / (n + 1)]
        self.heads = VGroup(*[Person(('L' if i == 0 else str(i)) if names else '', r=r, lead=i == 0).move_to(s) for i, s in enumerate(self.seats)]); self.add(self.heads); self.r = r
    def wire(self, i, j, c=WHITE, w=4, gap=1.3): a, b = self.seats[i], self.seats[j]; u = (b - a) / np.linalg.norm(b - a) * self.r * gap; return Line(a + u, b - u, color=c, stroke_width=w)
    def wires(self, pairs, c=WHITE, w=4): return VGroup(*[self.wire(i, j, c, w) for i, j in sorted({(min(p), max(p)) for p in pairs})])

class Traffic(VGroup):
    """News running along the wires for as long as it is on screen."""
    def __init__(self, wires, c, n=6, seed=1, speed=.8, r=.06):
        super().__init__(*[glow(ORIGIN, c, r) for _ in range(n)]); self.w = list(wires); self.g = np.random.default_rng(seed); self.p = [self.pick() for _ in range(n)]; self.u = np.arange(n) / n; self.v = speed * (.8 + .4 * self.g.random(n)); self.set_z_index(5); self.tick(0); self.add_updater(lambda m, dt: m.tick(dt))
    def pick(self): w = self.w[self.g.integers(len(self.w))]; a, b = w.get_start(), w.get_end(); return (a, b) if self.g.random() < .5 else (b, a)
    def tick(self, dt):
        for i, d in enumerate(self.submobjects):
            self.u[i] += dt * self.v[i]
            if self.u[i] >= 1: self.u[i] %= 1; self.p[i] = self.pick()
            a, b = self.p[i]; d.move_to(a + (b - a) * smooth(self.u[i]))

class Grid(VGroup):
    """Rows speak. Columns listen."""
    def __init__(self, n=4, cell=.72, at=ORIGIN, names=True, lead=True):
        super().__init__(); m = n + lead; self.m, self.s = m, cell; at = np.array([*at, 0][:3], float); self.at = at; self.lit = {}
        self.cells = VGroup(*[VGroup(*[Square(cell * .9, stroke_color=GREY_D, stroke_width=min(2, cell * 4), fill_color=GREY_E, fill_opacity=.75 if i == j else 0).move_to(self.spot(i, j)) for j in range(m)]) for i in range(m)]); self.add(self.cells)
        if names: L = lambda i: Person('L' if lead and i == 0 else str(i + 1 - lead), r=cell * .3, lead=lead and i == 0); self.rows = VGroup(*[L(i).move_to(self.spot(i, -1.05)) for i in range(m)]); self.cols = VGroup(*[L(i).move_to(self.spot(-1.05, i)) for i in range(m)]); self.add(self.rows, self.cols)
    def spot(self, i, j): h = (self.m - 1) / 2; return self.at + self.s * np.array([j - h, h - i, 0])
    def light(self, pairs, c, q=.9): return [self.cells[i][j].animate.set_fill(c, q) for i, j in pairs]
    def show(self, pairs, c, rest=0.):
        P = set(pairs); [self.cells[i][j].set_fill(c if (i, j) in P else GREY_E, .9 if (i, j) in P else rest) for i in range(self.m) for j in range(self.m) if i != j]; return self
    def dark(self): return [self.cells[i][j].animate.set_fill(GREY_E, 0) for i in range(self.m) for j in range(self.m) if i != j]
    def said(self, size=36): return VGroup(words('speaks', size, GREY_A).rotate(PI / 2).move_to(self.spot((self.m - 1) / 2, -1.9)), words('listens', size, GREY_A).move_to(self.spot(-1.9, (self.m - 1) / 2)))

KIND = [RED_C, BLUE_C, GREEN_C, GOLD_C]
class Strip(VGroup):
    """A desk with an end. Each cell is one old attempt, coloured by its kind."""
    def __init__(self, n=24, w=.46, at=ORIGIN):
        super().__init__(); at = np.array([*at, 0][:3], float); self.n, self.w = n, w; self.box = RoundedRectangle(corner_radius=.1, width=n * w + .18, height=w + .22, stroke_color=GREY_B, stroke_width=3).move_to(at)
        self.cells = VGroup(*[RoundedRectangle(corner_radius=.05, width=w * .84, height=w * .84, stroke_width=0, fill_opacity=0).move_to(at + RIGHT * (i - (n - 1) / 2) * w) for i in range(n)]); self.add(self.box, self.cells)
    def fill(self, kinds, k): [c.set_fill(KIND[kinds[i]] if i < len(kinds) else BLACK, float(np.clip(k - i, 0, 1)) if i < len(kinds) else 0) for i, c in enumerate(self.cells)]; return self
def urn(n, seed, kinds=4):                                 # each new attempt copies one that is already there, or one of four fresh ideas
    g = np.random.default_rng(seed); c = np.ones(kinds); out = []
    for _ in range(n): k = g.choice(kinds, p=c / c.sum()); c[k] += 1; out.append(int(k))
    return out

class Land(VGroup):
    """A landscape drawn as rows, back to front, so near hills hide far ones. The climbers really climb: a noisy step uphill each time."""
    HILLS = [(3.0, 1.0, 2.75, .8), (-3.2, -.7, 1.25, 1.0), (-1.0, 1.5, 1.0, .85), (.5, -1.7, 1.15, .8), (-4.6, 1.7, .8, .7), (4.6, -1.5, .9, .75)]; LEVEL = [(-1, BLUE_E), (.35, BLUE_D), (.8, BLUE_B), (1.35, YELLOW_B)]
    def __init__(self, rows=38, cols=110):
        super().__init__(); self.amp, self.yaw = ValueTracker(0), ValueTracker(-.42); self.ys = np.linspace(3, -3, rows); self.xs = np.linspace(-6, 6, cols); self.H = np.array([self.h(self.xs, y) for y in self.ys])
        self.rows = [(VMobject(stroke_width=0, fill_color=BLACK, fill_opacity=1), *[VMobject(stroke_color=c, stroke_width=2.2) for _, c in self.LEVEL]) for _ in self.ys]; [self.add(*r) for r in self.rows]; self.climbers = []; self.draw(); self.add_updater(lambda m: m.draw())
    def h(self, x, y): return sum(a * np.exp(-((x - u) ** 2 + (y - v) ** 2) / (2 * s * s)) for u, v, a, s in self.HILLS)
    def flat(self, x, y, h): t = self.yaw.get_value(); c, s = np.cos(t), np.sin(t); X, Y = x * c - y * s, x * s + y * c; return np.stack([X * .98, Y * .5 + h * self.amp.get_value() * .95 - 1.0, np.zeros_like(X)], -1)
    def draw(self):
        for y, H, (fill, *lines) in zip(self.ys, self.H, self.rows):
            P = self.flat(self.xs, np.full_like(self.xs, y), H); fill.set_points_as_corners([*P, P[-1] + DOWN * 3, P[0] + DOWN * 3, P[0]]); a, b = P[:-1], P[1:]; seg = np.stack([a, a + (b - a) / 3, b - (b - a) / 3, b], 1); mid = (H[1:] + H[:-1]) / 2 * self.amp.get_value()
            for k, l in enumerate(lines): lo = self.LEVEL[k][0]; hi = self.LEVEL[k + 1][0] if k + 1 < len(self.LEVEL) else 99; l.points = seg[(mid >= lo) & (mid < hi)].reshape(-1, 3)
        [c.draw() for c in self.climbers]
class Climber(VGroup):
    def __init__(self, land, start, c, seed, steps=60, wander=.05):
        super().__init__(); g = np.random.default_rng(seed); p = np.array(start, float); P = [p.copy()]
        for _ in range(steps):
            e = 1e-3; d = np.array([land.h(p[0] + e, p[1]) - land.h(p[0] - e, p[1]), land.h(p[0], p[1] + e) - land.h(p[0], p[1] - e)]) / (2 * e); p = p + d * .14 / max(.6, np.linalg.norm(d)) + g.normal(0, wander, 2); P.append(p.copy())
        self.P = np.array(P); self.land, self.c = land, c; self.q = ValueTracker(0); self.thread = VMobject(stroke_color=c, stroke_width=4); self.notes = VGroup(*[Dot(radius=.045, color=c, fill_opacity=0) for _ in P]); self.head = glow(ORIGIN, c, .1); self.add(self.thread, self.notes, self.head); self.set_z_index(8); land.climbers.append(self); self.draw()
    def draw(self):
        k = self.q.get_value() * (len(self.P) - 1); i = min(int(k), len(self.P) - 2); u = k - i; pts = [*self.P[:i + 1], self.P[i] + (self.P[i + 1] - self.P[i]) * u]; A = np.array(pts); X = self.land.flat(A[:, 0], A[:, 1], self.land.h(A[:, 0], A[:, 1])) + UP * .06
        self.thread.set_points_as_corners(X if len(X) > 1 else [X[0], X[0]]); self.head.move_to(X[-1]); [(n.move_to(X[j]), n.set_fill(opacity=.9)) if j <= i else n.set_fill(opacity=0) for j, n in enumerate(self.notes)]
    def top(self): p = self.P[-1]; return self.land.flat(p[:1], p[1:], self.land.h(p[:1], p[1:]))[0]

class Roads(VGroup):
    """One road each, and all of them are closed at the far end. Every step taken after somebody knew that is painted red."""
    def __init__(self, xs, y0, y1, pace):
        super().__init__(); self.y0, self.y1 = y0, y1; self.pace = np.array(pace, float); self.p = np.zeros(len(xs)); self.born = None; self.told = [False] * len(xs); self.xs = xs; self.on = False
        self.lane = VGroup(*[Line([x, y0, 0], [x, y1, 0], color=GREY_D, stroke_width=3) for x in xs]); self.done = VGroup(*[Line([x, y0, 0], [x, y0 - .001, 0], color=GREY_A, stroke_width=6) for x in xs]); self.waste = VGroup(*[Line([x, y0, 0], [x, y0 - .001, 0], color=CHOSEN, stroke_width=10, stroke_opacity=0) for x in xs])
        self.ends = VGroup(*[Cross([x, y1, 0], .13, CHOSEN, 6) for x in xs]); self.men = VGroup(*[glow([x, y0, 0], WHITE, .08) for x in xs]).set_z_index(9); self.add(self.lane, self.done, self.waste, self.ends, self.men); self.add_updater(lambda m, dt: m.tick(dt))
    def tick(self, dt):
        if not self.on: return
        for i, x in enumerate(self.xs):
            if self.told[i]: continue
            self.p[i] = min(1, self.p[i] + dt * self.pace[i]); y = self.y0 + (self.y1 - self.y0) * self.p[i] * .97; self.men[i].move_to([x, y, 0]); s = self.y0 if self.born is None else self.y0 + (self.y1 - self.y0) * self.born[i] * .97
            self.done[i].put_start_and_end_on([x, self.y0, 0], [x, min(self.y0 - .001, max(s, y) if self.born is not None else y), 0])
            if self.born is not None and y < s - .002: self.waste[i].put_start_and_end_on([x, s, 0], [x, y, 0]); self.waste[i].set_stroke(opacity=1)
    def left(self): return max(.1, (1 - self.p[0]) / self.pace[0])            # seconds until the first one reaches the end
    def find(self): self.p[0] = 1; self.men[0].move_to([self.xs[0], self.y0 + (self.y1 - self.y0) * .97, 0]); self.born = self.p.copy(); self.told[0] = True; self.men[0].set_color(NEWS)
    def tell(self, i): self.told[i] = True; self.men[i].set_color(NEWS)

class Clockline(VGroup):
    """A line of time. Give it a middle and a half-width in seconds: the ticks sort themselves out."""
    STEP = [(3600, 'h'), (600, 'min'), (60, 'min'), (10, 's'), (1, 's')]
    def __init__(self, y=0., W=6.4): super().__init__(); self.y, self.W = y, W; self.names = {}; self.marks = []; self.view(10800, 11200)
    def x(self, t): return (t - self.mid) / self.half * self.W
    def label(self, t, k):
        if (t, k) not in self.names: u = self.STEP[k]; self.names[t, k] = words(f'{t // 3600} h' if t % 3600 == 0 and k == 0 else f'{t % 3600 // 60} min' if u[1] == 'min' else f'{t % 60} s', 32, GREY_B)
        return self.names[t, k]
    def view(self, mid, half):
        self.mid, self.half = mid, half; S = [Line([-self.W, self.y, 0], [self.W, self.y, 0], color=GREY_B, stroke_width=4)]; a, b = max(0, mid - half), min(21600, mid + half); S[0].put_start_and_end_on([max(-self.W, self.x(0)), self.y, 0], [min(self.W, self.x(21600)), self.y, 0]); seen = set()
        for k, (s, _) in enumerate(self.STEP):
            gap = s / half * self.W; q = float(np.clip((gap - .12) / .2, 0, 1)); l = float(np.clip((gap - .95) / .4, 0, 1))
            if q <= 0: break
            for t in range(int(np.ceil(a / s)) * s, int(b) + 1, s):
                if t in seen: continue
                seen.add(t); x = self.x(t); e = float(np.clip((self.W - abs(x)) / .5, 0, 1)) if half < 10000 else 1; S.append(Line([x, self.y - .22 + .035 * k, 0], [x, self.y + .22 - .035 * k, 0], color=GREY_B, stroke_width=3, stroke_opacity=q * e))
                if l > 0: S.append(self.label(t, k).copy().move_to([x, self.y - .55, 0]).set_opacity(l * e))
        for t0, t1, c in self.marks: x0, x1 = self.x(t0), self.x(t1); x1 = max(x1, x0 + .03); S.append(Rectangle(width=x1 - x0, height=.34, stroke_width=0, fill_color=c, fill_opacity=.95).move_to([(x0 + x1) / 2, self.y, 0])) if x1 > -self.W and x0 < self.W else None
        for m in self.submobjects: m.set_opacity(0)                          # the renderer may still be holding the old ticks
        self.submobjects = S; return self
    def zoom(self, m0, h0, m1, h1, t, rf=smooth):                             # geometric in width, so it feels steady, and it closes in on one moment
        def f(m, q): h = h0 * (h1 / h0) ** q; m.view(m1 + (m0 - m1) * (h - h1) / (h0 - h1) if abs(h0 - h1) > 1e-6 else m0 + (m1 - m0) * q, h)
        return UpdateFromAlphaFunc(self, f, run_time=t, rate_func=rf)

def Axes2(x0, y0, w, h, xl=None, yl=None, size=34):
    G = VGroup(Arrow([x0, y0, 0], [x0 + w + .35, y0, 0], buff=0, stroke_width=3.5, color=GREY_B, max_tip_length_to_length_ratio=.03), Arrow([x0, y0, 0], [x0, y0 + h + .35, 0], buff=0, stroke_width=3.5, color=GREY_B, max_tip_length_to_length_ratio=.04))
    if xl: G.add(words(xl, size, GREY_A).next_to(G[0], DOWN, .2).align_to(G[0], RIGHT))
    if yl: G.add(words(yl, size, GREY_A).next_to(G[1], UP, .12).align_to(G[1], LEFT).shift(LEFT * .2))
    return G
def Page(p, c=GREY_A, w=.3): return VGroup(Rectangle(width=w, height=w * 1.15, stroke_width=0, fill_color=c, fill_opacity=1), *[Line([-w * .3, w * (.27 - .23 * k), 0], [w * .3, w * (.27 - .23 * k), 0], stroke_width=w * 5, color=BLACK) for k in range(3)]).move_to([*p, 0][:3]).set_z_index(7)
def Chip(p, s=.5, c=GREEN_C): b = Square(s, stroke_color=c, stroke_width=3, fill_color=tint(c, .25), fill_opacity=1); return VGroup(*[Line([a * s * .5, k * s * .25, 0], [a * s * .7, k * s * .25, 0], stroke_width=2.5, color=c) for a in (-1, 1) for k in (-1, 0, 1)], b, Square(s * .4, stroke_color=c, stroke_width=2)).move_to([*p, 0][:3])
def Cog(p=ORIGIN, r=.75, c=FIXED): return VGroup(Circle(r, stroke_width=0, fill_color=c, fill_opacity=1), *[Rectangle(width=r * .38, height=r * .5, stroke_width=0, fill_color=c, fill_opacity=1).move_to(UP * r * 1.1).rotate(i * TAU / 8, about_point=ORIGIN) for i in range(8)], Circle(r * .5, stroke_width=0, fill_color=BLACK, fill_opacity=1)).move_to(p).set_z_index(6)
def live(m, f, t, rf=linear): return UpdateFromAlphaFunc(m, f, run_time=t, rate_func=rf)
