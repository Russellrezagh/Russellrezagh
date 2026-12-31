"""Parts four and five: the engine test, and why early news wins."""
from crowd import *

class Test(Act):
    key = 'test'
    def construct(self):
        self.part(4); cog = Cog(ORIGIN, .75); spin = lambda m, dt: m.rotate(-dt * self.w); self.w = 1.2
        with self.say(0, .4) as v: self.play(FadeIn(cog, scale=.3), run_time=.6); cog.add_updater(spin); v.until(.62); self.play(UpdateFromAlphaFunc(Mobject(), lambda m, q: setattr(self, 'w', 1.2 + 5 * q)), *[ShowPassingFlash(Line([-4, y, 0], [4, y, 0], color=FIXED, stroke_width=4), time_width=.4) for y in (-1.5, -1.1, 1.1, 1.5)], run_time=v.left(1))
        box = RoundedRectangle(corner_radius=.25, width=3, height=2.6, stroke_color=FIXED, stroke_width=4).set_z_index(5)
        with self.say(1, .5) as v:
            self.w = 1.5; self.play(Create(box), run_time=.6); q = Page((-6.2, 0), WHITE, .7); ql = words('question', 38).next_to(q, DOWN, .2); self.play(FadeIn(q), FadeIn(ql), run_time=.3); v.until(.5); self.play(q.animate(rate_func=rush_into).move_to([-1.6, 0, 0]).scale(.5), FadeOut(ql), run_time=.6); self.remove(q); toks = VGroup(*[RoundedRectangle(corner_radius=.08, width=w, height=.42, stroke_width=0, fill_color=NEWS, fill_opacity=.95) for w in (.75, .5, .95, .6)]).arrange(RIGHT, buff=.14).move_to([3.95, 0, 0])
            for t in toks: self.play(t.copy().move_to([1.6, 0, 0]).set_opacity(0).animate.move_to(t).set_opacity(.95), run_time=max(.22, v.left(1) / 5))
        junk = [m for m in self.mobjects if m not in (cog, box, self.camera.frame)]
        chips = VGroup(*[Chip((3.45 + (i % 4) * .95, -.55 - (i // 4) * .95), .62) for i in range(8)]); clock = Circle(.75, stroke_color=GREY_B, stroke_width=4).move_to([5.1, 2.2, 0]); hand = VGroup(*[Line(clock.get_center() + .62 * np.array([np.sin(a), np.cos(a), 0]), clock.get_center() + .75 * np.array([np.sin(a), np.cos(a), 0]), stroke_width=3, color=GREY_B) for a in np.arange(12) * TAU / 12]); pie = Arc(.45, PI / 2, -PI, stroke_width=0).move_to(clock); wedge = AnnularSector(inner_radius=0, outer_radius=.6, angle=-PI, start_angle=PI / 2, fill_color=NEWS, fill_opacity=.85, stroke_width=0).shift(clock.get_center())
        with self.say(2, .5) as v:
            self.play(*[FadeOut(m) for m in junk], VGroup(box, cog).animate.shift(LEFT * 3.2), run_time=.5); self.play(FadeIn(clock), FadeIn(hand), run_time=.3); self.play(Create(wedge), FadeIn(words('6 hours', 40).next_to(clock, LEFT, .3)), run_time=v.left(.3)); self.play(LaggedStart(*[FadeIn(c, scale=.5) for c in chips], lag_ratio=.1), FadeIn(words('8 chips', 40).move_to([4.9, -2.35, 0])), run_time=v.left(.48)); v.until(.55)
            core = Circle(.36, stroke_width=4, stroke_color=WHITE, fill_color=BLACK, fill_opacity=1).move_to(cog).set_z_index(8); self.play(box.animate(rate_func=there_and_back).set_stroke(NEWS, 12), FadeIn(words('can be rewritten', 40, FIXED).move_to([-3.2, 1.75, 0])), run_time=v.left(.75)); lock = VGroup(RoundedRectangle(corner_radius=.04, width=.32, height=.26, stroke_width=0, fill_color=WHITE, fill_opacity=1), Arc(.11, 0, PI, stroke_width=4, color=WHITE).shift(UP * .13)).move_to(core).set_z_index(9); self.play(FadeIn(core), FadeIn(lock, scale=1.6), FadeIn(words('the model: locked', 40).move_to([-3.2, -1.75, 0])), run_time=.6)
        cog.clear_updaters(); self.clear_stage(.5)
        with self.say(3, .3) as v:
            D = VGroup(*[Dot(radius=.055, color=GREY_A) for _ in range(170)]).arrange_in_grid(10, 17, buff=.13).move_to([-4.5, .3, 0]); n = words('170 requests', 42).next_to(D, DOWN, .35); self.play(LaggedStart(*[FadeIn(d) for d in D], lag_ratio=.01), FadeIn(n), run_time=v.left(.6)); B = VGroup(*[VGroup(RoundedRectangle(corner_radius=.15, width=2.1, height=1.1, stroke_color=c, stroke_width=4, fill_color=tint(c), fill_opacity=1), words(s, 44, c)).move_to([1.3, y, 0]) for s, y, c in (('before', 1.6, GREY_A), ('after', -1.0, NEWS))]); self.play(FadeIn(B[0]), D.copy().animate.scale(.12).move_to(B[0]).set_opacity(0), run_time=v.left(.82)); self.play(FadeIn(B[1]), D.copy().animate.scale(.12).move_to(B[1]).set_opacity(0), run_time=v.left(1.05))
        lane = [VGroup(), VGroup()]; X0 = 2.75; W = 3.9
        with self.say(4, 1.1) as v:
            slots = [[VGroup(*[RoundedRectangle(corner_radius=.08, width=W / n - .16, height=.5, stroke_width=0, fill_color=c, fill_opacity=0).move_to([X0 + W / n * (i + .5), y, 0]) for i in range(n)]) for n, y, c in ((2, 1.6, GREY_A), (3, -1.0, NEWS))]][0]; edge = VGroup(*[DashedLine([x, 2.3, 0], [x, -1.7, 0], color=GREY_D, stroke_width=3) for x in (X0, X0 + W)]); self.play(FadeIn(edge), run_time=.3); self.add(*slots)
            def put(m, q): [[t.set_fill(opacity=float(np.clip(q * len(s) - i, 0, 1)) * .95) for i, t in enumerate(s)] for s in slots]
            self.play(live(slots[0], put, v.left(.95))); b = Brace(edge, DOWN, buff=.15, color=GREY_B); self.play(FadeIn(b), FadeIn(words('the same time', 38, GREY_A).next_to(b, DOWN, .12)), run_time=.5)
        self.clear_stage(.6)

E = dict(Claude=[12.6, 32.8, 42.3], Astra=[19.9, 35.0, 41.7], Gemini=[4.8, 20.4, 21.4])
class Bars(Act):
    key = 'bars'
    def construct(self):
        X = [-3.6, 0, 3.6]; y0 = -2.7; Y = lambda p: y0 + p / 50 * 5.4; col = [ROOMS, RECIPE, BOARD]; mind = dict(Claude=CLAUDE, Astra=ASTRA, Gemini=GEMINI); base = Line([-5.2, y0, 0], [5.0, y0, 0], color=GREY_B, stroke_width=4); g = VGroup(*[VGroup(Line([-5.2, Y(p), 0], [5.0, Y(p), 0], color=GREY_E, stroke_width=2), words(f'+{p}\\%', 32, GREY_B).move_to([-5.85, Y(p), 0])) for p in (10, 20, 30, 40, 50)]); H = VGroup(*[words(s, 42, c).move_to([x, y0 - .5, 0]) for s, c, x in zip(('separate rooms', 'a recipe', 'a noticeboard'), col, X)]); pt = lambda m, i: np.array([X[i], Y(E[m][i]), 0])
        with self.say(0, .3) as v: self.play(Create(base), FadeIn(g), FadeIn(H), run_time=v.left(.6)); t = words('Claude Opus 5.5', 48, CLAUDE).move_to([-2.9, 3.35, 0]); self.play(Write(t), run_time=v.left(1.1))
        P = []; L = []; N = []
        for i in range(3):
            with self.say(1 + i, .35) as v:
                p = glow([X[i], y0, 0], CLAUDE, .13).set_z_index(8); s = DashedLine([X[i], y0, 0], pt('Claude', i), color=GREY_C, stroke_width=3); self.play(p.animate(rate_func=rush_from).move_to(pt('Claude', i)), Create(s), run_time=v.left(.45)); n = words(f'{E["Claude"][i]}', 50, CLAUDE).next_to(pt('Claude', i), UP, .22); self.play(FadeIn(n, shift=UP * .15), *([Create(Line(pt('Claude', i - 1), pt('Claude', i), color=CLAUDE, stroke_width=6))] if i else []), run_time=.5); P.append(p); N.append(n); L.append(s)
                if i == 2:
                    v.until(.45); a = Arrow([4.75, Y(12.6), 0], [4.75, Y(42.3), 0], buff=0, color=WHITE, stroke_width=6); d = DashedLine(pt('Claude', 0), [4.75, Y(12.6), 0], color=GREY_C, stroke_width=3); k = words('3.4 times', 46).next_to(a, RIGHT, .1).set_max_width(2.1); self.play(Create(d), GrowArrow(a), FadeIn(k), run_time=.7)
        with self.say(4, .3) as v:
            self.play(FadeOut(VGroup(a, d, k)), *[FadeOut(n) for n in N], *[FadeOut(s) for s in L], run_time=.3)
            for m, nm, q in (('Astra', 'GPT-6.3 Astra', .6), ('Gemini', 'Gemini 4 Neon', 1.05)):
                c = mind[m]; l = VGroup(Line(pt(m, 0), pt(m, 1), color=c, stroke_width=6), Line(pt(m, 1), pt(m, 2), color=c, stroke_width=6)); d = VGroup(*[glow(pt(m, i), c, .13).set_z_index(8) for i in range(3)]); nn = words(nm, 44, c).move_to([.95 if m == 'Astra' else 4.7, 3.35, 0]); self.play(Create(l), LaggedStart(*[FadeIn(x, scale=.3) for x in d], lag_ratio=.4), FadeIn(nn), run_time=v.left(q))
        with self.say(5, .4) as v:
            s = Rectangle(width=1.6, height=5.7, stroke_width=0, fill_color=ROOMS, fill_opacity=.2).move_to([X[0], y0 + 2.85, 0]).set_z_index(-1); self.play(FadeIn(s), run_time=v.left(.35)); v.until(.42); self.play(s.animate.move_to([X[1], y0 + 2.85, 0]).set_fill(RECIPE), run_time=v.left(.68)); self.play(s.animate.move_to([X[2], y0 + 2.85, 0]).set_fill(BOARD), run_time=v.left(1))
        with self.say(6, .4) as v:
            self.play(FadeOut(s), run_time=.3); a, b = pt('Gemini', 2), pt('Claude', 0); r = [Circle(.32, color=WHITE, stroke_width=5).move_to(p) for p in (a, b)]; v.until(.3); self.play(Create(r[0]), FadeIn(words('21.4', 50, GEMINI).next_to(a, DOWN, .35)), run_time=.5); v.until(.62); self.play(Create(r[1]), FadeIn(words('12.6', 50, CLAUDE).next_to(b, LEFT, .5)), run_time=.5); self.play(Create(DashedLine(a, [X[0], a[1], 0], color=WHITE, stroke_width=3)), run_time=v.left(1))
        with self.say(7, 1) as v: self.play(Indicate(H, color=WHITE, scale_factor=1.06), run_time=v.left(.6))
        self.clear_stage(.6)

class Trace(Act):
    key = 'trace'
    def construct(self):
        self.part(5); K = Clockline(-.4); t0, t1, t2 = 4210, 9130, 13580; K.view(10800, 11200); note = words('The moments are ours. The seconds are from Letta.', 30, GREY_B).move_to([0, -3.7, 0])
        with self.say(0, .4) as v: v.until(.45); self.play(Create(K), run_time=v.left(1)); K.view(10800, 11200)
        def who(x, n, c): return Person(n, c, .36).move_to([x, 2.0, 0])
        def bub(s, c, at): t = words(s, 42, c); b = SurroundingRectangle(t, buff=.22, corner_radius=.15, color=c, stroke_width=3, fill_color=BLACK, fill_opacity=1); return VGroup(b, t).move_to([*at, 0])
        a, b = who(-5.4, '1', BLUE_B), who(5.4, '2', PINK); x0 = K.x(t0); K.marks = [(t0, t0 + 37, NEWS)]
        with self.say(1, .4) as v:
            pin = Line([x0, -.1, 0], [x0, 1.0, 0], color=NEWS, stroke_width=4); self.play(FadeIn(pin), FadeIn(a, scale=.5), FadeIn(b, scale=.5), FadeIn(note), run_time=.5); one = bub('``Speed up this part?\'\'', BLUE_B, (-2.2, 2.75)); self.play(FadeIn(one, shift=RIGHT * .5), run_time=v.left(.45)); v.until(.55); two = bub('``That code never runs.\'\'', PINK, (2.2, 1.35)); self.play(FadeIn(two, shift=LEFT * .5), run_time=.6)
        with self.say(2, .6) as v:
            v.until(.3); self.play(FadeOut(pin), K.zoom(10800, 11200, t0 + 18, 34, v.left(.82), smooth)); br = Brace(Line([K.x(t0), -.1, 0], [K.x(t0 + 37), -.1, 0]), UP, buff=.05, color=NEWS); s = words('37 seconds', 60, NEWS).next_to(br, UP, .1); self.play(FadeIn(br), FadeIn(s, scale=.8), two.animate.shift(UP * .35), run_time=.5)
        with self.say(3, .5) as v:
            self.play(*[FadeOut(m) for m in (one, two, a, b)], run_time=.3); nine = VGroup(Rectangle(width=9 / 34 * 6.4, height=.34, stroke_width=0, fill_color=GREEN_C, fill_opacity=1).move_to([K.x(t0), -2.0, 0], aligned_edge=LEFT)); ns = words('9 seconds', 60, GREEN_C).next_to(nine, RIGHT, .35); self.play(GrowFromEdge(nine, LEFT), FadeIn(ns), run_time=v.left(.45)); v.until(.6); z = bub('``Already done, another way.\'\'', GREEN_C, (0, 2.6)); self.play(FadeIn(z, shift=DOWN * .3), run_time=.5)
        self.play(*[FadeOut(m) for m in (nine, ns, z, br, s, K, note)], run_time=.5)
        Y = [2.2, .5, -1.2]; C = [BLUE_B, PINK, ORANGE]; M = VGroup(*[Person(str(i + 1), c, .4).move_to([-6.2, y, 0]) for i, (y, c) in enumerate(zip(Y, C))]); L = VGroup(*[Line([-5.6, y, 0], [6.6, y, 0], color=GREY_D, stroke_width=3) for y in Y])
        lab = lambda s, x, y, c: words(s, 38, c).move_to([x, y + .42, 0])
        with self.say(4, .3) as v:
            self.play(FadeIn(M), Create(L), run_time=.5); f = Cross([-4.3, Y[0], 0], .2, CHOSEN, 8); self.play(FadeIn(f, scale=2), FadeIn(lab('sees a fault', -4.0, Y[0] + .05, CHOSEN)), run_time=.5); d = glow([-3.6, Y[0], 0], NEWS, .11); self.play(d.animate.move_to([-2.4, Y[1], 0]), run_time=v.left(.62)); w = Rectangle(width=2.6, height=.3, stroke_width=0, fill_color=PINK, fill_opacity=.9).move_to([-2.3, Y[1], 0], aligned_edge=LEFT).set_z_index(4); self.play(GrowFromEdge(w, LEFT), FadeIn(lab('writes the repair', -.95, Y[1], PINK)), run_time=v.left(1))
        with self.say(5, .3) as v:
            e = glow([.35, Y[1], 0], NEWS, .11); self.play(e.animate.move_to([1.1, Y[2], 0]), run_time=.5); c = Rectangle(width=2.5, height=.3, stroke_width=0, fill_color=ORANGE, fill_opacity=.9).move_to([1.2, Y[2], 0], aligned_edge=LEFT).set_z_index(4); self.play(GrowFromEdge(c, LEFT), FadeIn(lab('checks it', 2.4, Y[2], ORANGE)), run_time=v.left(.4)); bug = Cross([2.9, Y[2], 0], .15, BLACK, 7); self.play(FadeIn(bug, scale=2), run_time=.3); g = glow([3.7, Y[2], 0], NEWS, .11); v.until(.6); self.play(g.animate.move_to([4.5, Y[1], 0]), run_time=.5); br = Brace(Line([1.2, Y[2] - .2, 0], [4.5, Y[2] - .2, 0]), DOWN, buff=.05, color=NEWS); self.play(FadeIn(br), FadeIn(words('36 seconds', 50, NEWS).next_to(br, DOWN, .1)), run_time=.5)
        with self.say(6, .9) as v:
            ch = VGroup(*[Chip((3.9 + .72 * (i % 4), 3.25 - .72 * (i // 4)), .46) for i in range(8)]); self.play(FadeOut(lab('', 0, 0, WHITE)) if False else FadeIn(ch, lag_ratio=.05), run_time=v.left(.4)); bad = glow([0, 2.9, 0], CHOSEN, .14); stop = Cross([2.4, 2.9, 0], .3, WHITE, 9); self.play(FadeIn(bad), run_time=.2); self.play(bad.animate(rate_func=linear).move_to([2.3, 2.9, 0]), run_time=v.left(.75)); self.play(FadeIn(stop, scale=2), FadeOut(bad), ch.animate(rate_func=there_and_back).scale(1.08), run_time=.5)
        self.clear_stage(.6)

class Queue(Act):
    key = 'queue'
    def construct(self):
        Lx, Px = -1.4, -3.35; lead = Person('L', r=.42, lead=True).move_to([Lx, 0, 0]); note = words("Our sums, not Letta's data", 30, GREY_B).move_to([0, -3.75, 0])
        with self.say(0, .4) as v:
            W = VGroup(*[Person(str(i + 1), r=.32).move_to([-6.3, 1.8 - 1.2 * i, 0]) for i in range(4)]); R = VGroup(*[Person(str(i + 1), r=.32).move_to([3.3, 1.8 - 1.2 * i, 0]) for i in range(4)]); a = VGroup(*[Line(w.get_right(), [Lx - .6, 0, 0], color=ROOMS, stroke_width=3) for w in W]); b = VGroup(*[Line([Lx + .6, 0, 0], w.get_left(), color=ROOMS, stroke_width=3) for w in R]); self.play(FadeIn(lead), FadeIn(W), FadeIn(R), Create(a), Create(b), run_time=.7); D = [glow(w.get_right(), NEWS, .08) for w in W]; self.play(LaggedStart(*[d.animate.move_to(lead) for d in D], lag_ratio=.25), run_time=v.left(.75)); self.play(*[d.animate.move_to(r.get_left()) for d, r in zip(D, R)], run_time=v.left(1.05))
        self.play(*[FadeOut(m) for m in (W, R, a, b, *D)], run_time=.4)
        A = Axes2(1.3, -2.6, 5.0, 4.6, 'minutes', 'reports waiting', 34); gx = lambda t: 1.3 + t / 60 * 5.0; gy = lambda n: -2.6 + n / 32 * 4.6; tk = VGroup(*[words(str(n), 28, GREY_B).move_to([1.0, gy(n), 0]) for n in (10, 20, 30)], *[words(str(n), 28, GREY_B).move_to([gx(n), -2.85, 0]) for n in (20, 40)])
        with self.say(1, .4) as v:
            r1 = VGroup(words('reads', 44), MathTex(r'1', r'\text{ a minute}', font_size=50)).arrange(DOWN, buff=.12).move_to([Lx, 2.0, 0]); ring = Arc(.68, PI / 2, -TAU, color=NEWS, stroke_width=7).move_to(lead); self.play(Create(ring, rate_func=linear), FadeIn(r1), run_time=v.left(.45)); self.play(FadeOut(ring), run_time=.2); r2 = VGroup(words('each sends', 44), MathTex(r'\tfrac{1}{8}', r'\text{ a minute}', font_size=50)).arrange(DOWN, buff=.12).move_to([-5.5, 2.6, 0]); v.until(.55); self.play(FadeIn(r2), run_time=.5); self.play(FadeIn(A), FadeIn(tk), FadeIn(note), run_time=.5)
        def make(n): return VGroup(*[Person('', r=.17 if n > 4 else .26).move_to([-6.5 + (.0 if n <= 4 else .55 * (i // 6)), (1.1 - .75 * i) if n <= 4 else 1.25 - .55 * (i % 6), 0]) for i in range(n)])
        def sim(n, c, t, W):                               # an hour of reports, evenly spaced; the lead reads one a minute
            arr = sorted((8 * (k + (i + .5) / n), i) for k in range(8) for i in range(n)); arr = [a for a in arr if a[0] < 60]; free = 0; job = []
            for a, i in arr: s = max(a, free); free = s + 1; job.append((a, s, free, i))
            pile = lambda m: max(0., m * (n / 8 - 1)); G = VGroup(*[Page((0, 0), NEWS if False else GREY_A, .3) for _ in job]); cur = VMobject(stroke_color=c, stroke_width=6); busy = Arc(.62, PI / 2, -.01, color=NEWS, stroke_width=7); S = VGroup(G, cur, busy)
            def put(m, q):
                now = 60 * q; wait = [k for k, (a, s, e, i) in enumerate(job) if a + 1.2 <= now < s]; pos = {k: j for j, k in enumerate(wait)}; B = 0
                for k, (a, s, e, i) in enumerate(job):
                    p = W[i].get_center(); g = G[k]
                    if now < a or now >= e: g.set_opacity(0); continue
                    [x.set_fill(opacity=1) for x in g[:1]]; [x.set_stroke(BLACK, opacity=1) for x in g[1:]]; slot = np.array([Px, -1.9 + .135 * pos.get(k, 0), 0]); u = min(1, (now - a) / 1.2); g.move_to(p + (slot - p) * smooth(u) if now < s else slot + (np.array([Lx, 0, 0]) - slot) * smooth(min(1, (now - s) / .5)))
                    if s <= now < e: B = (now - s) / (e - s)
                xs = np.linspace(0, max(now, .01), 60); cur.set_points_as_corners([[gx(x), gy(pile(x)) + .02, 0] for x in xs]); busy.become(Arc(.68, PI / 2, -TAU * max(B, .001), color=NEWS, stroke_width=7).move_arc_center_to(lead.get_center()))
            put(S, 0); return S, put
        F = lambda n, op, c: MathTex(rf'{n}', r'\times', r'\tfrac{1}{8}', '=', rf'{n / 8:g}', op, '1', font_size=58, color=c).move_to([-4.6, -3.05, 0])
        with self.say(2, .4) as v: W4 = make(4); f = F(4, '<', GREEN_C); self.play(FadeIn(W4), FadeIn(f), run_time=.35); S, put = sim(4, GREEN_C, 0, W4); self.add(S); self.play(live(S, put, max(3.2, v.left(1.1)))); l4 = words('4 workers', 38, GREEN_C).move_to([gx(47), gy(2.6), 0]); self.play(FadeIn(l4), run_time=.25)
        c4 = S[1].copy(); self.add(c4)
        with self.say(3, .3) as v: self.remove(S); W12 = make(12); g = F(12, '>', CHOSEN); self.play(FadeOut(W4), FadeIn(W12), FadeOut(f), FadeIn(g), run_time=.35); S, put = sim(12, CHOSEN, 0, W12); self.add(S); self.play(live(S, put, max(5.5, v.left(1.05)))); l12 = words('12 workers', 38, CHOSEN).move_to([gx(24), gy(20), 0]); self.play(FadeIn(l12), run_time=.25)
        with self.say(4, .5) as v:
            y = -1.9 + .135 * 29; self.play(FadeOut(r2), run_time=.2); you = Page((Px, y + .22), NEWS, .42); yl = words('your news', 40, NEWS).next_to(you, LEFT, .2); self.play(FadeIn(you, shift=DOWN * .6), FadeIn(yl), run_time=.5); br = Brace(Line([Px - .22, -2.05, 0], [Px - .22, y + .1, 0]), LEFT, buff=.05, color=NEWS); self.play(GrowFromCenter(br), FadeIn(words('30 min', 48, NEWS).next_to(br, LEFT, .12).set_z_index(9)), run_time=v.left(.8))
        self.play(*[FadeOut(m) for m in self.mobjects if m not in (note, self.camera.frame)], run_time=.5)
        ax = Axes2(-5.4, -2.7, 7.2, 5.2, None, 'minutes waiting', 38).add(words('workers', 38, GREY_A).move_to([3.0, -2.7, 0])); hx = lambda n: -5.4 + n / 9 * 7.2; hy = lambda m: -2.7 + m / 14 * 5.2; w = lambda n: (n / 8) / (2 * (1 - n / 8)); wall = DashedLine([hx(8), -2.7, 0], [hx(8), 2.8, 0], color=CHOSEN, stroke_width=4); tk = VGroup(*[words(str(n), 32, GREY_B).move_to([hx(n), -3.0, 0]) for n in (2, 4, 6, 8)]); eq = MathTex(r'\text{wait}', '=', r'\frac{\rho}{2\,(1-\rho)}', font_size=60).move_to([4.5, 1.4, 0]); rho = MathTex(r'\rho', '=', r'\frac{\text{workers}}{8}', font_size=48, color=GREY_A).move_to([4.6, -.2, 0]); cur = VMobject(stroke_color=NEWS, stroke_width=7); dot = glow([hx(0), hy(0), 0], NEWS, .12).set_z_index(9)
        def put(m, q): n = 7.72 * q; xs = np.linspace(0, max(n, .01), 160); cur.set_points_as_corners([[hx(x), hy(w(x)), 0] for x in xs]); dot.move_to([hx(n), hy(w(n)), 0])
        with self.say(5, .5) as v: self.play(FadeIn(ax), FadeIn(tk), run_time=.5); put(cur, 0); self.add(cur, dot); self.play(FadeIn(eq), FadeIn(rho), live(VGroup(cur, dot), lambda m, q: put(m, q * .8), v.left(.68))); self.play(Create(wall), live(VGroup(cur, dot), lambda m, q: put(m, .8 + .2 * q), v.left(1.08), smooth))
        with self.say(6, .9) as v: self.play(Indicate(note, color=WHITE, scale_factor=1.15), run_time=1.2)
        self.clear_stage(.6)

g0 = .02
def alone(t, g=g0, n=4): return n * g0 * ((1 + g) ** t - 1) / g if g > 1e-6 else n * g0 * t
def together(t, g=g0, n=4): return g0 * ((1 + n * g) ** t - 1) / g if g > 1e-6 else n * g0 * t
def play_out(shared, seed):                                # one run of the toy: when each worker makes a find
    r = np.random.default_rng(seed); k = np.zeros(4); hit = np.zeros((4, 36), bool)
    for t in range(36): new = r.random(4) < g0 + g0 * k; hit[:, t] = new; k = k + (new.sum() if shared else new)
    return hit
def pick(shared, total): return next(h for s in range(4000) if (h := play_out(shared, s)).sum() == total and h[:, :12].sum() >= 1 and h.any(1).all())
class Compound(Act):
    key = 'compound'
    def construct(self):
        cw = .325; x0 = -5.0; Yr = [3.35 - .5 * i for i in range(4)]; P = VGroup(*[Person(str(i + 1), r=.21).move_to([-5.75, y, 0]) for i, y in enumerate(Yr)]); at = lambda i, t: np.array([x0 + cw * (t + .5), Yr[i], 0]); cells = VGroup(*[VGroup(*[Square(.27, stroke_color=GREY_E, stroke_width=1.5, fill_color=NEWS, fill_opacity=0).move_to(at(i, t)) for t in range(36)]) for i in range(4)])
        with self.say(0, .4) as v: q = words('How much does late news cost?', 68); self.play(Write(q), run_time=v.left(.6)); v.until(1); self.play(FadeOut(q), run_time=.3)
        with self.say(1, .3) as v: self.play(LaggedStart(*[FadeIn(p, scale=.5) for p in P], lag_ratio=.2), run_time=v.left(.25)); self.play(LaggedStart(*[FadeIn(VGroup(*[cells[i][t] for i in range(4)])) for t in range(36)], lag_ratio=.05), run_time=v.left(.7)); h = VGroup(Brace(cells[3], DOWN, buff=.1, color=GREY_B)); h.add(words('six hours', 36, GREY_A).next_to(h[0], DOWN, .08)); self.play(FadeIn(h), run_time=.4)
        F = MathTex('p', '=', r'2\%', '+', r'2\%', r'\times', r'k', font_size=84).move_to([0, -1.0, 0]); F[2].set_color(BLUE_B); F[4].set_color(NEWS); F[6].set_color(NEWS)
        with self.say(2, .5) as v:
            self.play(FadeIn(F[:3], shift=UP * .2), run_time=v.left(.22)); a = words('chance of a find', 38, GREY_A).next_to(F[0], DOWN, .5).shift(LEFT * .8); self.play(FadeIn(a), run_time=.3); v.until(.52); self.play(FadeIn(F[3:], shift=UP * .2), run_time=.5); k = words('finds it already knows', 38, NEWS).next_to(F[6], DOWN, .5).shift(RIGHT * 1.2); self.play(FadeIn(k), run_time=.4)
        self.play(FadeOut(F), FadeOut(a), FadeOut(k), FadeOut(h), run_time=.4)
        ox, oy, w, H = -6.2, -3.35, 5.7, 3.85; ax = Axes2(ox, oy, w, H, None, 'finds', 36); gx = lambda t: ox + t / 36 * w; gy = lambda n: oy + n / 17 * H; tk = VGroup(*[words(str(n), 28, GREY_B).move_to([ox - .3, gy(n), 0]) for n in (5, 10, 15)])
        def curve(f, c, t=36, g=g0): xs = np.linspace(0, max(t, .01), 90); return VMobject(stroke_color=c, stroke_width=7).set_points_as_corners([[gx(x), gy(f(x, g)), 0] for x in xs])
        def path(shared, s): Y = np.r_[0, np.cumsum(play_out(shared, 900 + s).sum(0))]; k = max(1, int((Y <= 17).sum())); return [[gx(min(t, k - 1)), gy(Y[min(t, k - 1)]), 0] for t in range(37)]       # a run that leaves the chart simply stops there
        def faint(shared, c, n=26): return VGroup(*[VMobject(stroke_color=c, stroke_width=1.6, stroke_opacity=.33).set_points_as_corners(path(shared, s)) for s in range(n)])
        def run(hit, f, c, shared, t):
            cur = curve(f, c, .01); fl = VGroup(); T = [(i, k) for k in range(36) for i in range(4) if hit[i, k]]; rays = VGroup(*[VGroup(*[Line(at(i, k), at(j, k) , color=NEWS, stroke_width=4, stroke_opacity=0) for j in range(4) if j != i]) for i, k in T]); R = faint(shared, c); full_ = [r.points.copy() for r in R]
            def put(m, q):
                now = 36 * q
                for (i, k), ry in zip(T, rays): u = now - k; cells[i][k].set_fill(NEWS, float(np.clip(u * 1.5, 0, 1))); [l.set_stroke(opacity=float(np.clip(1.6 - u / 1.6, 0, .9)) if shared and u > 0 else 0) for l in ry]
                n = max(1, int(now)); [setattr(r, 'points', p[:4 * n]) for r, p in zip(R, full_)]; cur.become(curve(f, c, now))
            g = VGroup(R, rays, cur); put(g, 0); return g, put
        A1 = MathTex(r'(1.02)^{36} - 1', font_size=66).move_to([3.3, -.35, 0]); A2 = MathTex('4', r'\times\big[', r'(1.02)^{36} - 1', r'\big]', r'\approx 4', font_size=62).move_to([3.35, -.35, 0]); A2[0].set_color(CHOSEN)
        with self.say(3, .3) as v: self.play(FadeIn(ax), FadeIn(tk), run_time=.4); S1, put1 = run(pick(False, 4), alone, CHOSEN, False, 0); self.add(S1); v.until(.12); self.play(live(VGroup(S1, cells), put1, max(4.2, v.left(1)))); self.play(FadeIn(A1, shift=LEFT * .3), run_time=.5)
        with self.say(4, .6) as v: self.play(ReplacementTransform(A1, A2[2]), FadeIn(A2[1]), FadeIn(A2[3]), FadeIn(A2[0], scale=2), run_time=v.left(.5)); self.play(FadeIn(A2[4]), Flash([gx(36), gy(alone(36)), 0], color=CHOSEN), run_time=.6)
        c1 = S1[2].copy(); self.add(c1)
        with self.say(5, .3) as v:
            self.play(FadeOut(S1), *[c.animate.set_fill(opacity=0) for r in cells for c in r], run_time=.4); S2, put2 = run(pick(True, 15), together, BOARD, True, 0); self.add(S2); self.play(live(VGroup(S2, cells), put2, max(5.5, v.left(1.0))))
        B = MathTex(r'(1 +', '4', r'\times 0.02)^{36} - 1', r'\approx 15', font_size=58).move_to([3.3, -1.95, 0]); B[1].set_color(BOARD)
        with self.say(6, .5) as v: self.play(FadeIn(B[:3], shift=LEFT * .3), run_time=.6); v.until(.6); self.play(FadeIn(B[3]), Flash([gx(36), gy(together(36)), 0], color=BOARD), run_time=.6)
        with self.say(7, .5) as v:
            stage = VGroup(cells, P); self.play(FadeOut(stage), FadeOut(S2), FadeOut(c1), FadeOut(ax), FadeOut(tk), A2.animate.scale(1.45).move_to([0, 1.3, 0]), B.animate.scale(1.55).move_to([0, -1.3, 0]), run_time=.9); r1 = Circle(.55, color=CHOSEN, stroke_width=6).move_to(A2[0]); v.until(.32); self.play(Create(r1), run_time=.4); t1 = words('the crowd multiplies', 44, CHOSEN).next_to(A2, UP, .5); self.play(FadeIn(t1), run_time=.4); v.until(.68); r2 = Circle(.55, color=BOARD, stroke_width=6).move_to(B[1]); self.play(Create(r2), run_time=.4); t2 = words('the crowd is inside the power', 44, BOARD).next_to(B, DOWN, .5); self.play(FadeIn(t2), run_time=.4)
        with self.say(8, .6) as v: f = B[1].copy(); self.play(B[1].animate.set_opacity(.15), f.animate(path_arc=PI / 3).move_to(A2[0]).set_color(CHOSEN), run_time=v.left(.8)); self.play(Flash(A2[0], color=CHOSEN, flash_radius=.7), run_time=.4)
        self.play(*[FadeOut(m) for m in (A2, B, r1, r2, t1, t2, f)], run_time=.5)
        ox, oy, w, H = -5.8, -2.9, 6.6, 5.4; g = ValueTracker(g0); ax = Axes2(ox, oy, w, H, 'time', 'finds', 40); pair = always_redraw(lambda: VGroup(curve(alone, CHOSEN, 36, g.get_value()), curve(together, BOARD, 36, g.get_value()))); sl = VGroup(Line([3.4, .3, 0], [6.4, .3, 0], color=GREY_B, stroke_width=5), words('how much a find\\\\helps the next', 40, NEWS).move_to([4.9, 1.35, 0]), words('0', 34, GREY_A).move_to([3.4, -.15, 0]), words('2\\%', 34, GREY_A).move_to([6.4, -.15, 0])); kn = always_redraw(lambda: Dot([3.4 + 3 * g.get_value() / g0, .3, 0], .14, color=NEWS))
        L1 = always_redraw(lambda: words('shared', 40, BOARD).next_to([gx(36), gy(together(36, g.get_value())), 0], UP if g.get_value() < .004 else RIGHT, .2)); L2 = always_redraw(lambda: words('silent', 40, CHOSEN).next_to([gx(36), gy(alone(36, g.get_value())), 0], DOWN if g.get_value() < .004 else RIGHT, .2))
        with self.say(9, .6) as v: self.play(FadeIn(ax), FadeIn(sl), run_time=.4); self.add(pair, kn, L1, L2); v.until(.3); self.play(g.animate.set_value(0), run_time=v.left(.85)); self.wait(.3)
        with self.say(10, 1) as v: self.play(g.animate.set_value(g0), run_time=v.left(.9))
        [m.clear_updaters() for m in (pair, kn, L1, L2)]; self.clear_stage(.7)
