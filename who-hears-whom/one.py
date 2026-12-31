"""Parts one and two: why bring a crowd, and three ways to wire it."""
from crowd import *

def small(kind, s=1.):                                     # the three designs as three little grids
    g = Grid(4, .34 * s, names=False); c = dict(rooms=ROOMS, recipe=RECIPE, board=BOARD)[kind]
    return g.show(star(4) if kind == 'rooms' else full(4) if kind == 'board' else [(0, 1), (0, 2), (3, 0), (4, 0)], c)

class Open(Act):
    key = 'open'
    def construct(self):
        C = Crew(8, 2.75, (-2.9, 0), .4, names=False); n = ValueTracker(0); col = [WHITE]
        num = always_redraw(lambda: VGroup(MathTex(f'+{n.get_value():.0f}\\%', font_size=170, color=col[0]), words('engine speed', 46, GREY_A)).arrange(DOWN, buff=.35).move_to([4.1, 0, 0])); self.wait(.8)
        with self.say(0, .5) as v: self.play(LaggedStart(*[FadeIn(h, scale=.3) for h in C.heads], lag_ratio=.12), run_time=v.left(.5)); self.play(LaggedStart(*[h.body.animate(rate_func=there_and_back).set_fill(WHITE, .9) for h in C.heads], lag_ratio=0), run_time=v.left(.95))
        dag = [(0, j) for j in (1, 2, 3)] + [(1, 4), (2, 4), (2, 5), (3, 5)] + [(4, 6), (5, 6), (4, 7), (5, 8)] + [(6, 0), (7, 0), (8, 0)]; W = T = None
        for i, (pairs, c, to) in enumerate(((star(8), ROOMS, 13), (dag, RECIPE, 33), (full(8), BOARD, 42)), 1):
            with self.say(i, .55) as v:
                w = C.wires(pairs, c, 5 if i < 3 else 2.6); col[0] = c
                if W: self.remove(T); self.play(FadeOut(W), run_time=.3)
                else: self.add(num)
                self.play(LaggedStart(*[Create(l) for l in w], lag_ratio=.12 if i < 3 else .03), run_time=.9 if i == 1 else .6); T = Traffic(w, c, (7, 9, 18)[i - 1], i, (.9, 1, 1.3)[i - 1]); self.add(T); self.play(n.animate.set_value(to), run_time=max(.7, v.left(1))); W = w
        with self.say(4, .4) as v: self.play(*[h.body.animate(rate_func=there_and_back).set_fill(WHITE, .9) for h in C.heads], run_time=v.left(.4)); self.play(*[l.animate(rate_func=there_and_back).set_stroke(WHITE, 5) for l in W], run_time=v.left(.95))
        num.clear_updaters(); T.clear_updaters()
        with self.say(5, .1) as v:
            self.play(FadeOut(num), FadeOut(T), FadeOut(W), FadeOut(C), run_time=.7); g = VGroup(*[small(k, 1.5) for k in ('rooms', 'recipe', 'board')]).arrange(RIGHT, buff=1.1).move_to(DOWN * 1.3); t = words('Who can hear whom?', 104).move_to(UP * 1.7)
            self.play(Write(t), run_time=v.left(.7)); self.play(LaggedStart(*[FadeIn(x, scale=.7) for x in g], lag_ratio=.3), run_time=max(1, v.left(1)))
        self.wait(1); self.clear_stage(.6)

class Desk(Act):
    key = 'desk'
    def construct(self):
        self.part(1); S = Strip(26, .46, (0, -1.6)); K = urn(26, 9); me = Person('', WHITE, .5).move_to([0, 2.2, 0]); desk = RoundedRectangle(corner_radius=.12, width=4.2, height=1.7, stroke_color=GREY_B, stroke_width=4).move_to([0, .2, 0])
        P = VGroup(*[Page((-1.35 + .9 * i, .2 + (.12 if i % 2 else -.1)), KIND[K[i]], .5).rotate((-.12, .1, .06, -.08)[i]) for i in range(4)])
        with self.say(0, .5) as v: self.play(FadeIn(me, scale=.5), Create(desk), run_time=.8); self.play(LaggedStart(*[FadeIn(p, shift=DOWN * .5) for p in P], lag_ratio=.4), run_time=v.left(1))
        S.fill(K, 0); ctx = words('the context', 50).next_to(S.box, DOWN, .35)
        with self.say(1, .4) as v:
            self.play(me.animate.scale(.7).move_to([-5.9, 3.1, 0]), ReplacementTransform(desk, S.box), *[ReplacementTransform(P[i], S.cells[i].copy().set_fill(KIND[K[i]], 1)) for i in range(4)], run_time=v.left(.4)); S.fill(K, 4); self.clear(); self.add(me, S); self.play(Write(ctx), run_time=.6)
            end = Line(UP * .55, DOWN * .55, color=CHOSEN, stroke_width=8).move_to(S.box.get_right()); e = words('the end', 40, CHOSEN).next_to(end, UP, .15); v.until(.75); self.play(FadeIn(end, scale=2), FadeIn(e), run_time=.4)
        F = MathTex('P(', r'\text{next idea}', r'\;\mid\;', r'\text{everything on the strip}', ')', font_size=58).move_to([.6, 3.0, 0]); F[1].set_color(NEWS); F[3].set_color(GREY_A); base = -.55; X = [-2.4, -.8, .8, 2.4]
        cnt = lambda k: np.array([1 + sum(np.clip(k - i, 0, 1) for i, z in enumerate(K) if z == c) for c in range(4)]); bars = VGroup(*[Rectangle(width=1.05, height=.1, stroke_width=0, fill_color=c, fill_opacity=1) for c in KIND]); pc = VGroup(*[words('', 34) for _ in KIND])
        def put(k): S.fill(K, k); p = cnt(k) / cnt(k).sum(); [b.stretch_to_fit_height(max(.03, 5.4 * q)).move_to([x, base + max(.03, 5.4 * q) / 2, 0]) for b, q, x in zip(bars, p, X)]
        put(4); line = Line([-3.3, base, 0], [3.3, base, 0], color=GREY_B, stroke_width=3)
        with self.say(2, .3) as v: self.play(FadeOut(ctx), FadeIn(F[0]), FadeIn(F[1], shift=UP * .2), FadeIn(F[4]), run_time=v.left(.4)); self.play(FadeIn(F[2]), FadeIn(F[3], shift=DOWN * .2), S.box.animate(rate_func=there_and_back).set_stroke(WHITE, 8), run_time=v.left(.7)); self.play(Create(line), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=.2), run_time=v.left(1.05))
        with self.say(3, .5) as v: self.play(live(VGroup(S, bars), lambda m, q: put(4 + 22 * q), v.left(1.02), rush_into))
        with self.say(4, 1) as v:
            keep = 17; block = RoundedRectangle(corner_radius=.05, width=1.62, height=.39, stroke_width=0, fill_color=GREY_B, fill_opacity=1).move_to(S.cells[1].get_center() + RIGHT * .16); lab = words('summary', 34, BLACK).move_to(block).set_z_index(9); self.play(FadeOut(line), FadeOut(bars), FadeOut(F), run_time=.4)
            lost = [i for i in range(keep) if i % 4 == 2]; self.play(*[S.cells[i].animate.move_to(block) .set_fill(opacity=.2) for i in range(keep) if i not in lost], *[S.cells[i].animate(rate_func=rush_into).shift(DOWN * 2.6).set_fill(opacity=0) for i in lost], run_time=v.left(.5)); self.remove(*[S.cells[i] for i in range(keep)]); S.cells[:keep].set_fill(opacity=0)
            self.play(FadeIn(block), FadeIn(lab), *[S.cells[i].animate.shift(LEFT * .46 * (keep - 3.8)) for i in range(keep, 26)], run_time=.7); room = Brace(Line(S.box.get_left() + RIGHT * 6.05, S.box.get_right()), UP, buff=.35, color=GREEN_C); a = words('room again', 42, GREEN_C).next_to(room, UP, .15); b = words('something lost', 42, CHOSEN).move_to([-3.4, -3.3, 0]); self.play(FadeIn(room), FadeIn(a), run_time=.4); v.until(.78); self.play(FadeIn(b, shift=DOWN * .2), run_time=.4)
        self.clear_stage(.6)

class Hills(Act):
    key = 'hills'
    def construct(self):
        L = Land(); self.t = 0; self.add(L); turn = Mobject(); turn.add_updater(lambda m, dt: L.yaw.increment_value(dt * .0125)); self.add(turn)
        with self.say(0, .4) as v:
            self.play(L.amp.animate.set_value(.02), run_time=v.left(.5)); up = Arrow([-6.5, -1.6, 0], [-6.5, 1.3, 0], buff=0, color=NEWS, stroke_width=6); u = words('how good', 42, NEWS).next_to(up, UP, .15).shift(RIGHT * .5); self.play(L.amp.animate.set_value(1), GrowArrow(up), FadeIn(u), run_time=max(1.6, v.left(1.05)))
        one = Climber(L, (-4.7, -2.3), WHITE, 3, 60); self.add(one); many = []
        with self.say(1, .5) as v: self.play(Flash(one.head, color=WHITE), run_time=.5); self.play(one.q.animate.set_value(.36), run_time=v.left(1.1))
        S = Strip(18, .3, (3.9, -3.55)); K = [1] * 18; me = Person('', WHITE, .2).move_to([.75, -3.55, 0])
        with self.say(2, .4) as v: self.play(FadeIn(S.box), FadeIn(me), run_time=.4); self.add(S); self.play(live(S, lambda m, q: [c.set_fill(WHITE, float(np.clip(18 * q - i, 0, 1)) * .85) for i, c in enumerate(m.cells)], v.left(1)), one.q.animate(rate_func=linear).set_value(1))
        far = Climber(L, (2.0, -.4), NEWS, 5, 45, .03)
        with self.say(3, .6) as v: x, y = far.top()[:2]; far.set_opacity(0); a = Arrow([x + .15, y + 1.35, 0], [x + .05, y + .25, 0], buff=0, color=NEWS, stroke_width=8); self.play(GrowArrow(a), run_time=.6); v.until(.65); q = words('?', 90, WHITE).next_to(one.head, UP, .25); self.play(FadeIn(q, scale=.5), run_time=.4)
        L.climbers.remove(one)
        with self.say(4, .3) as v:
            five = VGroup(*[VGroup(Person('', c, .2), Strip(8, .2)).arrange(RIGHT, buff=.12) for c in (NEWS, BLUE_B, GREEN_B, PINK, ORANGE)]).arrange(RIGHT, buff=.35).move_to([0, -3.55, 0]); self.play(FadeOut(one), FadeOut(q), FadeOut(a), FadeOut(S), FadeOut(me), run_time=.5); self.play(LaggedStart(*[FadeIn(f, shift=UP * .3) for f in five], lag_ratio=.25), run_time=v.left(1))
        far = Climber(L, (1.7, -.5), NEWS, 5, 45, .03); many = [far] + [Climber(L, s, c, i + 11, 45, .03) for i, (s, c) in enumerate((((-5.0, -2.0), BLUE_B), ((-2.2, 2.6), GREEN_B), ((-.6, -2.6), PINK), ((5.4, -2.4), ORANGE)))]; self.add(*many)
        with self.say(5, .5) as v: self.play(*[Flash(m.head, color=m.c, line_length=.15) for m in many], run_time=.6); self.play(*[m.q.animate.set_value(1) for m in many], *[live(f[1], lambda m, q, c=f[0].c: [x.set_fill(c, float(np.clip(8 * q - i, 0, 1)) * .9) for i, x in enumerate(m.cells)], 1) for f in five], run_time=v.left(1.0)); self.play(Flash(far.top(), color=NEWS, line_length=.4, num_lines=16), run_time=.5)
        with self.say(6, .5) as v: v.until(.55); t = words('more places to start', 60).move_to([-2.2, 3.3, 0]); self.play(Write(t), run_time=v.left(1))
        with self.say(7, .7) as v:
            rings = [Circle(.2, color=NEWS, stroke_width=5).move_to(far.top()) for _ in range(2)]; self.play(FadeOut(t), rings[0].animate(rate_func=rush_from).scale(5).set_stroke(opacity=0), run_time=.8); v.until(.5); Q = VGroup(*[words('?', 64, m.c).move_to(m.top() + UP * .55) for m in many[1:]]); self.play(LaggedStart(*[FadeIn(x, scale=.4) for x in Q], lag_ratio=.2), run_time=v.left(1.1))
        L.clear_updaters(); turn.clear_updaters(); self.remove(turn); self.clear_stage(.7)

class Wiring(Act):
    key = 'grid'
    def construct(self):
        self.part(2); C = Crew(4, 1.95, (-3.7, -.1), .42); G = Grid(4, .92, (3.75, -.35)); said = G.said()
        with self.say(0, .4) as v: self.play(FadeIn(C.heads[0], scale=.4), run_time=.5); l = words('lead', 40).next_to(C.heads[0], UP, .2); self.play(FadeIn(l), run_time=.3); v.until(.6); self.play(LaggedStart(*[FadeIn(h, scale=.4) for h in C.heads[1:]], lag_ratio=.25), run_time=v.left(1.05))
        with self.say(1, .3) as v:
            self.play(LaggedStart(*[FadeIn(c) for r in G.cells for c in r], lag_ratio=.03), run_time=v.left(.25)); self.play(LaggedStart(*[TransformFromCopy(h, r) for h, r in zip(C.heads, G.rows)], lag_ratio=.12), FadeIn(said[0]), run_time=v.left(.6)); v.until(.64); self.play(LaggedStart(*[TransformFromCopy(h, r) for h, r in zip(C.heads, G.cols)], lag_ratio=.12), FadeIn(said[1]), run_time=v.left(1.05))
        with self.say(2, .6) as v:
            a, b = C.seats[1], C.seats[2]; u = (b - a) / np.linalg.norm(b - a); ar = Arrow(a + u * .5, b - u * .5, buff=0, color=NEWS, stroke_width=7); self.play(GrowArrow(ar), C.heads[1].knows(), run_time=v.left(.45)); h = Line(G.rows[1].get_right(), G.spot(1, 2), color=NEWS, stroke_width=5); k = Line(G.cols[2].get_bottom(), G.spot(1, 2), color=NEWS, stroke_width=5); v.until(.6); self.play(Create(h), Create(k), run_time=.5); self.play(*G.light([(1, 2)], NEWS), Flash(G.spot(1, 2), color=NEWS, flash_radius=.5), FadeOut(h), FadeOut(k), run_time=.5)
        with self.say(3, .4) as v:
            self.play(FadeOut(ar), C.heads[1].body.animate.set_fill(tint(GREY_B, .22)).set_stroke(GREY_B), *G.dark(), run_time=.3); W = None; ring = [(i, i % 4 + 1) for i in range(1, 5)] + [(i % 4 + 1, i) for i in range(1, 5)]; pats = [[(0, 1), (1, 2), (2, 3), (3, 4)], ring + [(0, 1), (1, 0)], [(1, 2), (2, 1), (3, 4), (4, 3), (0, 2), (2, 0), (0, 3), (3, 0)], [(i, j) for i, j in full(4) if i < j]]; t = v.left(1) / 4
            for p in pats: w = C.wires(p, NEWS, 5); self.play(*([FadeOut(W)] if W else []), FadeIn(w), *[G.cells[i][j].animate.set_fill(NEWS if (i, j) in p else GREY_E, .9 if (i, j) in p else 0) for i, j in full(4)], run_time=min(.4, t * .5)); self.wait(max(.05, t - .45)); W = w
        with self.say(4, .6) as v:
            H = words('the harness', 50, NEWS).move_to([-3.7, 3.2, 0]); M = words('the mind', 50).move_to([-3.7, -3.35, 0]); self.play(FadeOut(l), FadeIn(H, shift=DOWN * .2), W.animate(rate_func=there_and_back).set_stroke(WHITE, 9), run_time=v.left(.36)); v.until(.38); self.play(FadeIn(M, shift=UP * .2), *[h.body.animate.set_fill(WHITE, .85) for h in C.heads], *[h.name_.animate.set_color(BLACK) for h in C.heads], run_time=v.left(.6)); v.until(.64)
            box = RoundedRectangle(corner_radius=.3, width=5.9, height=5.5, color=NEWS, stroke_width=5).move_to([-3.7, -.1, 0]); self.play(Create(box), *[h.body.animate.set_fill(tint(GREY_B, .22), 1) for h in C.heads], *[h.name_.animate.set_color(WHITE) for h in C.heads], run_time=v.left(1))
        with self.say(5, .7) as v:
            three = VGroup(*[Grid(4, .62, names=False) for _ in range(3)]).arrange(RIGHT, buff=1.2).move_to([0, .1, 0]); self.play(*[FadeOut(m) for m in (box, H, M, W, C, said, G.rows, G.cols)], ReplacementTransform(G.cells, three[1].cells), run_time=.8); self.play(TransformFromCopy(three[1].cells, three[0].cells), TransformFromCopy(three[1].cells, three[2].cells), run_time=.7); N = VGroup(*[words(str(i + 1), 56, c).next_to(three[i], DOWN, .4) for i, c in enumerate((ROOMS, RECIPE, BOARD))]); v.until(.75); self.play(LaggedStart(*[FadeIn(n, shift=UP * .2) for n in N], lag_ratio=.3), run_time=.8)
        self.clear_stage(.6)

XS = [-6.0, -4.5, -3.0, -1.5]
class Rooms(Act):
    key = 'rooms'
    def construct(self):
        C = Crew(4, r=.36, seats=[(-3.75, 3.0)] + [(x, 1.2) for x in XS]); doors = VGroup(*[Square(1.12, stroke_color=ROOMS, stroke_width=4, fill_color=tint(ROOMS, .08), fill_opacity=1).move_to([x, 1.2, 0]) for x in XS]); G = Grid(4, .8, (3.9, -.95)); said = G.said(); T = words('separate rooms', 60, ROOMS).move_to([3.9, 3.25, 0]); lead = C.heads[0]
        with self.say(0, .4) as v: self.play(Write(T), LaggedStart(*[FadeIn(VGroup(d, h), scale=.6) for d, h in zip(doors, C.heads[1:])], lag_ratio=.2), run_time=v.left(.5)); self.play(FadeIn(lead, shift=DOWN * .3), run_time=.4); s = words('``Metaharness\'\'', 40, GREY_A).next_to(T, DOWN, .18); v.until(.62); self.play(FadeIn(s), run_time=.4)
        W = C.wires(star(4), ROOMS, 4)
        with self.say(1, .4) as v:
            P = VGroup(*[Page(lead.get_center() + DOWN * .1, GREY_A, .26) for _ in XS]); self.play(FadeIn(W), run_time=.3); self.play(LaggedStart(*[p.animate.move_to([x, 1.55, 0]) for p, x in zip(P, XS)], lag_ratio=.15), run_time=v.left(.4)); self.play(FadeOut(P), run_time=.2); R = VGroup(*[Page((x, 1.5), ROOMS, .26) for x in XS]); v.until(.5); self.play(FadeIn(R), run_time=.2); self.play(LaggedStart(*[r.animate.move_to(lead) for r in R], lag_ratio=.2), run_time=v.left(1)); self.play(FadeOut(R), run_time=.2)
        with self.say(2, .4) as v: self.play(FadeIn(G), FadeIn(said), run_time=.5); v.until(.3); self.play(LaggedStart(*G.light([(0, j) for j in range(1, 5)], ROOMS), lag_ratio=.2), run_time=v.left(.65)); self.play(LaggedStart(*G.light([(j, 0) for j in range(1, 5)], ROOMS), lag_ratio=.2), run_time=v.left(1.05))
        Rd = Roads(XS, .55, -3.4, [.42, .062, .056, .058])
        with self.say(3, .15) as v: self.play(FadeIn(Rd), run_time=.5); Rd.on = True; v.until(.6); v.until(1)
        self.wait(Rd.left())
        Rd.find(); self.play(C.heads[1].knows(), Flash([XS[0], -3.35, 0], color=NEWS), run_time=.4)
        def send(a, b, t): d = glow(a, NEWS, .1).set_z_index(12); self.play(d.animate.move_to(b), run_time=t); self.remove(d)
        with self.say(4, .2) as v:
            send(C.seats[1], C.seats[0], v.left(.18)); ring = Arc(.62, PI / 2, -TAU, color=NEWS, stroke_width=8).move_to(lead); self.play(Create(ring, rate_func=linear), run_time=v.left(.55)); self.play(lead.knows(), FadeOut(ring), run_time=.25); t = max(.45, (v.left(1.0) - .3) / 3)
            for j in (2, 3): send(C.seats[0], C.seats[j], t); Rd.tell(j - 1); self.play(C.heads[j].knows(), run_time=.15)
        with self.say(5, .3) as v: b = SurroundingRectangle(VGroup(Rd.lane[3], doors[3]), buff=.12, color=CHOSEN, corner_radius=.12, stroke_width=4); self.play(Create(b), run_time=.6); v.until(.75); send(C.seats[0], C.seats[4], .8); Rd.tell(3); self.play(C.heads[4].knows(), run_time=.2)
        Rd.on = False
        with self.say(6, .7) as v: self.play(FadeOut(b), run_time=.3); self.play(*[Rd.waste[i].animate(rate_func=there_and_back).set_stroke(width=20) for i in (1, 2, 3)], run_time=v.left(1))
        Rd.clear_updaters(); self.clear_stage(.6)

def Code(lines, size=40): return VGroup(*[Tex(r'\texttt{' + l + '}', font_size=size) for l in lines]).arrange(DOWN, buff=.24, aligned_edge=LEFT)
class Recipe(Act):
    key = 'recipe'
    def construct(self):
        T = words('a recipe', 60, RECIPE).move_to([4.6, 3.25, 0]); s = words('``Dynamic Workflows\'\'', 40, GREY_A).next_to(T, DOWN, .18); K = Code(['drafts = parallel(tasks, agent)', 'best\\ \\ \\ = drafts.filter(d => d.ok)', 'return merge(best)']).move_to([-3.1, 2.75, 0]); box = SurroundingRectangle(K, buff=.28, corner_radius=.12, color=RECIPE, stroke_width=3); L = Person('L', r=.34, lead=True).next_to(box, LEFT, .2)
        VGroup(K, box, L).shift(LEFT * (L.get_left()[0] + 6.85)); G = Grid(4, .7, (4.75, -1.0)); said = G.said(30)
        with self.say(0, .4) as v: self.play(FadeIn(L, scale=.5), Write(T), run_time=.6); self.play(Create(box), LaggedStart(*[Write(k) for k in K], lag_ratio=.6), run_time=v.left(.62)); self.play(FadeIn(s), run_time=.4)
        Y = [.35, -.75, -1.85, -2.95]; tx, ax, fx, mx = -6.3, -3.9, -1.7, .55; tasks = VGroup(*[Page((tx, y), GREY_A, .36) for y in Y]); gate = Line([fx, .8, 0], [fx, -3.4, 0], color=RECIPE, stroke_width=5); join = VGroup(*[Line([fx + .15, y, 0], [mx - .45, -1.3, 0], color=GREY_D, stroke_width=2.5) for y in Y]); end = Square(.8, stroke_color=RECIPE, stroke_width=4, fill_color=tint(RECIPE), fill_opacity=1).move_to([mx, -1.3, 0]); go = VGroup(*[Line([tx + .3, y, 0], [ax - .45, y, 0], color=GREY_D, stroke_width=2.5) for y in Y]); go2 = VGroup(*[Line([ax + .45, y, 0], [fx - .1, y, 0], color=GREY_D, stroke_width=2.5) for y in Y]); hi = lambda i: SurroundingRectangle(K[i], buff=.08, color=NEWS, corner_radius=.06, stroke_width=3)
        with self.say(1, .4) as v:
            h = hi(0); self.play(Create(h), FadeIn(tasks), LaggedStart(*[Create(g) for g in go], lag_ratio=.1), run_time=v.left(.3)); v.until(.36); self.play(Transform(h, hi(1)), Create(gate), LaggedStart(*[Create(g) for g in go2], lag_ratio=.1), run_time=v.left(.62)); v.until(.72); self.play(Transform(h, hi(2)), FadeIn(end, scale=.5), Create(join), run_time=v.left(1))
        A = VGroup(*[Person(str(i + 1), r=.36).move_to([ax, y, 0]) for i, y in enumerate(Y)]); D = VGroup(*[Page((ax, y), NEWS, .32) for y in Y])
        with self.say(2, .3) as v:
            self.play(Transform(h, hi(0)), LaggedStart(*[FadeIn(a, scale=.2) for a in A], lag_ratio=.1), run_time=v.left(.4)); self.play(*[t.copy().animate.move_to(a).set_opacity(0) for t, a in zip(tasks, A)], *[a.body.animate(rate_func=there_and_back).set_fill(RECIPE, .7) for a in A], run_time=v.left(.72)); self.play(*[d.animate.move_to([fx - .35, y, 0]) for d, y in zip(D, Y)], LaggedStart(*[FadeOut(a, scale=.2) for a in A], lag_ratio=.1), run_time=v.left(1.1))
        with self.say(3, .3) as v:
            self.play(FadeIn(G), FadeIn(said), D.animate.set_opacity(0), *[FadeIn(a, scale=.3) for a in A], run_time=.5); r = [Circle(.36, color=NEWS, stroke_width=5).move_to(A[1]) for _ in range(2)]; v.until(.5); wall = VGroup(*[Line([ax - .7, (a + b) / 2, 0], [ax + .7, (a + b) / 2, 0], color=CHOSEN, stroke_width=5) for a, b in zip(Y, Y[1:])]); self.play(FadeIn(wall[:2]), A[1].knows(), run_time=.3); self.play(r[0].animate(rate_func=rush_from).scale(1.5).set_stroke(opacity=0), run_time=.4); self.play(r[1].animate(rate_func=rush_from).scale(1.5).set_stroke(opacity=0), run_time=.4)
        with self.say(4, .9) as v:
            D.move_to([ax, sum(Y) / 4, 0]).set_opacity(1); self.play(FadeOut(wall[:2]), *[d.animate.move_to([fx - .35, y, 0]) for d, y in zip(D, Y)], *[FadeOut(a, scale=.3) for a in A], LaggedStart(*G.light([(j, 0) for j in range(1, 5)], RECIPE), lag_ratio=.1), Transform(h, hi(1)), run_time=v.left(.4)); bad = 2
            self.play(*[d.animate.move_to([mx, -1.3, 0]).scale(.7) for i, d in enumerate(D) if i != bad], D[bad].animate(rate_func=rush_into).shift(DOWN * 1.6).set_opacity(0), *[G.cells[j][0].animate.set_fill(GREY_E, 0) for j in range(1, 5)], *G.light([(0, 2), (0, 3)], RECIPE), run_time=v.left(.8)); self.play(Transform(h, hi(2)), end.animate.set_fill(NEWS, .8), *[FadeOut(d) for d in D], Flash(end, color=NEWS, flash_radius=.6), *[G.cells[0][j].animate.set_fill(GREY_E, 0) for j in (2, 3)], run_time=.7)
        self.clear_stage(.6)

class Wall(Act):
    key = 'wall'
    def construct(self):
        T = words('a noticeboard', 60, BOARD).move_to([3.9, 3.25, 0]); s = words('``Message Board\'\'', 40, GREY_A).next_to(T, DOWN, .18); big = RoundedRectangle(corner_radius=.15, width=7.2, height=4.9, stroke_color=BOARD, stroke_width=5, fill_color=tint(BOARD, .1), fill_opacity=1).move_to([0, -1.0, 0])
        with self.say(0, .3) as v: self.play(Write(T), DrawBorderThenFill(big), run_time=v.left(.55)); self.play(FadeIn(s), run_time=.4)
        tabs = VGroup(*[words(r'\# ' + n, 40, BOARD if i == 0 else GREY_B).move_to([-2.35, .9 - .6 * i, 0], aligned_edge=LEFT).align_to([-3.35, 0, 0], LEFT) for i, n in enumerate(('speed', 'bugs', 'ideas'))]); cut = Line([-1.45, 1.3, 0], [-1.45, -3.3, 0], color=GREY_D, stroke_width=3); Cc = [BLUE_B, PINK, ORANGE, GREEN_B]
        def msg(i, y, w, dx=0): return VGroup(Circle(.17, stroke_width=0, fill_color=Cc[i], fill_opacity=1).move_to([-1.05 + dx, y, 0]), *[RoundedRectangle(corner_radius=.05, width=q, height=.12, stroke_width=0, fill_color=GREY_A, fill_opacity=.9).move_to([-.7 + dx + q / 2, y + .09 - .22 * k, 0]) for k, q in enumerate((w, w * .6))])
        M = [msg(0, .95, 3.4), msg(1, .3, 2.6, .55), msg(2, -.35, 3.0, .55), msg(3, -1.05, 3.5), msg(1, -2.3, 2.7)]; dm = VGroup(words('private', 32, GREY_A).move_to([-2.45, -2.3, 0]), DashedLine([-1.3, -1.7, 0], [3.4, -1.7, 0], color=GREY_D, stroke_width=3))
        with self.say(1, .4) as v: self.play(Create(cut), run_time=.3); v.until(.42); self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * .2) for t in tabs], lag_ratio=.2), FadeIn(M[0]), run_time=.6); v.until(.62); self.play(LaggedStart(FadeIn(M[1], shift=RIGHT * .2), FadeIn(M[2], shift=RIGHT * .2), FadeIn(M[3]), lag_ratio=.3), run_time=.7); self.play(FadeIn(dm), FadeIn(M[4]), run_time=.5)
        seats = [(-6.0, 3.0)] + [(x, 1.2) for x in XS]; C = Crew(4, r=.36, seats=seats); G = Grid(4, .8, (3.9, -.95)); said = G.said(); B = Board(1.5, .95).move_to([-3.3, 3.0, 0])
        with self.say(2, .3) as v: self.play(FadeOut(VGroup(tabs, cut, dm, *M)), ReplacementTransform(big, B), run_time=.6); self.play(LaggedStart(*[FadeIn(h, scale=.5) for h in C.heads], lag_ratio=.1), FadeIn(G), FadeIn(said), run_time=v.left(.5)); W = VGroup(*[Line(np.array(s) + (B.get_center() - np.array(s)) / np.linalg.norm(B.get_center() - np.array(s)) * .5, B.get_center(), color=BOARD, stroke_width=4) for s in C.seats]); self.play(LaggedStart(*[AnimationGroup(*G.light([(i, j) for j in range(5) if j != i], BOARD), Create(W[i])) for i in range(5)], lag_ratio=.25), run_time=v.left(1.05))
        with self.say(3, .3) as v: self.play(C.heads[0].body.animate(rate_func=there_and_back).set_fill(WHITE, .9), run_time=v.left(.45)); d = [glow(C.seats[i], NEWS, .09).set_z_index(12) for i in (2, 4)]; self.play(*[x.animate.move_to(B) for x in d], run_time=.5); self.play(d[0].animate.move_to(C.seats[3]), d[1].animate.move_to(C.seats[1]), run_time=.5); self.remove(*d)
        Rd = Roads(XS, .55, -3.4, [.42, .062, .056, .058]); self.play(FadeIn(Rd), run_time=.4); Rd.on = True; self.wait(1.4)
        with self.say(4, 1.3) as v:
            self.wait(Rd.left())
            Rd.find(); self.play(C.heads[1].knows(), Flash([XS[0], -3.35, 0], color=NEWS), run_time=.35); d = glow(C.seats[1], NEWS, .1).set_z_index(12); self.play(d.animate.move_to(B), run_time=.5); self.remove(d); r = Circle(.4, color=NEWS, stroke_width=6).move_to(B); self.play(r.animate(rate_func=rush_from).scale(7).set_stroke(opacity=0), C.heads[0].knows(), run_time=.45)
            for j in (3, 2, 4): Rd.tell(j - 1); self.play(C.heads[j].knows(), run_time=.18)
        Rd.on = False; Rd.clear_updaters(); self.clear_stage(.6)

class Race(Act):
    key = 'race'
    def construct(self):
        X = [-6.55, -1.85, 2.85]; w, h, y0, T = 3.7, 2.5, -2.75, 9.; name = ['separate rooms', 'a recipe', 'a noticeboard']; col = [ROOMS, RECIPE, BOARD]; know = [[1, 2.9, 4.2, 5.4, 6.6], [1, 7, 7, 7, 7], [1, 1.7, 2.0, 2.3, 2.6]]; order = [[1, 0, 2, 3, 4], [1, 0, 2, 3, 4], [1, 3, 0, 2, 4]]
        C = [Crew(4, .95, (x + w / 2, 1.75), .2, names=False) for x in X]; W = [C[0].wires(star(4), ROOMS, 3), VGroup(), C[2].wires(full(4), BOARD, 2.2)]; N = VGroup(*[words(n, 42, c).move_to([x + w / 2, 3.45, 0]) for n, c, x in zip(name, col, X)]); A = VGroup(*[Axes2(x, y0, w, h) for x in X]); tl = VGroup(*[words('time', 30, GREY_A).move_to([x + w - .1, y0 - .32, 0]) for x in X]); yl = words('how many know', 30, GREY_A).move_to([X[0] + 1.0, y0 + h + .55, 0]); note = words('Our picture, not a measurement', 28, GREY_B).move_to([0, -3.75, 0])
        px = lambda x, t: x + t / T * w; py = lambda k: y0 + k / 5 * h
        def steps(j, t): n = lambda s: sum(k <= s for k in know[j]); P = [[px(X[j], 0), py(0), 0]]; [P.extend([[px(X[j], k), P[-1][1], 0], [px(X[j], k), py(i + 1), 0]]) for i, k in enumerate(know[j]) if k <= t]; return P + [[px(X[j], t), P[-1][1], 0]]
        cur = VGroup(*[VMobject(stroke_color=c, stroke_width=6) for c in col]); sweep = VGroup(*[Line([x, y0, 0], [x, y0 + h, 0], color=GREY_C, stroke_width=2) for x in X])
        def put(t):
            for j in range(3):
                cur[j].set_points_as_corners(steps(j, max(t, .001))); sweep[j].move_to([px(X[j], t), y0 + h / 2, 0])
                for i, k in enumerate(know[j]): b = C[j].heads[order[j][i]].body; b.set_fill(tint(NEWS, .8) if t >= k else tint(b.get_stroke_color(), .22), 1)
        with self.say(0, .2) as v: self.play(FadeIn(N), *[FadeIn(c) for c in C], *[Create(x) for x in W], run_time=v.left(.3)); self.play(FadeIn(A), FadeIn(tl), FadeIn(yl), FadeIn(note), run_time=.5); put(0); self.add(cur, sweep); self.play(live(cur, lambda m, q: put(1.05 * q), v.left(.98))); self.play(*[Flash(c.heads[1], color=NEWS, line_length=.12, flash_radius=.32) for c in C], run_time=.35)
        with self.say(1, .1) as v: v.until(.38); self.play(live(cur, lambda m, q: put(1.05 + 1.75 * q), v.left(1.05)))
        with self.say(2, .1) as v: self.play(live(cur, lambda m, q: put(2.8 + 3.7 * q), v.left(1.1)))
        with self.say(3, .4) as v: self.play(live(cur, lambda m, q: put(6.5 + .45 * q), v.left(.55))); self.play(live(cur, lambda m, q: put(6.95 + 2.05 * q), v.left(1)))
        def dark(j): P = [p for p in steps(j, T)]; i = next(k for k, p in enumerate(P) if p[1] > py(0) + .01); return Polygon(*P[i:], [px(X[j], T), py(5), 0], [px(X[j], 1), py(5), 0], stroke_width=0, fill_color=CHOSEN, fill_opacity=.38).set_z_index(-1)
        with self.say(4, .4) as v:
            D = VGroup(*[dark(j) for j in range(3)]); self.play(FadeOut(sweep), LaggedStart(*[FadeIn(d) for d in D], lag_ratio=.3), run_time=v.left(.35)); area = [sum(k - 1 for k in ks) for ks in know]; cap = words('time spent not knowing', 36, CHOSEN).move_to([0, y0 + h + .55, 0]); L = VGroup(*[words(f'{a:.0f}', 60, WHITE if j < 2 else CHOSEN).move_to([px(x, (2.35, 4, 3.9)[j]), py((3.9, 3, 3)[j]), 0]) for j, (a, x) in enumerate(zip(area, X))]); self.play(FadeIn(cap), LaggedStart(*[FadeIn(l, scale=.6) for l in L], lag_ratio=.3), run_time=.8)
        with self.say(5, 1) as v: self.play(*[d.animate(rate_func=there_and_back).set_fill(opacity=.8) for d in D], run_time=v.left(1))
        self.clear_stage(.6)

class Demand(Act):
    key = 'demand'
    def construct(self):
        self.part(3); K = VGroup(*[VGroup(words(f'{i + 1}.', 46, GREY_A), Line(ORIGIN, RIGHT * w, color=FIXED, stroke_width=9)).arrange(RIGHT, buff=.3) for i, w in enumerate((3.6, 2.9, 3.3, 2.5, 3.0))]).arrange(DOWN, buff=.34, aligned_edge=LEFT).move_to([-2.6, 0, 0]); box = SurroundingRectangle(K, buff=.4, corner_radius=.15, color=FIXED, stroke_width=4)
        with self.say(0, .3) as v: self.play(Create(box), run_time=v.left(.9))
        go = VGroup(Line([2.6, -2, 0], [2.6, 2, 0], color=WHITE, stroke_width=6), words('start', 56).move_to([4.0, 0, 0]), Arrow([2.9, -.75, 0], [5.3, -.75, 0], buff=0, stroke_width=6))
        with self.say(1, .5) as v: self.play(LaggedStart(*[AnimationGroup(FadeIn(k[0]), Create(k[1])) for k in K], lag_ratio=.6), run_time=v.left(.7)); self.play(FadeIn(go), run_time=.4)
        with self.say(2, .6) as v: self.play(FadeOut(go), FadeOut(K), FadeOut(box), run_time=.5); v.until(.72); self.play(Write(words('``depends\'\'', 110)), run_time=.9)
        self.clear_stage(.4)
