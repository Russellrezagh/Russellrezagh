"""Two Kinds of Depends. Eight short acts; each is a scene, so they can be rendered side by side and joined."""
from world import *
FLAT = ['collect', 'read', 'drop', 'score', 'rank']
def formula(new, job, old, cj=FIXED, size=84): return MathTex(new, '=', job, '(', old, ')', font_size=size).set_color_by_tex(job, cj).set_color_by_tex(new, RESULT).set_color_by_tex(old, RESULT)

class A_Hook(Act):
    key = 'hook'
    def construct(self):
        a, b = Step('step 1', GREY_B, 1.9, 1.3, 44).move_to(LEFT * 2.6), Step('step 2', GREY_B, 1.9, 1.3, 44).move_to(RIGHT * 2.6); w = Arrow(a.out, b.inn, buff=.12, color=WHITE, stroke_width=6); q = Tex('``depends\'\'', font_size=54).next_to(w, UP, .25); self.wait(.7)
        with self.say(0) as v:
            self.play(FadeIn(a, shift=RIGHT * .4), FadeIn(b, shift=LEFT * .4), run_time=.6); self.play(GrowArrow(w), Write(q), run_time=.8); r = glow(a.out); self.add(r); self.play(r.animate(rate_func=smooth).move_to(b.inn), run_time=v.left()); self.remove(r)
        top = VGroup(a, w, b); hi, lo = top.copy().scale(.72).move_to(UP * 1.75), top.copy().scale(.72).move_to(DOWN * 1.75)
        for g, c in ((hi, FIXED), (lo, CHOSEN)): g[1].set_color(c)
        with self.say(1) as v: self.play(ReplacementTransform(top, hi), TransformFromCopy(top.copy(), lo), q.animate.scale(.9).move_to(ORIGIN), run_time=1.2)
        ghost = [RegularPolygon(n, color=CHOSEN, stroke_width=5, fill_color=tint(CHOSEN), fill_opacity=1).scale(.72).move_to(lo[2]).set_z_index(6) for n in (3, 5, 4, 8, 6)]
        with self.say(2, .8) as v:
            self.play(hi[2].body.animate.set_stroke(FIXED).set_fill(tint(FIXED, .3)), FadeOut(lo[2].name_), FadeOut(lo[2].ports), ReplacementTransform(lo[2].body, ghost[0]), run_time=.5); g = ghost[0]
            for n in ghost[1:]: self.play(Transform(g, n), run_time=.34)
            self.play(FadeIn(Cross(lo[2].get_center(), .5, WHITE, 9), scale=1.6), run_time=.35)
        self.clear_stage(.5)

class B_Step(Act):
    key = 'step'
    def construct(self):
        m = Step('', FIXED, 3, 2.3); cog = VGroup(Circle(.52, stroke_width=0, fill_color=FIXED, fill_opacity=1), *[Rectangle(width=.2, height=.26, stroke_width=0, fill_color=FIXED, fill_opacity=1).move_to(UP * .58).rotate(i * TAU / 8, about_point=ORIGIN) for i in range(8)], Circle(.2, stroke_width=0, fill_color=tint(FIXED), fill_opacity=1)).set_z_index(6)
        with self.say(0) as v: self.play(DrawBorderThenFill(m.body), FadeIn(m.ports), run_time=1); self.play(FadeIn(cog, scale=.4), run_time=.5)
        L = [Tex(s, font_size=46).move_to([x, -1.9, 0]) for s, x in (('something goes in', -4.6), ('one job is done', 0), ('something comes out', 4.6))]; L[1].set_color(FIXED); L[2].set_color(RESULT); raw = Square(.42, stroke_width=0, fill_color=WHITE, fill_opacity=1).move_to(LEFT * 5.6).rotate(.4)
        with self.say(1, .7) as v:
            self.play(FadeIn(raw), FadeIn(L[0], shift=UP * .2), run_time=.4); self.play(raw.animate(rate_func=rush_into).move_to(m.inn).rotate(-1.9), run_time=v.left(.3)); self.remove(raw)
            self.play(FadeIn(L[1], shift=UP * .2), Rotate(cog, TAU * .75), m.body.animate(rate_func=there_and_back).set_fill(tint(FIXED, .6)), run_time=v.left(.62)); r = glow(m.out, r=.16); self.play(r.animate(rate_func=rush_from).move_to(RIGHT * 5.4), Rotate(cog, TAU * .2, rate_func=rush_from), FadeIn(L[2], shift=UP * .2), run_time=v.left())
        self.clear_stage(.5)

class C_Flat(Act):
    key = 'flat'
    def construct(self):
        F = self.camera.frame; P = Plan(FLAT, y=.6); f = Flats(P, 7)
        with self.say(0) as v: h = Tex('looking for a flat', font_size=64); self.play(Write(h), run_time=v.left(.9))
        with self.say(1, .5) as v:
            self.play(h.animate.scale(.72).move_to(UP * 3.1), run_time=.6); v.until(.42); self.play(LaggedStart(*[FadeIn(m, scale=.6) for m in P], lag_ratio=.42), LaggedStart(*[Create(w) for w in P.wires], lag_ratio=.42), run_time=v.left())
        with self.say(2) as v: box = SurroundingRectangle(P, buff=.28, corner_radius=.2, color=FIXED, stroke_width=3); t = Tex('all here before we start', font_size=44, color=FIXED).next_to(box, DOWN, .3); self.play(Create(box), Write(t), run_time=min(1.4, v.left()))
        self.play(FadeOut(box), FadeOut(t), run_time=.4); self.add(f)
        with self.say(3) as v: self.play(F.animate.set(width=8.6).move_to(P[0].get_center() + RIGHT * 2.1), FadeOut(h), run_time=v.left(.45)); self.play(run(f, 0, 1, v.left(1.05)))
        with self.say(4) as v: self.play(run(f, 1, 2, v.left(.42)), F.animate.shift(RIGHT * 2.2)); v.until(.5); self.play(run(f, 2, 3, v.left(1.15)), F.animate.shift(RIGHT * 2.4))
        with self.say(5, .5) as v: self.play(run(f, 3, 4, v.left(.45)), F.animate.shift(RIGHT * 1.8)); self.play(run(f, 4, 5, v.left(1)), F.animate.shift(RIGHT * 1.1))
        self.play(F.animate.set(width=config.frame_width).move_to(ORIGIN), run_time=1.1)
        with self.say(6) as v:
            for w in P.wires: self.play(ShowPassingFlash(w.copy().set_stroke(RESULT, 9).set_z_index(9), time_width=.8), w.animate.set_color(RESULT), run_time=v.d * .17)
            v.until(.72); t = Tex('waits for the one before', font_size=44, color=RESULT).move_to(DOWN * 1.35); self.play(FadeIn(t, shift=UP * .2), run_time=.4)
        self.play(FadeOut(t), *[w.animate.set_color(GREY_D) for w in P.wires], FadeOut(f), run_time=.35)
        with self.say(7, .1) as v:
            for seed, q in ((21, .55), (5, 1.05)): g = Flats(P, seed); self.add(g); self.play(run(g, 0, 5, v.left(q))); self.remove(g) if seed == 21 else None
        with self.say(8) as v: f2 = Flats(P, 33); self.remove(g); self.add(f2); self.play(run(f2, 0, 5, v.left(.62))); box = SurroundingRectangle(P, buff=.28, corner_radius=.2, color=FIXED, stroke_width=4); self.play(Create(box), run_time=v.left(1.1))
        E = formula('r_2', 'f', 'r_1').move_to(DOWN * 2.05)
        with self.say(9) as v: self.play(FadeOut(box), run_time=.3); self.play(FadeIn(E[0], shift=UP * .3), FadeIn(E[1]), run_time=v.left(.45)); self.play(FadeIn(E[2], scale=1.8), run_time=v.left(.62)); self.play(FadeIn(E[3]), FadeIn(E[5]), FadeIn(E[4], shift=UP * .3), run_time=v.left(.95))
        with self.say(10, .9) as v:
            r = SurroundingRectangle(E[2], buff=.09, corner_radius=.1, color=FIXED); t = Tex('fixed in advance', font_size=42, color=FIXED).next_to(r, DOWN, .3); self.play(Create(r), Write(t), run_time=v.left(.38)); v.until(.72)
            b = Brace(P, UP, buff=.25, color=WHITE); n = Tex('a recipe', font_size=60).next_to(b, UP, .15); self.play(GrowFromCenter(b), Write(n), run_time=v.left(1.05))
        self.clear_stage(.6)

class D_Leak(Act):
    key = 'leak'
    def construct(self):
        a = Step('look under\\\\the sink', FIXED, 2.5, 1.5, 42).move_to(LEFT * 4.6); dash = DashedVMobject(RoundedRectangle(corner_radius=.15, width=2.7, height=1.5, color=CHOSEN, stroke_width=4), num_dashes=34); q = Tex('?', font_size=110, color=CHOSEN); ghost = VGroup(dash, q).move_to(RIGHT * 1.2); w = DashedLine(a.out, ghost[0].get_left(), color=GREY_D, stroke_width=3)
        W = [('wet', BLUE_B, 'check\\\\the pipe', 2.3), ('dry', RESULT, 'check\\\\the wall', 0), ('next door', PINK, 'call the\\\\landlord', -2.3)]
        with self.say(0) as v: self.play(FadeIn(a, shift=RIGHT * .5), run_time=.7); d = glow(LEFT * 7.3, WHITE); self.play(d.animate(rate_func=rush_into).move_to(a.inn), run_time=v.left(.8)); self.remove(d); self.play(UpdateFromAlphaFunc(a, lambda m, u: m.hot(np.sin(PI * u))), run_time=v.left(1.1))
        with self.say(1, .7) as v: self.play(Create(w), Create(dash), FadeIn(q, scale=2), run_time=v.left())
        seen = VGroup()
        for i, (word, c, job, y) in enumerate(W):
            with self.say(2 + i, .25) as v:
                r = glow(a.out, c, .12); t = Tex(word, font_size=50, color=c).move_to([(a.out[0] + dash.get_left()[0]) / 2, .42, 0]); self.play(FadeIn(r, scale=.3), FadeIn(t, shift=UP * .2), run_time=v.left(.34)); self.play(r.animate.move_to(dash.get_left()), run_time=v.left(.55)); m = Step(job, c, 2.7, 1.5, 42).move_to(ghost); self.play(ReplacementTransform(ghost.copy(), m), Flash(m.get_left(), color=c, line_length=.25), FadeOut(r), ghost.animate.set_opacity(0), run_time=.45)
            k = VGroup(m, t); seen.add(k); self.play(m.animate.move_to([5.2, y, 0]).scale(.86), t.animate.scale(.72).move_to([5.2, y + .87, 0]), run_time=.45)
            if i < 2: ghost.set_opacity(1); dash.set_fill(opacity=0); self.play(FadeIn(ghost), run_time=.2)
        fan = VGroup(*[Line(a.out, s[0].inn, color=s[0].color_, stroke_width=4) for s in seen])
        with self.say(5, .5) as v:
            self.play(FadeOut(w), LaggedStart(*[Create(l) for l in fan], lag_ratio=.2), *[s[1].animate.scale(1.25).move_to(p) for s, p in zip(seen, ([.5, 1.75, 0], [.9, .33, 0], [.5, -1.8, 0]))], run_time=v.left(.5)); r = glow(a.out, RESULT, .13); self.play(r.animate.move_to(seen[1][0].inn), *[l.animate.set_stroke(opacity=.18) for l in (fan[0], fan[2])], *[seen[j].animate.set_opacity(.22) for j in (0, 2)], UpdateFromAlphaFunc(seen[1][0], lambda m, u: m.hot(u)), run_time=v.left())
        with self.say(6, 1.3) as v:
            self.play(FadeOut(r), *[FadeOut(x) for x in (a, fan, seen)], run_time=.5); E = formula('r_2', 'f', 'r_1', size=100); self.play(FadeIn(E), run_time=.5); v.until(.42)
            G = MathTex('f', '=', 'g', '(', 'r_1', ')', font_size=130).set_color_by_tex('r_1', RESULT); G[0].set_color(CHOSEN); self.play(ReplacementTransform(E[2], G[0], path_arc=-PI / 3), ReplacementTransform(E[4], G[4]), FadeOut(E[0], shift=LEFT), ReplacementTransform(E[1], G[1]), ReplacementTransform(E[3], G[3]), ReplacementTransform(E[5], G[5]), FadeIn(G[2]), run_time=v.left(.9))
            c = CurvedArrow(G[4].get_top() + UP * .15, G[0].get_top() + UP * .15, angle=PI / 2.4, color=RESULT, stroke_width=6); t = Tex('the result picks the job', font_size=50, color=CHOSEN).next_to(G, DOWN, .7); self.play(Create(c), Write(t), run_time=1)
        self.clear_stage(.6)

class E_Tree(Act):
    key = 'tree'
    def construct(self):
        F = self.camera.frame; T = Tree(); root = glow(ORIGIN, WHITE, .1).set_z_index(9); F.set(width=4.2); cnt = ValueTracker(1)
        big = always_redraw(lambda: VGroup(Integer(int(round(cnt.get_value())), font_size=150 * F.width / 14.22, color=CHOSEN), Tex('endings', font_size=46 * F.width / 14.22, color=GREY_A)).arrange(DOWN, buff=.18 * F.width / 14.22).move_to(F.get_center() + LEFT * F.width * .375))
        with self.say(0) as v: s1 = Tex('step one', font_size=20).next_to(root, DOWN, .2); self.play(FadeIn(root, scale=.2), FadeIn(s1), run_time=.5); self.play(Flash(root, color=WHITE, line_length=.16, flash_radius=.4), run_time=.6); v.until(.75); self.play(FadeOut(s1), run_time=.3)
        W = [0, 5.2, 8, 10.8, 12.8, config.frame_width]
        def ring(d, t): return [LaggedStart(*[Create(l) for l in T.rings[d - 1]], lag_ratio=1.2 / 3 ** d, run_time=t), cnt.animate(run_time=t * .7).set_value(3 ** d), F.animate(run_time=t).set(width=W[d])]
        with self.say(1, .05) as v: v.until(.4); self.add(big); self.play(*ring(1, v.left(.62))); self.play(*ring(2, v.left(.78))); self.play(*ring(3, v.left(1.05)))
        with self.say(2, .8) as v: self.play(*ring(4, v.left(.42))); self.play(*ring(5, v.left(1.1)))
        with self.say(3, 1) as v: w = Walker(T.trail(200, 5), RESULT); self.play(T.animate.set_opacity(.28), run_time=.5); self.add(w); self.play(w.walk(0, 1, v.left(1.1)))
        self.wait(.2); big.clear_updaters(); self.play(FadeOut(big), FadeOut(w), FadeOut(root), T.animate.set_color(GREY_B).set_opacity(.45), run_time=.6)

class F_Board(Act):
    key = 'board'
    def construct(self):
        T = Tree(); T.set_color(GREY_B).set_opacity(.45); self.add(T); hub = glow(ORIGIN, WHITE, .1).set_z_index(9)
        def note(s, c=WHITE): return Tex(s, font_size=46, color=c).move_to(LEFT * 5.1 + UP * 2.7)
        with self.say(0, .5) as v: self.play(FadeIn(hub), run_time=.3); v.until(.4); w = Walker(T.trail(200, 5), RESULT); self.add(w); n = note('one trail,\\\\one good worker', RESULT); self.play(w.walk(0, 1, v.left()), FadeIn(n))
        self.play(FadeOut(w), FadeOut(n), run_time=.4); C = [RED_C, BLUE_B, RESULT, PINK, ORANGE, GREEN_B]; dead = 0; lo = 81 * dead
        deadt, live = [40, 14, 66, 27, 5, 74], [40, 110, 150, 190, 225, 128]; first = [T.trail(l, 5) for l in live]; into = [T.trail(l, 5) for l in deadt]
        S = [Walker(first[0], C[0])] + [Walker(p, c) for p, c in zip(first[1:], C[1:])]; q1 = .26
        with self.say(1) as v: self.add(*S); self.play(*[s.walk(0, q1 if s is S[0] else .5 + .06 * j, v.left(.95)) for j, s in enumerate(S)])
        X = Cross(T.at(1, dead) * 1.12, .24)
        with self.say(2) as v: self.play(S[0].walk(q1, .6, v.left(.6)), *[S[j].walk(.5 + .06 * j, 0, v.left(.6)) for j in (1, 2, 3)]); arc = AnnularSector(inner_radius=.45, outer_radius=3.5, angle=TAU / 3, start_angle=PI / 2 + PI / 3 - TAU / 3, fill_color=CHOSEN, fill_opacity=.16, stroke_width=0).set_z_index(-1); self.play(FadeIn(arc), FadeIn(X, scale=2), T.under(dead).animate.set_color(CHOSEN), run_time=.6)
        wander = [Walker(p, c) for p, c in zip(into[1:4], C[1:4])]; [s.go(0) for s in wander]
        with self.say(3, .5) as v:
            n = note('nobody hears', CHOSEN); self.play(FadeIn(n), run_time=.4); [self.remove(S[j]) for j in (1, 2, 3)]; self.add(*wander); self.play(*[s.walk(0, 1, v.left(1.05)) for s in wander], *[S[j].walk(.5 + .06 * j, .92, v.left(1.05)) for j in (4, 5)])
        self.play(FadeOut(n), *[s.walk(1, 0, .8) for s in wander], T.under(dead).animate.set_color(GREY_B), FadeOut(arc), run_time=.8); self.remove(*wander); [S[j].go(0) for j in (1, 2, 3)]; self.add(*[S[j] for j in (1, 2, 3)])
        B = Board(1.05, .7)
        with self.say(4, 1.1) as v:
            n = note('everybody hears', SHARED); self.play(FadeIn(B, scale=.3), FadeIn(n), FadeOut(hub), run_time=v.left(.3)); p = glow(S[0].head.get_center(), CHOSEN, .1).set_z_index(11); self.play(p.animate.move_to(B), run_time=v.left(.45)); self.remove(p)
            pulse = lambda: Circle(.4, color=SHARED, stroke_width=7).set_z_index(12); a, b = pulse(), pulse(); self.play(a.animate(rate_func=rush_from).scale(9.4).set_stroke(opacity=0), T.under(dead).animate.set_opacity(.07), X.animate.set_opacity(.35), FadeOut(S[0]), run_time=.8)
            self.play(b.animate(rate_func=rush_from).scale(9.4).set_stroke(opacity=0), *[S[j].walk(0, 1, max(2.2, v.left(1.2))) for j in (1, 2, 3)], *[S[j].walk(.92, 1, max(2.2, v.left(1.2))) for j in (4, 5)])
        self.clear_stage(.6)

class G_Rule(Act):
    key = 'rule'
    def construct(self):
        q1 = Tex('Can I name every step now?', font_size=52).move_to([-3.1, 2.7, 0]); q2 = Tex('Several people, whose finds\\\\change each other\'s plans?', font_size=52).move_to([-3.1, -.05, 0]); X = 3.05
        def yes(y): return Arrow([.55, y, 0], [1.55, y, 0], buff=0, color=GREEN_C, stroke_width=6), Tex('yes', font_size=38, color=GREEN_C).move_to([1.05, y + .32, 0])
        def no(y, z): return Arrow([-3.1, y, 0], [-3.1, z, 0], buff=0, color=RED_C, stroke_width=6), Tex('no', font_size=38, color=RED_C).move_to([-2.65, (y + z) / 2, 0])
        P = VGroup(*[Step('', FIXED, .62, .5) for _ in range(5)]).arrange(RIGHT, buff=.36).move_to([4.35, 3.05, 0]); r = Tex('a recipe', font_size=60, color=FIXED).next_to(P, DOWN, .25); wires = VGroup(*[Line(a.out, b.inn, color=GREY_C, stroke_width=2.5) for a, b in zip(P, P[1:])])
        T = Tree(3, .43); T.set_color(GREY_B).set_opacity(.8); TT = VGroup(T, Board(.56, .38)).move_to([2.7, -.05, 0]); nb = Tex('a noticeboard', font_size=50, color=SHARED).move_to([5.4, -.05, 0]); path = [[2.4, -3.2, 0], [3.2, -2.8, 0], [3.9, -3.3, 0], [4.9, -2.85, 0], [5.8, -3.25, 0], [6.4, -2.95, 0]]; ow = Tex('one good worker', font_size=54, color=RESULT).move_to([4.55, -2.2, 0])
        self.t = 0; dots = VGroup(*[glow(ORIGIN, RESULT, .06) for _ in range(4)]).set_z_index(8)
        def flow(m, dt):
            self.t += dt
            for i, d in enumerate(m): u = (self.t * .28 + i / 4) % 1; d.move_to(P[0].inn + LEFT * .3 + RIGHT * u * (P[4].out[0] - P[0].inn[0] + .6))
        with self.say(0, .5) as v:
            v.until(.18); self.play(Write(q1), run_time=v.left(.6)); a, y = yes(2.7); self.play(GrowArrow(a), FadeIn(y), run_time=.35); flow(dots, 0); self.play(LaggedStart(*[FadeIn(m, scale=.5) for m in P], lag_ratio=.2), Create(wires), Write(r), run_time=v.left()); dots.add_updater(flow); self.add(dots)
        with self.say(1, .5) as v:
            b, n = no(2.3, .75); self.play(GrowArrow(b), FadeIn(n), run_time=.4); self.play(Write(q2), run_time=v.left(.66)); a, y = yes(-.05); self.play(GrowArrow(a), FadeIn(y), FadeIn(TT, scale=.6), run_time=.6); c = Circle(.3, color=SHARED, stroke_width=5).move_to(TT); self.play(Write(nb), c.animate(rate_func=rush_from).scale(5).set_stroke(opacity=0), run_time=v.left(1.05)); self.remove(c)
        with self.say(2, 1.4) as v: b, n = no(-.75, -2.15); w = Arrow([-3.1, -2.2, 0], [1.6, -2.2, 0], buff=0, color=RED_C, stroke_width=6, max_tip_length_to_length_ratio=.06); self.play(GrowArrow(b), FadeIn(n), run_time=.3); s = Walker(path, RESULT); self.add(s); self.play(GrowArrow(w), Write(ow), s.walk(0, 1, max(1.2, v.left())))
        dots.clear_updaters(); self.clear_stage(.6)

class H_Book(Act):
    key = 'book'
    def construct(self):
        Y = [2.95 - .536 * i for i in range(12)]; page = lambda x, y, c: VGroup(Rectangle(width=.36, height=.4, stroke_width=0, fill_color=c, fill_opacity=1), *[Line([-.11, .09 - .08 * k, 0], [.11, .09 - .08 * k, 0], stroke_width=1.6, color=BLACK) for k in range(3)]).move_to([x, y, 0])
        ch = VGroup(*[page(-5.6, y, GREY_A) for y in Y]); tr = VGroup(*[Step('', FIXED, 1.0, .4) for _ in Y]); [m.move_to([-2.6, y, 0]) for m, y in zip(tr, Y)]; one = Step('match the\\\\wording', FIXED, 2.4, 1.6, 44).move_to([2.5, 0, 0]); out = VGroup(*[page(5.5, 0, RESULT).scale(2.2)]); lab = Tex('translate', font_size=40, color=FIXED).move_to([-2.6, 3.5, 0]); lc = Tex('12 chapters', font_size=40).move_to([-5.6, 3.5, 0])
        w1 = VGroup(*[Line([-5.35, y, 0], m.inn, color=GREY_D, stroke_width=2) for y, m in zip(Y, tr)]); w2 = VGroup(*[CubicBezier(m.out, m.out + RIGHT * 1.6, one.inn + LEFT * 1.6, one.inn, color=GREY_D, stroke_width=2) for m in tr])
        with self.say(0) as v: self.play(LaggedStart(*[FadeIn(p, shift=RIGHT * .3) for p in ch], lag_ratio=.1), Write(lc), run_time=v.left(.33)); self.play(LaggedStart(*[FadeIn(m, scale=.6) for m in tr], lag_ratio=.06), Create(w1), Write(lab), run_time=v.left(.55)); self.play(Create(w2), FadeIn(one, scale=.7), run_time=v.left(1))
        ring = Arc(.62, PI / 2, -TAU, color=WHITE, stroke_width=7).move_to([2.5, 2.45, 0]); bars = VGroup(*[Rectangle(width=.14, height=.5, stroke_width=0, fill_color=WHITE, fill_opacity=1).shift(RIGHT * x) for x in (-.14, .14)]).move_to(ring)
        with self.say(1, .1) as v: self.play(FadeIn(bars), FadeIn(ring), run_time=.4)
        self.play(Uncreate(ring, rate_func=linear), run_time=3.2); self.play(FadeOut(bars), run_time=.2)
        r = np.random.default_rng(3); T = .45 + .55 * r.random(12); T[4] = 1; pg = VGroup(*[p.copy() for p in ch]).set_z_index(7); lamp = VGroup(*[Circle(.07, stroke_color=RESULT, stroke_width=2, fill_color=RESULT, fill_opacity=0).move_to([2.5 + (i - 5.5) * .19, -1.15, 0]) for i in range(12)]); got = []
        def flow(m, q):
            n = 0
            for i, p in enumerate(m):
                u = np.clip(q / T[i], 0, 1); a, b = ch[i].get_center(), tr[i].get_center(); x = u / .3 if u < .3 else (u - .3) / .4 if u < .7 else (u - .7) / .3; pos = a + (b - a) * ss(x) if u < .3 else b if u < .7 else (w2[i].point_from_proportion(ss(x)) if x > .02 else tr[i].out); p.move_to(pos).set_opacity(1 if u < 1 else 0); p[0].set_fill(WHITE if u < .5 else RESULT); tr[i].hot(np.sin(PI * x) if .3 <= u < .7 else 0); n += u >= 1
            for j, l in enumerate(lamp): l.set_fill(opacity=float(j < n))
        with self.say(2, .9) as v:
            t = Tex('a recipe', font_size=72, color=FIXED).move_to([2.5, 2.45, 0]); v.until(.2); self.play(Write(t), run_time=v.left(.5)); self.add(pg); self.play(FadeIn(lamp), run_time=.15); self.play(UpdateFromAlphaFunc(pg, flow, rate_func=linear), run_time=max(2.8, v.left(1.05)))
            self.play(UpdateFromAlphaFunc(one, lambda m, u: m.hot(np.sin(PI * u))), run_time=.7); o = out[0].copy().move_to(one.out).scale(.4); self.play(o.animate.become(out[0]), run_time=.6)
        self.clear_stage(.5)
        E = formula('r_2', 'f', 'r_1', size=110).move_to(UP * 1.5); G = MathTex('f', '=', 'g', '(', 'r_1', ')', font_size=110).move_to(DOWN * 1.4); G[0].set_color(CHOSEN); G[4].set_color(RESULT)
        with self.say(3, 2.2) as v:
            self.play(Write(E), run_time=v.left(.2)); tk = Tick(E.get_right() + RIGHT * 1.1, .34, w=10); a = Tex('a recipe is fine', font_size=44, color=FIXED).next_to(E, DOWN, .4); self.play(Create(tk), FadeIn(a), run_time=v.left(.34)); self.play(Write(G), run_time=v.left(.72)); b = Tex('one good worker, or a noticeboard', font_size=44, color=CHOSEN).next_to(G, DOWN, .45); self.play(FadeIn(b), Circumscribe(G[0], color=CHOSEN, fade_out=True), run_time=v.left(1.05))
        self.clear_stage(1)
