"""Parts six, seven and eight: the memory test, the bill, and what to do with it."""
from crowd import *
M3 = dict(Claude=[19, 27, 28], Gemini=[9, 30, 26], Astra=[12, 14, 25]); COL = [ROOMS, RECIPE, BOARD]; WAY = ['separate rooms', 'a recipe', 'a noticeboard']

class Memory(Act):
    key = 'memory'
    def construct(self):
        self.part(6); S = Strip(16, .5, (0, -.2)); K = urn(16, 4); me = Person('', WHITE, .45).move_to([0, 1.6, 0])
        with self.say(0, .4) as v: self.play(FadeIn(me), FadeIn(S.box), run_time=.4); self.add(S); self.play(live(S, lambda m, q: m.fill(K, 16 * q), v.left(.62))); v.until(.7); self.play(LaggedStart(*[c.animate(rate_func=rush_into).shift(DOWN * 3).set_fill(opacity=0) for c in S.cells], lag_ratio=.03), run_time=v.left(1.1))
        self.play(FadeOut(S.box), FadeOut(me), run_time=.3); r = np.random.default_rng(5); N = 800; home = np.array([[-5.6 + .168 * (i % 40), 2.7 - .27 * (i // 40), 0] for i in range(N)]); x = np.sort(r.random(N)); f = lambda u: .62 + .29 * np.sin(5.2 * u + .4) - .2 * u; X0, Y0, W, H = -5.6, -2.7, 6.7, 5.2; P = lambda u, y: np.stack([X0 + W * u, Y0 + H * y, 0 * u], -1); goal = P(x, f(x) + r.normal(0, .075, N)); goal = goal[r.permutation(N)]
        D = VGroup(*[Dot(p, .036, color=BLUE_B) for p in home]); n = words('800 records', 46).move_to([4.4, 1.2, 0]); cl = words('1 hour', 46, NEWS).move_to([4.4, .3, 0])
        with self.say(1, .4) as v: self.play(FadeIn(cl), run_time=v.left(.5)); self.play(live(D, lambda m, q: [d.set_opacity(float(np.clip(q * 1.3 * N - i, 0, 1))) for i, d in enumerate(m)], v.left(.95)), FadeIn(n))
        rule = VMobject(stroke_color=NEWS, stroke_width=9).set_points_as_corners(P(np.linspace(0, 1, 90), f(np.linspace(0, 1, 90))))
        with self.say(2, .5) as v:
            ax = Axes2(X0 - .15, Y0 - .1, W + .2, H, None, None); self.play(FadeOut(n), FadeOut(cl), FadeIn(ax), live(D, lambda m, q: [d.move_to(home[i] + (goal[i] - home[i]) * q) for i, d in enumerate(m)], v.left(.42), smooth)); v.until(.55); self.play(Create(rule), run_time=v.left(.8)); t = words('the rule', 54, NEWS).move_to([4.0, 1.6, 0]); self.play(D.animate.set_opacity(.16), FadeIn(t, shift=LEFT * .3), run_time=.6)
        with self.say(3, .5) as v:
            book = RoundedRectangle(corner_radius=.1, width=2.3, height=1.7, stroke_color=NEWS, stroke_width=4, fill_color=tint(NEWS, .12), fill_opacity=1).move_to([4.0, .2, 0]); c = rule.copy().set_z_index(9); self.play(FadeOut(D), FadeIn(book), t.animate.move_to([4.0, 1.5, 0]), c.animate.scale(.27).move_to(book).set_stroke(width=5), run_time=v.left(.35)); new = Person('', GREEN_B, .36).move_to([4.0, -2.0, 0]); nl = words('newcomer', 38, GREEN_B).next_to(new, DOWN, .15); v.until(.42); self.play(FadeIn(new, shift=LEFT * .5), FadeIn(nl), run_time=.4); self.play(c.copy().animate.move_to(new).scale(.3).set_stroke(opacity=0), run_time=.5); U = np.array([.13, .4, .62, .9])
            for u in U: a, b = P(np.array([u]), np.array([0.]))[0], P(np.array([u]), np.array([f(u)]))[0]; self.play(Create(DashedLine(a, b, color=GREEN_C, stroke_width=4)), run_time=max(.15, v.left(1) / 8)); self.play(FadeIn(Tick(b + UP * .32, .16)), FadeIn(glow(b, GREEN_C, .09)), run_time=.18)
        self.clear_stage(.4)
        with self.say(4, .9) as v: G = VGroup(*[Square(.6, stroke_color=GREY_C, stroke_width=3) for _ in range(45)]).arrange_in_grid(3, 15, buff=.17); self.play(LaggedStart(*[FadeIn(G[i], scale=.5) for i in range(15)], lag_ratio=.06), run_time=v.left(.3)); self.play(TransformFromCopy(G[:15], G[15:30]), run_time=v.left(.42)); self.play(TransformFromCopy(G[15:30], G[30:]), run_time=v.left(.54)); self.play(FadeIn(words('45 chances', 60).next_to(G, DOWN, .5)), run_time=.5)
        self.clear_stage(.5)

class Passes(Act):
    key = 'passes'
    def construct(self):
        X = [-3.0, .85, 4.7]; Y = [2.0, -.35, -2.7]; names = dict(Claude=('Claude\\\\Opus 5.5', CLAUDE), Gemini=('Gemini 4\\\\Neon', GEMINI), Astra=('GPT-6.3\\\\Astra', ASTRA)); H = VGroup(*[words(w, 40, c).move_to([x, 3.55, 0]) for w, c, x in zip(WAY, COL, X)]); B = {}; T = {}
        def block(m, j): i = list(M3).index(m); return VGroup(*[Square(.2, stroke_color=GREY_D, stroke_width=1.5, fill_color=COL[j], fill_opacity=0).move_to([X[j] - .95 + .25 * (k % 9), Y[i] + .5 - .25 * (k // 9), 0]) for k in range(45)])
        def fill(m, j, t): b = block(m, j); n = M3[m][j]; B[m, j] = b; T[m, j] = words(str(n), 56, COL[j]).move_to([X[j] + 1.65, Y[list(M3).index(m)], 0]); return [Succession(FadeIn(b, run_time=.2), live(b, lambda g, q: [s.set_fill(opacity=float(np.clip(q * n - k, 0, 1)) * .95) for k, s in enumerate(g)], t)), FadeIn(T[m, j], run_time=t + .2)]
        L = {m: words(s, 38, c).move_to([-5.95, Y[i], 0]) for i, (m, (s, c)) in enumerate(names.items())}
        with self.say(0, .4) as v:
            self.play(FadeIn(H), FadeIn(L['Claude']), run_time=.5)
            for j, q in enumerate((.36, .55, .78)): self.play(*fill('Claude', j, max(.3, v.left(q) - .2)))
        with self.say(1, .4) as v: self.play(FadeIn(L['Gemini']), run_time=.3); self.play(*fill('Gemini', 0, .4), *fill('Gemini', 1, .9), run_time=v.left(.6)); self.play(*fill('Gemini', 2, .6), run_time=v.left(.95)); self.play(Create(SurroundingRectangle(VGroup(B['Gemini', 1], T['Gemini', 1]), buff=.14, color=NEWS, corner_radius=.1)), run_time=.4)
        with self.say(2, .4) as v: self.play(FadeIn(L['Astra']), run_time=.3); self.play(*fill('Astra', 0, .5), *fill('Astra', 1, .7), *fill('Astra', 2, .7), run_time=v.left(.6)); q = SurroundingRectangle(VGroup(B['Astra', 1], T['Astra', 1]), buff=.14, color=CHOSEN, corner_radius=.1, stroke_width=5); self.play(Create(q), run_time=.5)
        self.clear_stage(.5)
        W = VGroup(*[Person(str(i + 1), r=.38).move_to([-4.8 + 2.4 * i, -1.7, 0]) for i in range(4)]); D = VGroup(*[Dot([-6.0 + .1622 * (i % 75), 2.6 - .2 * (i // 75), 0], .05, color=GREY_A) for i in range(800)]); code = Tex(r'\texttt{tasks = split(records, 4)}', font_size=44, color=RECIPE).move_to([0, 3.35, 0]); part_ = lambda i: min(4, int((i % 75) / 15))
        with self.say(3, .4) as v:
            self.play(FadeIn(code), FadeIn(W), FadeIn(D), run_time=.6); v.until(.32); C = [BLUE_B, GREEN_B, PINK, ORANGE]
            self.play(*[LaggedStart(*[D[i].animate.set_color(C[k]) for i in range(800) if part_(i) == k], lag_ratio=.002) for k in range(4)], run_time=v.left(.58)); go = VGroup(*[VGroup(*[D[i] for i in range(800) if part_(i) == k]) for k in range(4)]); self.play(*[g.animate.scale(.45).next_to(W[k], UP, .22) for k, g in enumerate(go)], run_time=v.left(.82)); left = VGroup(*[D[i] for i in range(800) if part_(i) == 4]); self.play(left.animate.set_color(CHOSEN), Create(SurroundingRectangle(left, buff=.15, color=CHOSEN, corner_radius=.1)), FadeIn(words('left out', 46, CHOSEN).next_to(left, DOWN, .3)), FadeIn(words('How many were left out is only our picture', 30, GREY_B).move_to([0, -3.75, 0])), run_time=.5)
        with self.say(4, .6) as v: R = VGroup(*[RoundedRectangle(corner_radius=.12, width=2.1, height=2.5, stroke_color=RECIPE, stroke_width=4).move_to([w.get_center()[0], -1.05, 0]) for w in W]); self.play(LaggedStart(*[Create(r) for r in R], lag_ratio=.15), run_time=v.left(.55)); v.until(.68); self.play(*[FadeIn(words('?', 60).next_to(r, DOWN, .15)) for r in R], run_time=.4)
        self.clear_stage(.5)
        nx = lambda s: -4.2 + s / 45 * 10.4; Yl = [1.9, .1, -1.7]; mc = dict(Claude=CLAUDE, Gemini=GEMINI, Astra=ASTRA)
        with self.say(5, .6) as v:
            ls = VGroup(*[Line([nx(0), y, 0], [nx(45), y, 0], color=GREY_D, stroke_width=3) for y in Yl]); tk = VGroup(*[words(str(s), 32, GREY_B).move_to([nx(s), -2.6, 0]) for s in (0, 15, 30, 45)], words('passes', 36, GREY_A).move_to([nx(22.5), -3.2, 0])); nm = VGroup(*[words(w, 35, c).move_to([-5.75, y, 0]) for w, c, y in zip(WAY, COL, Yl)]); self.play(FadeIn(ls), FadeIn(tk), FadeIn(nm), run_time=.4); d = [VGroup(*[glow([nx(M3[m][j]), Yl[j], 0], mc[m], .13) for m in M3]).set_z_index(8) for j in range(3)]; band = [RoundedRectangle(corner_radius=.2, width=nx(max(z)) - nx(min(z)) + .6, height=.75, stroke_width=0, fill_color=COL[j], fill_opacity=.3).move_to([(nx(max(z)) + nx(min(z))) / 2, Yl[j], 0]) for j, z in enumerate(zip(*M3.values()))]
            self.play(*[LaggedStart(*[FadeIn(q, scale=.3) for q in g], lag_ratio=.2) for g in d], run_time=v.left(.3)); self.play(GrowFromCenter(band[2]), run_time=v.left(.52)); v.until(.6); self.play(GrowFromCenter(band[1]), run_time=.6); v.until(.78); self.play(Flash([nx(30), Yl[1], 0], color=NEWS), run_time=.4); self.play(Flash([nx(14), Yl[1], 0], color=CHOSEN), run_time=.4)
        self.clear_stage(.4)
        ORD = [('Claude', 'b r s'), ('Astra', 'b r s'), ('Gemini', 'b r s'), ('Claude', 'b r s'), ('Astra', 'b r s'), ('Gemini', 'r b s')]; cc = dict(b=BOARD, r=RECIPE, s=ROOMS)
        with self.say(6, .9) as v:
            G = VGroup(); xs = [-4.2, -2.6, -1.0, 1.4, 3.0, 4.6]; heads = VGroup(words('engine', 46).move_to([-2.6, 3.2, 0]), words('memory', 46).move_to([3.0, 3.2, 0])); pl = VGroup(*[words(s, 38, GREY_A).move_to([-6.1, y, 0]) for s, y in (('first', 1.6), ('second', .3), ('last', -1.0))]); [G.add(VGroup(*[RoundedRectangle(corner_radius=.12, width=1.2, height=1.0, stroke_width=0, fill_color=cc[k], fill_opacity=.9).move_to([x, 1.6 - 1.3 * i, 0]) for i, k in enumerate(o.split())], words(m, 32, mc[m]).move_to([x, -1.95, 0]))) for x, (m, o) in zip(xs, ORD)]; key = VGroup(*[VGroup(Square(.26, stroke_width=0, fill_color=c, fill_opacity=.9), words(w, 34, c)).arrange(RIGHT, buff=.15) for w, c in zip(WAY, COL)]).arrange(RIGHT, buff=.8).move_to([0, -3.2, 0])
            self.play(FadeIn(heads), FadeIn(pl), FadeIn(key), LaggedStart(*[FadeIn(g, shift=UP * .3) for g in G], lag_ratio=.25), run_time=v.left(.55)); self.play(Create(Rectangle(width=10.4, height=1.2, stroke_color=WHITE, stroke_width=5).move_to([.2, -1.0, 0])), run_time=v.left(.95))
        self.clear_stage(.6)

class Price(Act):
    key = 'price'
    def construct(self):
        self.part(7); G = Grid(4, 1.0, (-2.6, 0), lead=False).show([(i, j) for i in range(4) for j in range(4) if i != j], BOARD); G.scale(1.0)
        with self.say(0, .4) as v: v.until(.45); self.play(FadeIn(G, scale=.8), run_time=v.left(1))
        pg = VGroup(*[Page(G.spot(i, j), BLACK, .46) for i in range(4) for j in range(4) if i != j]); [[l.set_stroke(BOARD, 3) for l in p[1:]] for p in pg]
        with self.say(1, .5) as v: self.play(G.cells.animate(rate_func=there_and_back).scale(1.06), run_time=v.left(.4)); v.until(.52); self.play(LaggedStart(*[FadeIn(p, scale=1.5) for p in pg], lag_ratio=.12), run_time=v.left(1))
        def big(n, s): return Grid(n, s, (-2.6, 0), names=False, lead=False).show([(i, j) for i in range(n) for j in range(n) if i != j], BOARD).cells
        num = lambda n: VGroup(MathTex(str(n), r'\times', str(n - 1), font_size=60, color=GREY_A), MathTex(str(n * (n - 1)), font_size=150, color=NEWS), words('readings', 44, GREY_A)).arrange(DOWN, buff=.3).move_to([4.0, 0, 0]); a = num(4)
        with self.say(2, .5) as v:
            self.play(FadeIn(a), run_time=.5); v.until(.44); g8, b = big(8, .62), num(8); self.play(FadeOut(pg), FadeOut(G.rows), FadeOut(G.cols), FadeOut(G.cells), FadeIn(g8), FadeOut(a), FadeIn(b), run_time=.6); v.until(.7); g16, c = big(16, .37), num(16); self.play(FadeOut(g8), FadeIn(g16), FadeOut(b), FadeIn(c), run_time=.6)
        with self.say(3, .5) as v: q = VGroup(*[Square(.37 * 8, stroke_color=WHITE, stroke_width=7).move_to([-2.6 + x * .37 * 4, y * .37 * 4, 0]) for x, y in ((-1, 1), (1, 1), (-1, -1), (1, -1))]); self.play(Create(q[0]), run_time=v.left(.4)); v.until(.6); self.play(*[TransformFromCopy(q[0], x) for x in q[1:]], run_time=v.left(1)); f = MathTex(r'n\,(n-1)', font_size=72, color=NEWS).move_to([4.0, 2.7, 0]); self.play(FadeIn(f), run_time=.3)
        S = Strip(14, .4, (3.9, -3.2)); r = np.random.default_rng(2)
        with self.say(4, .5) as v:
            self.play(FadeOut(q), FadeOut(f), c.animate.scale(.8).move_to([4.0, 1.1, 0]), FadeIn(S.box), run_time=.4); self.add(S); fly = [VGroup(Page((0, 0), BOARD, .28)) for _ in range(14)]; src = [g16[r.integers(16)][r.integers(16)].get_center() for _ in fly]; bill = ValueTracker(0); cost = always_redraw(lambda: MathTex(r'\$' * max(1, int(bill.get_value())), font_size=66, color=GREEN_C).move_to([4.0, -1.7, 0])); self.add(cost)
            def put(m, q):
                for i, p in enumerate(m[0]): u = float(np.clip(q * 1.6 - i * .04, 0, 1)); p.move_to(src[i] + (S.cells[i].get_center() - src[i]) * smooth(u)).set_opacity(0 if u <= 0 or u >= 1 else 1); S.cells[i].set_fill(BOARD, .95 if u >= 1 else 0)
            grp = VGroup(VGroup(*fly), S); put(grp, 0); self.add(grp); self.play(live(grp, put, v.left(1)), bill.animate(rate_func=linear).set_value(7.99))
        with self.say(5, .9) as v: cost.clear_updaters(); self.play(Indicate(cost, color=GREEN_C, scale_factor=1.25), run_time=1.2)
        self.clear_stage(.6)

COST = dict(Claude=[1156, 667, 1327], Astra=[650, 648, 1141], Gemini=[497, 516, 867]); GAIN = dict(Claude=[12.6, 32.8, 42.3], Astra=[19.9, 35.0, 41.7], Gemini=[4.8, 20.4, 21.4])
class Frontier(Act):
    key = 'frontier'
    def construct(self):
        x0, y0, w, H = -5.9, -2.9, 10.2, 5.7; px = lambda c: x0 + c / 1450 * w; py = lambda g: y0 + g / 48 * H; at = lambda m, i: np.array([px(COST[m][i]), py(GAIN[m][i]), 0]); ax = Axes2(x0, y0, w, H); tk = VGroup(*[words(f'\\${c}', 30, GREY_B).move_to([px(c), y0 - .3, 0]) for c in (500, 1000)], *[words(f'+{g}\\%', 30, GREY_B).move_to([x0 - .5, py(g), 0]) for g in (10, 20, 30, 40)])
        P = {(m, i): Dot(at(m, i), .13, color=COL[i]).set_z_index(7) for m in COST for i in range(3)}; tag = {'Claude': 'C', 'Astra': 'A', 'Gemini': 'G'}
        with self.say(0, .4) as v: self.play(FadeIn(ax), FadeIn(tk), run_time=.5); self.play(LaggedStart(*[FadeIn(p, scale=.3) for p in P.values()], lag_ratio=.1), run_time=v.left(.8)); key = VGroup(*[VGroup(Dot(radius=.1, color=c), words(n, 34, c)).arrange(RIGHT, buff=.12) for n, c in zip(WAY, COL)]).arrange(DOWN, buff=.16, aligned_edge=LEFT).move_to([5.4, -1.75, 0]); self.play(FadeIn(key), run_time=.3)
        with self.say(1, .4) as v:
            a = words('costs more', 40, GREY_A).move_to([px(1250), y0 - .75, 0]); b = words('faster', 40, GREY_A).next_to(ax[1], UP, .08).shift(RIGHT * .3); self.play(FadeIn(a, shift=RIGHT * .4), run_time=.4); v.until(.28); self.play(FadeIn(b, shift=UP * .3), run_time=.4); v.until(.6); st = VGroup(Star(5, outer_radius=.35, color=NEWS, fill_opacity=1, stroke_width=0), words('best', 44, NEWS)).arrange(RIGHT, buff=.15).move_to([x0 + 1.3, py(44.5), 0]); self.play(FadeIn(st, scale=1.6), run_time=.6)
        g = {}
        def show(i, v, q, lab, side):
            p = at('Claude', i); d = VGroup(DashedLine([p[0], y0, 0], p, color=COL[i], stroke_width=3), DashedLine([x0, p[1], 0], p, color=COL[i], stroke_width=3)); self.play(Create(d), P['Claude', i].animate.scale(1.7), run_time=v.left(q)); t = VGroup(words('Claude', 34, CLAUDE), words(lab, 46, COL[i])).arrange(DOWN, buff=.08).next_to(p, side, .3).shift(UP * .12); self.play(FadeIn(t), run_time=.4); g[i] = (d, t)
        self.play(*[P[k].animate.set_opacity(.35) for k in P if k[0] != 'Claude'], FadeOut(st), run_time=.4)
        with self.say(2, .4) as v: show(0, v, .6, '\\$1160 for 12.6', UP + RIGHT * .5)
        with self.say(3, .4) as v: show(1, v, .5, '\\$670 for 32.8', LEFT + UP * .4); ar = Arrow(at('Claude', 0), at('Claude', 1), buff=.35, color=NEWS, stroke_width=7); v.until(.66); self.play(GrowArrow(ar), run_time=.6)
        with self.say(4, .4) as v: self.play(FadeOut(ar), *[FadeOut(m) for m in g.pop(0)], run_time=.3); show(2, v, .55, '\\$1330 for 42.3', RIGHT + DOWN * .2)
        F = [('Gemini', 0), ('Gemini', 1), ('Astra', 1), ('Astra', 2), ('Claude', 2)]
        with self.say(5, .5) as v:
            self.play(*[FadeOut(m) for i in g for m in g[i]], *[P[k].animate.set_opacity(1) for k in P if k[0] != 'Claude'], *[P['Claude', i].animate.scale(1 / 1.7) for i in range(3)], run_time=.5); s = poly([at(*k) for k in F], stroke_color=WHITE, stroke_width=6); self.play(Create(s), run_time=v.left(.5)); self.play(*[P[k].animate.set_opacity(.3) for k in P if k not in F], run_time=.4); rn = glow(at(*F[0]), NEWS, .12).set_z_index(9); self.play(MoveAlongPath(rn, s), run_time=v.left(1.05)); self.play(FadeOut(rn), run_time=.2)
        O = np.array([x0, y0, 0]); A, B = at('Claude', 1), at('Claude', 2)
        with self.say(6, .4) as v: self.play(FadeOut(s), *[P[k].animate.set_opacity(.15) for k in P if k[0] != 'Claude' or k[1] == 0], *[P['Claude', i].animate.set_opacity(1) for i in (1, 2)], run_time=.4); l1 = Line(O, A, color=RECIPE, stroke_width=8); self.play(Create(l1), run_time=v.left(.6)); t1 = words('\\$20 a point', 52, RECIPE).move_to((O + A) / 2 + np.array([1.75, -.35, 0])); self.play(FadeIn(t1), run_time=.4)
        with self.say(7, .5) as v: l2 = Line(A, B, color=BOARD, stroke_width=8); self.play(Create(l2), run_time=v.left(.3)); t2 = words('\\$70 a point', 52, BOARD).move_to((A + B) / 2 + np.array([-.6, .75, 0])); self.play(FadeIn(t2), run_time=.4); v.until(.55); self.play(l1.animate(rate_func=there_and_back).set_stroke(width=16), run_time=v.left(.76)); self.play(l2.animate(rate_func=there_and_back).set_stroke(width=16), run_time=v.left(1.02))
        self.clear_stage(.5)
        with self.say(8, .5) as v:
            T = words('the memory test, with Gemini', 48, GEMINI).move_to([0, 3.1, 0]); self.play(FadeIn(T), run_time=.4); base = Line([-3.6, -2.2, 0], [3.6, -2.2, 0], color=GREY_B, stroke_width=4); bars = VGroup(*[Rectangle(width=1.7, height=h, stroke_width=0, fill_color=c, fill_opacity=.95).move_to([x, -2.2, 0], aligned_edge=DOWN) for x, h, c in ((-1.8, 32 / 65 * 4, BOARD), (1.8, 4, RECIPE))]); self.play(Create(base), run_time=.3); v.until(.35); self.play(*[GrowFromEdge(b, DOWN) for b in bars], run_time=v.left(.75)); self.play(*[FadeIn(m) for m in (words('\\$32', 60, BOARD).next_to(bars[0], UP, .15), words('\\$65', 60, RECIPE).next_to(bars[1], UP, .15), words('26 passes', 42, BOARD).move_to([-1.8, -2.65, 0]), words('30 passes', 42, RECIPE).move_to([1.8, -2.65, 0]))], run_time=.5)
        with self.say(9, 1) as v: v.until(.5); self.play(FadeIn(words('measure', 60, NEWS).move_to([5.2, .2, 0]), shift=LEFT * .3), run_time=.5)
        self.clear_stage(.6)

class Strong(Act):
    key = 'strong'
    def construct(self):
        X = [-2.6, 2.6]; y0 = -2.6; Y = lambda p: y0 + p / 40 * 5.6; ax = VGroup(*[Line([x, y0, 0], [x, y0 + 5.7, 0], color=GREY_D, stroke_width=4) for x in X], words('one agent', 46, GREY_A).move_to([X[0], y0 - .45, 0]), words('a swarm', 46, GREY_A).move_to([X[1], y0 - .45, 0])); sm, bg = (6.8, 11.3), (13.7, 33.6); c1, c2 = BLUE_B, ASTRA
        with self.say(0, .4) as v: self.play(FadeIn(ax), run_time=.6); d = [Person('', c2, .5).move_to([-1.2, 1.2, 0]), Person('', c1, .22).move_to([1.2, 1.2, 0])]; self.play(FadeIn(d[0], scale=.4), FadeIn(d[1], scale=.4), run_time=.5); v.until(.62); self.play(Indicate(d[1], color=NEWS, scale_factor=1.5), run_time=.7)
        def go(d_, pr, c, nm, v, q):
            a, b = [X[0], Y(pr[0]), 0], [X[1], Y(pr[1]), 0]; self.play(d_.animate.move_to(a).scale(.17 / d_.r), run_time=v.left(.4)); n = words(f'{pr[0]}', 46, c).next_to(a, LEFT, .3); self.play(FadeIn(n), run_time=.25); v.until(.6); e = d_.copy(); l = Line(a, b, color=c, stroke_width=7); self.play(Create(l), e.animate.move_to(b), run_time=v.left(q)); m = words(f'{pr[1]}', 46, c).next_to(b, RIGHT, .3); t = words(nm, 36, c).next_to(m, RIGHT, .3); self.play(FadeIn(m), FadeIn(t), run_time=.3); return VGroup(n, m, t, l, e, d_)
        with self.say(1, .4) as v: g1 = go(d[1], sm, c1, 'DeepSeek\\\\V4.1-Flash', v, .95)
        with self.say(2, .4) as v: g2 = go(d[0], bg, c2, 'GPT-6.3\\\\Astra', v, .95)
        with self.say(3, .5) as v:
            b1 = BraceBetweenPoints([X[0] - 1.15, Y(bg[0]), 0], [X[0] - 1.15, Y(sm[0]), 0], direction=LEFT, color=NEWS); t1 = words('6.9', 54, NEWS).next_to(b1, LEFT, .15); self.play(FadeIn(b1), FadeIn(t1), run_time=.5); v.until(.52); b2 = BraceBetweenPoints([X[1] - .25, Y(sm[1]), 0], [X[1] - .25, Y(bg[1]), 0], direction=LEFT, color=NEWS); t2 = words('22.3', 64, NEWS).next_to(b2, LEFT, .15); self.play(GrowFromCenter(b2), FadeIn(t2), run_time=.7)
        with self.say(4, .9) as v: self.wait(.1)
        self.clear_stage(.6)

class Careful(Act):
    key = 'careful'
    def construct(self):
        self.part(8)
        with self.say(0, .3) as v: q = words('How sure should we be?', 72); self.play(Write(q), run_time=v.left(1))
        with self.say(1, .4) as v:
            self.play(q.animate.scale(.7).move_to([0, 3.2, 0]), run_time=.4); I = VGroup(*[VGroup(VGroup(*[Circle(.24, stroke_width=0, fill_color=c, fill_opacity=.95) for _ in range(n)]).arrange(RIGHT, buff=.2), words(s, 48)).arrange(DOWN, buff=.35).move_to([x, 1.4, 0]) for n, s, c, x in ((1, 'one lab', NEWS, -4.4), (2, 'two jobs', BLUE_B, 0), (3, 'a few runs of each', GREEN_B, 4.4))]); self.play(FadeIn(I[0]), run_time=.4); v.until(.36); self.play(FadeIn(I[1]), run_time=.4); v.until(.58); self.play(FadeIn(I[2]), run_time=.4)
        with self.say(2, .5) as v:
            def boxes(n, x, c, s): return VGroup(VGroup(*[RoundedRectangle(corner_radius=.1, width=1.15, height=.8, stroke_color=c[i], stroke_width=4, fill_color=tint(c[i]), fill_opacity=1) for i in range(n)]).arrange(RIGHT, buff=.2), words(s, 42, GREY_A)).arrange(DOWN, buff=.25).move_to([x, -1.5, 0])
            a, b = boxes(3, -3.4, [ROOMS, RECIPE, BOARD], 'tools'), boxes(2, 3.4, [GREY_A, GREY_A], 'tests'); mk = lambda m: VGroup(SurroundingRectangle(m, buff=.1, color=NEWS, stroke_width=5, corner_radius=.12), words('Letta', 40, NEWS).next_to(m, UP, .2)); self.play(FadeIn(a), FadeIn(b), run_time=.4); self.play(Create(mk(a[0][1])), run_time=v.left(.32)); v.until(.36); self.play(Create(mk(b[0][1])), run_time=.6); v.until(.65); self.play(LaggedStart(*[m.animate(rate_func=there_and_back).shift(UP * .25) for m in a[0]], lag_ratio=.3), run_time=1)
        self.clear_stage(.5); one = Person('', WHITE, .6).move_to([-3.6, 1.3, 0]); team = Crew(4, 1.05, (3.6, 1.3), .26, names=False); tw = team.wires(full(4), BOARD, 2.5)
        with self.say(3, .4) as v: self.play(FadeIn(one, scale=.5), FadeIn(team), FadeIn(tw), run_time=.6); bars = VGroup(*[VGroup(Rectangle(width=3.4, height=.34, stroke_color=GREY_B, stroke_width=3), Rectangle(width=3.3, height=.26, stroke_width=0, fill_color=GREEN_C, fill_opacity=.9)).move_to([x, -.75, 0]) for x in (-3.6, 3.6)]); v.until(.45); self.play(FadeIn(VGroup(bars[0][0], bars[1][0])), *[GrowFromEdge(b[1], LEFT) for b in bars], FadeIn(words('similar budget', 40, GREEN_C).move_to([0, -.75, 0])), run_time=v.left(.85))
        with self.say(4, .5) as v:
            self.play(FadeIn(Tick([-2.4, 1.9, 0], .36, GREEN_C, 10), scale=1.6), run_time=v.left(.3)); v.until(.5); t = lambda m: -5.6 + m / 360 * 11.2; ln = Line([t(0), -2.5, 0], [t(360), -2.5, 0], color=GREY_C, stroke_width=4); b = Rectangle(width=t(95) - t(2), height=.36, stroke_width=0, fill_color=NEWS, fill_opacity=.95).move_to([t(2), -2.5, 0], aligned_edge=LEFT); self.play(Create(ln), GrowFromEdge(b, LEFT), FadeIn(words('minutes', 40, NEWS).next_to(b, DOWN, .2)), FadeIn(VGroup(Line([t(360), -2.75, 0], [t(360), -2.25, 0], color=WHITE, stroke_width=6), words("Letta's 6 hours", 40).move_to([t(325), -3.05, 0]))), run_time=v.left(.95))
        with self.say(5, .3) as v: self.play(*[FadeOut(m) for m in self.mobjects if m not in (one, self.camera.frame)], one.animate.move_to(ORIGIN).scale(1.6), run_time=.9); self.play(one.body.animate(rate_func=there_and_back).set_fill(WHITE, .9), run_time=.8); v.until(.6); self.play(one.animate.shift(LEFT * 3.4), run_time=.5); self.play(LaggedStart(*[FadeIn(words(f'{i + 1}. ?', 100, NEWS).move_to([2.2, 1.1 - 2.2 * i, 0]), shift=LEFT * .3) for i in range(2)], lag_ratio=.5), run_time=.9)
        self.clear_stage(.5)

class Slow(Act):
    key = 'slow'
    def construct(self):
        n = 16; win = RoundedRectangle(corner_radius=.15, width=5, height=3.4, stroke_color=GREY_B, stroke_width=4); bar = Line([-2.5, 1.15, 0], [2.5, 1.15, 0], color=GREY_B, stroke_width=3); dots = VGroup(*[Dot([-2.2 + .25 * i, 1.42, 0], .07, color=c) for i, c in enumerate((RED_C, YELLOW_C, GREEN_C))]); sp = Arc(.55, 0, TAU * .75, color=CHOSEN, stroke_width=10).shift(DOWN * .25); sp.add_updater(lambda m, dt: m.rotate(-dt * 1.6, about_point=DOWN * .25))
        with self.say(0, .4) as v: self.play(Create(win), FadeIn(bar), FadeIn(dots), run_time=.6); self.add(sp); v.until(.72); self.play(FadeIn(words('why?', 64, CHOSEN).move_to([0, -2.5, 0]), shift=UP * .2), run_time=.5)
        sp.clear_updaters(); self.clear_stage(.4)
        def sq(s, at, f=None, c=GREY_B): return VGroup(*[Square(s * .86, stroke_width=0, fill_color=c if f is None or f(i, j) else GREY_E, fill_opacity=.9 if f is None or f(i, j) else .35).move_to([at[0] + (j - 7.5) * s, at[1] + (7.5 - i) * s, 0]) for i in range(n) for j in range(n)])
        F = [lambda i, j: j // 4 == 2, lambda i, j: j % 4 == 1, lambda i, j: i // 4 == 1, lambda i, j: i % 4 == 2]; C = [BLUE_B, PINK, ORANGE, GREEN_B]; X = [-5.25, -1.75, 1.75, 5.25]
        with self.say(1, .4) as v: G = sq(.4, (0, 0)); self.play(live(G, lambda m, q: [s.set_opacity(float(np.clip(q * 340 - k, 0, 1)) * .9) for k, s in enumerate(m)], v.left(.62))); t = MathTex('256', font_size=110).move_to([5.2, 0, 0]); self.play(FadeIn(t), run_time=.4)
        with self.say(2, .4) as v:
            Q = [sq(.19, (x, .2)) for x in X]; P = VGroup(*[Person(str(k + 1), c, .32).move_to([x, 2.6, 0]) for k, (c, x) in enumerate(zip(C, X))]); self.play(FadeOut(t), *[ReplacementTransform(G if k == 0 else G.copy(), q) for k, q in enumerate(Q)], run_time=v.left(.3)); self.play(FadeIn(P), run_time=.3); v.until(.55)
            self.play(LaggedStart(*[AnimationGroup(*[s.animate.set_fill(C[k] if F[k](a // n, a % n) else GREY_E, .95 if F[k](a // n, a % n) else .3) for a, s in enumerate(Q[k])]) for k in range(4)], lag_ratio=.3), run_time=v.left(1.05))
        with self.say(3, .5) as v: T = VGroup(*[MathTex('64', font_size=72, color=c).move_to([x, -2.1, 0]) for c, x in zip(C, X)]); v.until(.35); self.play(LaggedStart(*[FadeIn(t, shift=UP * .2) for t in T], lag_ratio=.25), run_time=v.left(1))
        big = sq(.4, (-1.6, 0)); wall = RoundedRectangle(corner_radius=.15, width=6.9, height=6.9, stroke_color=BOARD, stroke_width=6).move_to([-1.6, 0, 0]); live_ = [True] * 256
        with self.say(4, .3) as v: self.play(FadeOut(T), FadeOut(P), *[q.animate.scale(.42).move_to([5.0, 2.55 - 1.7 * k, 0]) for k, q in enumerate(Q)], FadeIn(big), Create(wall), run_time=v.left(1))
        cnt = MathTex('256', font_size=96).move_to([2.95, 0, 0]); self.add(cnt); cuts = [.18, .5, .7, .9]
        with self.say(5, .7) as v:
            for k in range(4):
                v.until(cuts[k] - .12); now = [live_[a] and F[k](a // n, a % n) for a in range(256)]; m = MathTex(str(sum(now)), font_size=96, color=NEWS if k == 3 else WHITE).move_to(cnt); gone = [big[a] for a in range(256) if live_[a] and not now[a]]; self.play(Q[k].animate(rate_func=rush_into).scale(5).move_to(big).set_opacity(0), *[g.animate(rate_func=rush_into).set_fill(GREY_E, .3) for g in gone], FadeOut(cnt), FadeIn(m), run_time=.55); live_, cnt = now, m
        with self.say(6, 1) as v: s = big[live_.index(True)]; s.set_z_index(9); self.play(s.animate.set_fill(NEWS, 1).scale(1.5), Flash(s, color=NEWS, flash_radius=.55, line_length=.3), run_time=.8); self.play(FadeIn(Circle(.6, color=NEWS, stroke_width=6).move_to(s)), run_time=.4)
        self.clear_stage(.6)

class Note(Act):
    key = 'note'
    def construct(self):
        card = RoundedRectangle(corner_radius=.15, width=8.7, height=4.2, stroke_color=NEWS, stroke_width=5, fill_color=tint(NEWS, .08), fill_opacity=1).move_to([-2.5, .3, 0]); K = [('tried', 'keep the images ready'), ('result', 'no faster'), ('for', 'whoever has the database')]; rows = VGroup(*[VGroup(words(a + ':', 50, NEWS), words(b, 50)) for a, b in K]); [r[0].move_to([-6.5, 1.55 - 1.25 * i, 0], aligned_edge=LEFT) for i, r in enumerate(rows)]; [r[1].next_to(r[0], RIGHT, .3).align_to([-4.6, 0, 0], LEFT) for r in rows]
        with self.say(0, .3) as v: self.play(DrawBorderThenFill(card), run_time=v.left(1))
        with self.say(1, .5) as v:
            for r, q in zip(rows, (.38, .66, 1.05)): self.play(FadeIn(r[0]), Write(r[1]), run_time=v.left(q))
        T = Tree(4, .74); T.set_color(GREY_B).set_opacity(.6); T.shift([4.6, .3, 0]); X = Cross(T.at(1, 0) * 1.0 + np.array([4.6, .3, 0]), .2)
        with self.say(2, .5) as v: self.play(FadeIn(T), run_time=.5); p = glow(card.get_right(), NEWS, .11).set_z_index(12); self.play(p.animate.move_to(X), run_time=v.left(.45)); self.play(FadeOut(p), FadeIn(X, scale=2), T.under(0).animate.set_opacity(.08), run_time=.6)
        with self.say(3, .9) as v:
            self.play(FadeOut(VGroup(card, rows, T, X)), run_time=.4); fr = Rectangle(width=9, height=.9, stroke_color=GREY_B, stroke_width=4); f = Rectangle(width=.02, height=.78, stroke_width=0, fill_color=GREEN_C, fill_opacity=.95).move_to(fr.get_left() + RIGHT * .06, aligned_edge=LEFT); lim = VGroup(Line([2.6, -.95, 0], [2.6, .95, 0], color=CHOSEN, stroke_width=9), words('limit', 50, CHOSEN).move_to([2.6, 1.4, 0])); self.play(FadeIn(fr), FadeIn(lim, scale=1.3), run_time=.4); self.add(f); self.play(live(f, lambda m, q: m.stretch_to_fit_width(.02 + 7.0 * q).move_to(fr.get_left() + RIGHT * .06, aligned_edge=LEFT), max(1.3, v.left(1)), rush_from)); self.play(Flash([2.6, 0, 0], color=CHOSEN), run_time=.4)
        self.clear_stage(.6)

class Doors(Act):
    key = 'doors'
    def construct(self):
        with self.say(0, .3) as v: q = VGroup(*[words('?', 190, c) for c in (BOARD, NEWS, BLUE_B)]).arrange(RIGHT, buff=2.2); self.play(LaggedStart(*[FadeIn(x, scale=.5) for x in q], lag_ratio=.3), run_time=v.left(1))
        n = 24; G = Grid(n, .27, (-2.6, 0), names=False, lead=False); allp = [(i, j) for i in range(n) for j in range(n) if i != j]; G.show(allp, BOARD); keep = {(i, j) for i, j in allp if i // 6 == j // 6 or (i % 6 == 0 and j % 6 == 0)}; num = lambda k: VGroup(MathTex(str(k), font_size=120, color=NEWS), words('lit squares', 42, GREY_A)).arrange(DOWN, buff=.25).move_to([4.2, 0, 0]); a, b = num(len(allp)), num(len(keep))
        with self.say(1, .6) as v: self.play(FadeOut(q), FadeIn(G), FadeIn(a), run_time=.7); v.until(.55); self.play(LaggedStart(*[AnimationGroup(*[G.cells[i][j].animate.set_fill(GREY_E, .15) for i, j in allp if (i, j) not in keep and i // 6 == r]) for r in range(4)], lag_ratio=.25), FadeOut(a), FadeIn(b), run_time=v.left(1))
        self.clear_stage(.4)
        with self.say(2, .5) as v:
            R = [('Claude', CLAUDE), ('Astra', ASTRA), ('Gemini', GEMINI)]; heads = VGroup(*[VGroup(Grid(4, .2, names=False).show(p, c)).move_to([-1.2 + 2.6 * j, 2.6, 0]) for j, (p, c) in enumerate(((star(4), ROOMS), ([(0, 1), (0, 2), (3, 0), (4, 0)], RECIPE), (full(4), BOARD)))]); left = VGroup(*[words(m, 50, c).move_to([-4.6, .9 - 1.5 * i, 0]) for i, (m, c) in enumerate(R)]); cell = VGroup(*[Square(1.15, stroke_color=GREY_C, stroke_width=3).move_to([-1.2 + 2.6 * j, .9 - 1.5 * i, 0]) for i in range(3) for j in range(3)]); self.play(FadeIn(left), run_time=.4); self.play(FadeIn(heads), run_time=.4); self.play(FadeIn(cell), LaggedStart(*[FadeIn(words('?', 60, GREY_A).move_to(c)) for c in cell], lag_ratio=.1), run_time=v.left(1))
        self.clear_stage(.4)
        with self.say(3, 1) as v: C = Crew(6, 2.3, ORIGIN, .2, names=False); self.play(LaggedStart(*[FadeIn(h, scale=.3) for h in C.heads], lag_ratio=.1), run_time=v.left(.45)); w = C.wires(full(6), BOARD, 3); self.play(LaggedStart(*[Create(l) for l in w], lag_ratio=.06), *[h.animate.scale(1.9) for h in C.heads], run_time=v.left(1.05))
        self.clear_stage(.6)

class Recap(Act):
    key = 'recap'
    def construct(self):
        t = words('the whole idea', 80); row = VGroup(*[Square(.2, stroke_color=NEWS, stroke_width=2, fill_color=NEWS, fill_opacity=0) for _ in range(8)]).arrange(RIGHT, buff=.12).next_to(t, DOWN, .55)
        with self.say(0, .4) as v: self.play(FadeIn(t, shift=UP * .2), FadeIn(row), run_time=.5); self.play(LaggedStart(*[s.animate.set_fill(NEWS, 1) for s in row], lag_ratio=.3), run_time=v.left(1.1))
        self.play(FadeOut(t), FadeOut(row), run_time=.4)
        S = VGroup(*[Strip(18, .36, (0, 0)) for _ in range(5)]); K = [urn(18, s) for s in (9, 2, 14, 21, 6)]
        with self.say(1, .4) as v:
            self.play(FadeIn(S[0].box), run_time=.3); self.add(S[0]); self.play(live(S[0], lambda m, q: m.fill(K[0], 18 * q), v.left(.3))); [s.fill(k, 0) for s, k in zip(S[1:], K[1:])]; self.add(*S[1:]); self.play(*[s.animate.shift(UP * (2.2 - 1.1 * i)) for i, s in enumerate(S)], run_time=v.left(.5)); y = [2.2 - 1.1 * i for i in range(5)]; self.play(live(VGroup(*S[1:]), lambda m, q: [s.fill(k, 18 * q) for s, k in zip(m, K[1:])], v.left(1.02)))
        self.play(FadeOut(S), run_time=.4); C = Crew(4, 1.95, (-3.7, 0), .42); G = Grid(4, .92, (3.6, -.2)); W = None
        with self.say(2, .4) as v:
            self.play(FadeIn(C), FadeIn(G), run_time=.4)
            for p, c in ((star(4), ROOMS), ([(0, 1), (0, 2), (3, 0), (4, 0)], RECIPE), (full(4), BOARD)): w = C.wires(p, c, 5); self.play(*([FadeOut(W)] if W else []), FadeIn(w), *[G.cells[i][j].animate.set_fill(c if (i, j) in p else GREY_E, .9 if (i, j) in p else 0) for i, j in full(4)], run_time=.4); W = w; self.wait(max(.05, (v.d - 1.7) / 3))
        gone = VGroup(C, G, W); P = Plan([str(i + 1) for i in range(5)], y=0)
        with self.say(3, .4) as v:
            self.play(FadeOut(gone), LaggedStart(*[FadeIn(m, scale=.6) for m in P], lag_ratio=.15), *[Create(w) for w in P.wires], run_time=v.left(.55)); f = Flats(P, 21); self.add(f); self.play(run(f, 0, 5, v.left(1.1)))
        B = MathTex(r'(1 +', '4', r'\times 0.02)^{36}', font_size=130); B[1].set_color(BOARD)
        with self.say(4, .5) as v: self.play(FadeOut(P), FadeOut(P.wires), FadeOut(f), run_time=.4); T = Tree(5, .95); T.set_color(GREY_B).set_opacity(.4); self.play(FadeIn(T), run_time=.4); w = [Walker(T.trail(l, 5), c) for l, c in ((110, BLUE_B), (150, NEWS), (190, PINK), (225, GREEN_B))]; self.add(*w); self.play(*[x.walk(0, 1, v.left(.55)) for x in w]); v.until(.6); self.play(FadeOut(T), *[FadeOut(x) for x in w], FadeIn(B, scale=.8), run_time=.5); self.play(Circumscribe(B[1], Circle, color=BOARD, stroke_width=7), run_time=v.left(1.05))
        G = Grid(8, .72, ORIGIN, names=False, lead=False); al = [(i, j) for i in range(8) for j in range(8) if i != j]; G.show(al, BOARD); keep = [(i, j) for i, j in al if i // 4 == j // 4 or (i in (0, 4) and j in (0, 4))]
        with self.say(5, .5) as v: self.play(FadeOut(B), FadeIn(G), run_time=.5); v.until(.55); self.play(*[G.cells[i][j].animate.set_fill(GREY_E, .1) for i, j in al if (i, j) not in keep], run_time=v.left(1))
        C = Crew(8, 2.75, (-3.5, 0), .4, names=False); G2 = Grid(8, .6, (3.6, 0), names=False)
        with self.say(6, .3) as v: self.play(FadeOut(G), LaggedStart(*[FadeIn(h, scale=.4) for h in C.heads], lag_ratio=.05), run_time=v.left(.5)); self.play(*[h.body.animate(rate_func=there_and_back).set_fill(WHITE, .9) for h in C.heads], run_time=v.left(1))
        with self.say(7, .4) as v: w = C.wires(full(8), BOARD, 2.6); self.play(FadeIn(G2), run_time=.3); G3 = G2.copy(); [G3.cells[i][j].set_fill(BOARD, .9) for i, j in full(8)]; self.play(LaggedStart(*[Create(l) for l in w], lag_ratio=.03), FadeIn(G3), run_time=v.left(1.05))
        T = Traffic(w, BOARD, 16, 4, 1.2); self.add(T); self.wait(2.2); T.clear_updaters(); self.clear_stage(1)
        self.play(FadeIn(words('Who can hear whom?', 96).move_to(UP * .7)), run_time=1); self.play(FadeIn(words('After ``Studying Swarm Architectures\'\', Letta, December 2026', 36, GREY_A).move_to(DOWN * .9)), run_time=.6); self.wait(3); self.clear_stage(1.2); self.wait(.4)
