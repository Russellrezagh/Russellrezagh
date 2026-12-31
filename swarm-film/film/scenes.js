// "THE NOTICEBOARD ON THE WALL". Each scene: what the hand does on each of the narrator's beats, b[0], b[1], …
const L = EV.letta, TOY = EV.toy;

const SWARM = [
scene('desk', { rest: { 3: .7 }, tail: .8 }, (t, b, e) => {
  stock('grey'); const k = clamp(frameOf(t, b[3]), -1, 3), z = [1, .8, .6, .48, .4][k + 1], cx = 540, cy = lerp(800, 700, (1 - z) / .6);
  const unit = (x, y, at, how, first) => { g.save(); g.translate(x, y); g.scale(z, z);
    const here = first ? {} : { at: at + .15 }; put(Cutout('lamp', .66), -330, -250, { sound: 'thud', boil: 0, ...here }); Worker(40, -230, .62, { busy: 1, ...here }); put(Paper('desk' + x, 920, 540, 'kraft', 12), 0, 200, { at, how, sound: 'slide' });
    if (first) {
      arrow('new1', [[-400, 200], [-100, 194], [380, 204]], b[1] + .5, .5, 13, COL.ink);
      for (let i = 0; i < 38; i++) { const r = rng('try' + i), at = b[1] + 1.5 + i * (b[2] + 2.2 - b[1] - 1.5) / 38; put(Failed(i % 6), lerp(-345, 345, r()), lerp(20, 385, r()), { at, r: (r() - .5) * 60, v: .5, boil: 0 }); }
      if (t < b[3]) arrow('new2', [[-420, 210], [-250, 200], [-160, 150], [-60, 30], [20, -10], [90, 60], [60, 170], [120, 330], [230, 400], [330, 360]], b[2] + 2, .8, 15, PINK);
    } g.restore(); };
  unit(cx, cy, .3, 'down', 1); if (k >= 3) [[235, 305, 'left'], [845, 305, 'right'], [235, 1095, 'left'], [845, 1095, 'right']].forEach(([x, y, how], i) => unit(x, y, b[3] + .5 + i * .32, how));
  if (k < 0) { put(Clipping('context', 128, { bg: 'yellow' }), 760, 1330, { at: b[1] + 2.1, r: -4, sound: 'thud' }); put(Fig('Fig. 1   one worker, one desk'), 270, 110, { at: .7, mute: 1 }); }
  put(Clipping('a swarm', 170), 540, 1370, { at: b[4] + .7, r: -3, sound: 'thud' });
}),

scene('title', { dur: 3.9 }, t => {
  stock('cream'); Board(540, 700, 1.36, { at: .25 });
  [['The', 330, 520, 118, 'white', .7], ['Noticeboard', 560, 672, 142, 'yellow', 1.0], ['on the', 350, 838, 104, 'white', 1.35], ['Wall', 715, 852, 150, 'blue', 1.6]].forEach(([w, x, y, z, bg, at]) => Pinned(Clipping(w, z, { bg }), x, y, at, { sound: 'thud' }));
  put(Fig('how should a crowd of clever machines talk?'), 540, 1200, { at: 2.1, mute: 1 });
}),

scene('question', { rest: { 1: .3 } }, (t, b, e) => {
  if (t < b[2] + .4) { stock('book'); const k = 58, y0 = 1130, grow = (at, h) => h * k * ease((t - at) / .7);
    put(Fig('Fig. 2   an earlier test: one against five'), 330, 110, { at: .5, mute: 1 });
    inkAt('q0', [[110, y0], [970, y0]], 8, .5, .4); Worker(310, 1290, .28, { at: b[0] + .7 }); [0, 1, 2, 3, 4].forEach(i => Worker(610 + i * 88, 1290, .185, { at: b[1] + .3 + i * .16, lead: i === 0 }));
    if (t > b[0] + 1.2) Strip(310, y0, 310, y0 - grow(b[0] + 1.2, L.earlier.one), 230, 'white', 'b1'); if (t > b[1] + 1.2) Strip(770, y0, 770, y0 - grow(b[1] + 1.2, L.earlier.lead_and_four), 230, 'green', 'b2');
    put(Clipping('one agent', 70), 310, 760, { at: b[0] + 1.9, r: -3 }); put(Clipping('a lead + four', 74), 770, 370, { at: b[1] + 1.9, r: 3 }); put(StampMark('MORE THAN DOUBLE', 50), 380, 560, { at: b[1] + 2.5, r: -7, sound: 'stamp' }); }
  page('q2', 'cream', b[2] - .1);
  if (t > b[2] - .1) { for (const [x, i] of [[270, 0], [810, 1]]) { Worker(x, 470, .4, { at: b[2] + .1 + i * .15, busy: 1 }); put(Paper('qd' + i, 420, 230, 'kraft', 9), x, 690, { at: b[2] + .15 + i * .15, boil: 0 }); }
    put(Slip('green', 170, 120), 270, 680, { at: b[2] + .7, r: -5, sound: 'thud' }); dots([[380, 680], [560, 680]], b[2] + 1.3, .4, PINK, 14, 30); cross('qx', 590, 680, 30, b[2] + 1.8); put(Clipping('?', 150, { font: FAT, weight: 400, base: .34 }), 810, 690, { at: b[2] + 2, r: 7, sound: 'thud' });
    words(['who', 'may', 'talk'], 990, 140, b[3] + .3, .22); words(['to', 'whom?'], 1170, 150, b[3] + 1.1, .25); }
  page('q3', 'grey', b[4] - .1, 'left');
  if (t > b[4] - .1) ROUTES.forEach(([key, bg], i) => { const x = 192 + i * 348, at = b[4] + .25 + i * .42; put(Paper('qs' + key, 326, 980, bg, 10), x, 640, { at, how: 'up', r: (i - 1) * .7 }); put(Num(String(i + 1), 110), x, 230, { at: at + .3, r: (i - 1) * -5 }); Worker(x - 6, 480, .29, { at: at + .4, lead: true });
    [[-76, 860], [76, 860], [-76, 1030], [76, 1030]].forEach(([dx, y], j) => Worker(x + dx, y, .185, { at: at + .5 + j * .06, mute: j > 0 })); put(Clipping('?', 120, { font: FAT, weight: 400, base: .34, seed: key }), x, 672, { at: b[5] + .8 + i * .2, r: (i - 1) * 9, sound: 'thud' }); });
  put(Clipping('the talking', 120), 540, 1290, { at: b[5] + 1.7, r: -2.5, sound: 'thud' });
}),

scene('rooms', { rest: { 4: .7 } }, (t, b, e) => {
  stock('grey'); plan(.2); put(Fig('Fig. 3   separate rooms'), 235, 52, { at: .6, mute: 1 }); const IN = [660, 830], gone = b[4] + 2.6, white = Slip('white', 84, 58);
  [1, 2, 3, 4, 5, 6].forEach(i => { ride(white, inTo(i), b[1] + .2 + i * .24, .75, { until: b[2] + .1 + i * .3 }); ride(Slip('white', 84, 58, 1), [...inTo(i).slice(1).reverse(), [IN[0] + (i % 3) * 6, IN[1] - i * 7]], b[2] + .1 + i * .3, .85); });
  const g3 = Slip('green', 118, 82), from = [945, 392]; put(g3, ...from, { at: b[3] + 1.3, r: 6, sound: 'thud', until: b[4] + .25 });
  dots([[880, 250], [590, 250]], b[3] + .3, .7, PINK, 13, 30); put(StampMark('NO DOOR', 46), 706, 188, { at: b[3] + 2.1, r: -7, sound: 'stamp' });
  if (t >= b[4] + .25) { if (t < gone) ride(g3, [from, [875, 488], [875, 560], [700, 770]], b[4] + .25, 1.0); else ride(g3, [[700, 770], [560, 570], [540, 488], [612, 398]], gone, .9); }
  put(Clipping('Metaharness', 124), 540, 1392, { at: b[5] + 1.1, r: -2, sound: 'thud' });
}),

scene('recipe', { rest: { 3: .3 } }, (t, b, e) => {
  stock('cream'); put(Paper('card', 930, 1270, RECIPE, 12), 540, 735, { at: .3, how: 'up', r: .4 }); put(Fig('Fig. 4   the recipe'), 215, 52, { at: .6, mute: 1 }); put(Hand('Recipe', 160), 300, 185, { at: .9, mute: 1 }); put(Fig('written in code'), 690, 215, { at: 1.7, mute: 1 }); Worker(900, 260, .2, { at: 1.2, lead: true });
  const X = [205, 428, 652, 875], R = [545, 870, 1195], n = b[1], s = .235, D = e[2] - b[2], t1 = b[2] + D * .40, t2 = b[2] + D * .74;
  put(Clipping('side by side', 60), 540, 312, { at: n + .5, r: -2 }); put(Clipping('check', 66), 235, 870, { at: n + 1.7, r: -4 }); put(Clipping('combine', 66), 255, 1195, { at: n + 2.6, r: 3 });
  X.forEach((x, i) => { arrow('ra' + i, [[540 + (x - 540) * .45, 362], [x, 432]], n + .3 + i * .07, .25, 6); arrow('rb' + i, [[x, 645], [540 + (x - 540) * .22, 765]], n + 1.5 + i * .07, .25, 6); }); arrow('rc', [[540, 975], [540, 1090]], n + 2.5, .25, 8);
  const crew = (a, z, again) => X.forEach((x, i) => Worker(x, R[0], s, { at: a + i * .07, until: z, exit: 'left', busy: 1, mute: i > 0 }));
  crew(b[2] + .05, t1); Worker(540, R[1], s * 1.1, { at: t1 - .1, until: t2, exit: 'right', busy: 1 }); Worker(540, R[2], s * 1.1, { at: t2 - .1, until: b[3] - .1, exit: 'left', busy: 1 });
  X.forEach((x, i) => ride(Slip('white', 76, 54), [[x, 620], [540 + (x - 540) * .2, 780]], t1 - .45, .4, { gone: 1 })); ride(Slip('white', 76, 54), [[540, 960], [540, 1100]], t2 - .4, .35, { gone: 1 });
  crew(b[3] - .1, 99); Worker(540, R[1], s * 1.1, { at: b[3] + .1 }); Worker(540, R[2], s * 1.1, { at: b[3] + .2 });
  ride(Slip('green', 100, 70), [[205, 620], [470, 775], [540, 870], [540, 1195], [670, 1195]], b[3] + .5, 1.6); dots([[262, 500], [370, 500]], b[3] + 1.2, .25, PINK, 13, 26); cross('rx', 317, 500, 24, b[3] + 1.6);
  words(['Dynamic', 'Workflows'], 1392, 124, b[4] + .9, .3);
}),

scene('board', { rest: { 2: .4 } }, (t, b, e) => {
  stock('grey'); Board(540, 520, 1.26, { at: .4 }); put(Fig('Fig. 5   the noticeboard'), 240, 52, { at: .6, mute: 1 });
  const X = [125, 332, 540, 748, 955], Y = 1130; X.forEach((x, i) => Worker(x, Y, .27, { at: .9 + i * .1, busy: 1, lead: i === 2 ? b[3] + .5 : 0 }));
  const post = (spr, w, x, y, at) => { ride(spr, [[X[w] + 10, Y - 90], [lerp(X[w], x, .5), 860], [x, y]], at, .5, { gone: 1 }); if (t > at + .5) { put(spr, x, y, { r: (rng(`rd${X[w] + 10}${at.toFixed(2)}`)() - .5) * 14, boil: 0 }); Pin(x + 4, y - spr.height / 2 + 42, at + .5, .085); } };
  post(Slip('white', 150, 108), 0, 250, 330, b[1] + .3); post(Slip('white', 150, 108, 1), 3, 800, 320, b[1] + 1.1); post(Slip('white', 150, 108, 2), 1, 270, 660, b[1] + 1.5); post(Slip('white', 150, 108, 3), 4, 850, 640, b[1] + 2.5);
  post(Slip('green', 210, 150), 3, 545, 400, b[1] + 2.9);
  for (const i of [0, 1, 4]) dots([[545 + (i - 2) * 22, 490], [X[i], Y - 110]], b[2] + .4, .5, BLUE, 12, 28);
  post(Slip('blue', 118, 84), 0, 470, 585, b[2] + 1.6); post(Slip('blue', 118, 84, 1), 4, 625, 620, b[2] + 2);
  post(Slip('white', 140, 100, 4), 1, 640, 250, b[3] + 1.7);
  words(['Message', 'Board'], 1392, 130, b[4] + .7, .3);
}),

scene('engine', {}, (t, b, e) => {
  stock('book'); put(Fig('Fig. 6   the first test'), 230, 110, { at: .5, mute: 1 }); const S = 1.12, ex = 480, ey = 640, ax = ex + 278 * S, ay = ey + 34 * S, fast = onTwos(b[3] + 1.5);
  const turn = t => t < fast ? (t - 1.2) * 70 : (fast - 1.2) * 70 + (t - fast) * 260, tape = t => t < fast ? (t - b[1]) * 165 : (fast - b[1]) * 165 + (t - fast) * 520;
  const out = 1075, y = 1055, lead = out - tape(t); if (t > b[1]) { const x0 = Math.max(-30, lead); Strip(x0, y, 1120, y, 112, 'white', 'tape'); g.save(); g.beginPath(); g.rect(x0, y - 60, 1130 - x0, 120); g.clip();
    const T = 'the engine writes one word , and then the next word , and then the next word , and so on , one word after another , until the story is told . It never sees the end coming . It only ever asks : what comes next ?'.split(' '); let x = lead + 24; for (let i = 0; x < 1130 && i < 200; i++) { const s = Printed(T[i % T.length], 58, { font: SERIF, weight: 900 }), w = s.width - 60; if (x + w > -80) g.drawImage(s, x - 30, y - s.height / 2 + 6); x += w + 16; } g.restore(); }
  put(Cutout('engine', S), ex, ey, { at: .5, sound: 'thud', boil: 0 }); put(Cutout('wheel', .62), ax, ay, { at: .8, r: t > 1.2 ? Math.round(turn(t)) : 0, boil: 0 });
  put(Num('6 hours', 92), 800, 225, { at: b[2] + 1, r: 3, sound: 'thud' }); Watch(560, 255, .3, clamp((t - b[2]) / 3) * 30, { at: b[2] + .7, sound: 'thud' }); for (let i = 0; i < 8; i++) put(Chip(100), 134 + i * 116, 1270, { at: b[2] + 1.9 + i * .12, r: (rng('ch' + i)() - .5) * 8 });
  [[250, 520, 190, 120], [500, 800, 230, 110], [780, 800, 190, 100]].forEach(([x, y, w, h], i) => put(Slip('yellow', w, h, 9 + i), x, y, { at: b[3] + .5 + i * .35, r: (i - 1) * 8, sound: 'thud' }));
  put(Clipping('the AI', 104, { bg: 'pink' }), 420, 640, { at: b[4] + .3, r: -3, sound: 'thud' }); put(Paper('dnt', 560, 128, 'white', 9), 430, 772, { at: b[4] + 1.25, r: -5 }); put(StampMark('DO NOT TOUCH', 58), 430, 772, { at: b[4] + 1.6, r: -5, sound: 'stamp' });
}),

scene('result', { rest: { 3: .4 }, tail: 1.2 }, (t, b, e) => {
  stock('white'); const v = r => L.engine[r][0], x0 = 90, k = 20.6, Y = { rooms: 500, recipe: 780, board: 1060 }; put(Fig('Fig. 7   how much faster the engine ran'), 330, 60, { at: .4, mute: 1 });
  Worker(150, 230, .3, { at: .5 }); put(Clipping('the same AI', 92), 500, 200, { at: .9, r: -2 }); put(Fig(L.models[0] + ', every time'), 520, 290, { at: 1.4, mute: 1 });
  ROUTES.forEach(([r, bg, name], i) => { const y = Y[r], at = b[1 + i] + .2, w = v(r) * k; put(Clipping(name, 66, { bg }), x0 + 30 + (widthOf(name, `900 66px ${SERIF}`)) / 2, y - 104, { at: at - .1, r: -1 }); if (t > at) Strip(x0, y, x0 + w * ease((t - at) / (.35 + i * .25)), y, 118, bg, 'rs' + r); put(Num(`+${v(r)}%`, i === 2 ? 122 : 100), i === 2 ? 838 : 880, y - 116, { at: at + .6 + i * .25, r: 2 - i * 2, sound: 'thud' }); });
  hush(b[3] - .15, .9);
  const w = v('rooms') * k, n = v('board') / v('rooms'); for (let i = 0; i < 3; i++) put(Paper('cmp' + i, w - 4 | 0, 78, ROOMS, 4), x0 + w * (i + .5), Y.board, { at: b[4] + 1.1 + i * .33, r: (i - 1) * .6, sound: 'thud', boil: 0 });
  const y = 1160; inkAt('ruler', [[x0, y], [x0 + 43 * k, y]], 6, .9, .5); for (let i = 0; i <= 4; i++) { inkAt('rt' + i, [[x0 + i * 10 * k, y - 14], [x0 + i * 10 * k, y + 14]], 6, 1 + i * .1, .08); put(Fig(i * 10 + '%'), x0 + i * 10 * k, y + 48, { at: 1.1 + i * .1, mute: 1 }); }
  put(Num(`${n.toFixed(1)} × the gain`, 104, ROOMS), 540, 1330, { at: b[4] + 2.4, r: -2, sound: 'thud' });
}),

scene('seconds', { rest: { 0: 1.9, 2: .2, 5: .3 } }, (t, b, e) => {
  g.drawImage(Cork(W + 60, H + 60), -56, -56); const z = b[1] - .1;
  if (t < z + .6) { put(Paper('trace', 980, 1060, 'white', 12), 540, 690, { at: .2, how: 'up', until: z, exit: 'up' }); if (t < z) { const Y = i => 330 + i * 185, X = u => lerp(230, 990, u), p = clamp((t - .7) / (z - 1.5)), r = rng('trace'); put(Fig('our sketch of a swarm at work: each thread is a message'), 540, 210, { at: .4, mute: 1 });
      for (let i = 0; i < 5; i++) { Worker(130, Y(i) - 6, .16, { at: .4 + i * .05, lead: i === 0, mute: i > 0 }); let x = 0; while (x < 1) { const w = .05 + r() * .13, q = Math.min(1, x + w); if (x < p) Strip(X(x), Y(i), X(Math.min(q, p)), Y(i), 34, i ? 'blue' : 'kraft', 'tr' + i + x); x = q + .012 + r() * .03; } }
      for (let i = 0; i < 15; i++) { const a = r() * 5 | 0, c = (a + 1 + (r() * 4 | 0)) % 5, u = .05 + i * .062; if (u < p) { const d = Y(c) > Y(a) ? 1 : -1; Ink('th' + i, curve([X(u), Y(a) + d * 17], [X(u + .03), Y(c) - d * 17], 14 * d), 6, (p - u) / .05, PINK); } } inkAt('axis', [[230, 1175], [990, 1175]], 6, .5, .5); put(Fig('time'), 940, 1130, { at: .6, mute: 1 }); } }
  if (t >= z) { const w1 = [b[2], b[3] - .05], w2 = [b[4] + .5, e[4]], n = t < w2[0] ? Math.round(L.seconds.never_runs * clamp((t - w1[0]) / (e[2] - w1[0] - .3))) : Math.round(L.seconds.already_done * clamp((t - w2[0]) / (w2[1] - w2[0] - .5)));
    const idea = (y, at, k) => { Pinned(Paper('idea' + k, 470, 330, 'yellow', 9), 320, y, at, { sound: 'thud' }); put(Hand('an idea!', 118), 320, y - 62, { at: at + .3, mute: 1, r: -4 }); inkAt('sk' + k, ring(230, y + 66, 40, 34), 7, at + .45, .3); arrow('sl' + k, [[290, y + 66], [420, y + 58]], at + .7, .2, 7); };
    idea(330, b[1] + .3, 0); Worker(150, 700, .26, { at: b[1] + .1, tag: 1 }); Worker(870, 1090, .34, { at: b[2] + .3, tag: 2, busy: 1 }); put(Num(L.seconds.never_runs + ' s', 62, 'white', { seed: 's1' }), 480, 690, { at: b[4], r: 4, mute: 1 }); Watch(810, 420, .62, n, { at: b[2] - .2, sound: 'thud' }); if (t > b[2]) put(Num(n + ' seconds', 100, 'white', { seed: 'sec' }), 800, 770, { r: -2, boil: 0 });
    Pinned(Clipping('never even runs', 74), 330, 560, b[3] + .5, { sound: 'thud' }); cross('no1', 330, 330, 130, b[3] + 1.2);
    idea(1040, b[4] + .1, 1); put(StampMark('ALREADY DONE', 66), 370, 1075, { at: b[5] + .3, r: -9, sound: 'stamp' }); }
}),

scene('relay', { rest: { 0: .2 } }, (t, b, e) => {
  stock('book'); put(Fig('Fig. 8   the relay'), 190, 60, { at: .4, mute: 1 }); const roll = b[4] - .1; [[190, 1], [540, 2], [890, 3]].forEach(([x, i]) => Worker(x, 260, .36, { at: .4 + i * .1, tag: i, busy: 1 }));
  if (t < roll + .7) { const o = { until: roll, exit: 'left', boil: 0 }; put(Cutout('cog', .98), 540, 860, { ...o, at: .8, sound: 'thud', r: 0 }); if (t < roll) { inkAt('crack', [[700, 640], [672, 690], [706, 726], [668, 780], [690, 822]], 9, 1.2, .2); inkAt('see', ring(688, 730, 92, 118), 13, b[0] + 1.5, .5, PINK);
      ride(Slip('white', 180, 128), [[190, 380], [240, 560]], b[1] + .2, .4); if (t > b[1] + .6) Pin(244, 520, b[1] + .6, .1); arrow('to2', [[330, 545], [430, 470], [500, 400]], b[1] + .8, .3, 8);
      put(Paper('patch', 210, 270, 'yellow', 14), 690, 732, { at: b[1] + 1.7, r: 8, sound: 'thud', boil: 0 }); const lx = t < b[2] + .2 ? null : lerp(1050, 742, ease((t - b[2] - .2) / 1)); if (lx) { if (t > b[2] + 1.5) bug(700, 740, 1.5, b[2] + 1.5); put(Cutout('lens', 1.02), lx + 14, 880, { boil: 0 }); cue('slide', b[2] + .2); }
      put(Paper('patch2', 190, 130, 'green', 12), 700, 742, { at: b[3] + .9, r: -7, sound: 'thud', boil: 0 }); put(Num(L.seconds.second_fix + ' seconds later', 80), 370, 1310, { at: b[3] + 1.3, r: -3, sound: 'thud' }); } }
  if (t > roll) { const p = clamp((t - roll - .5) / (e[4] - roll - .7)), x = lerp(-240, 1330, p); for (let i = 0; i < 8; i++) put(Chip(104), 124 + i * 119, 1290, { at: roll + .2 + i * .04, mute: i > 0 }); inkAt('floor', [[40, 1190], [1040, 1190]], 8, roll + .2, .4); g.save(); g.translate(x, 960); g.rotate(x / 235); g.drawImage(Cutout('cog', .66), -Cutout('cog', .66).width / 2, -Cutout('cog', .66).height / 2); g.restore(); for (let i = 0; i < 8; i++) { const at = roll + .5 + (i + 1.6) / 11 * (e[4] - roll - .7); tick('ok' + i, 124 + i * 119, 1290, at, .7); } }
}),

scene('queue', { rest: { 3: .3, 4: .9 } }, (t, b, e) => {
  stock('book'); put(Fig('Fig. 9   everything through the lead'), 300, 60, { at: .4, mute: 1 }); put(StampMark('OUR OWN SUMS', 44), 830, 80, { at: .9, r: 4, sound: 'stamp' }); const X = [110, 275, 440], Y = i => 420 + i * 225, D = [800, 725]; Worker(800, 480, .4, { at: .4, lead: true, busy: 1 });
  const m4 = b[3] + .5, M = .3, m12 = b[4] + .8, span = (e[4] + .3 - m12) / 60, pile = TOY.queue.pile_12_workers, w12 = t > b[4] - .05;
  for (let c = 0; c < 3; c++) for (let i = 0; i < 4; i++) if (!c || w12) Worker(X[c], Y(i), .2, { at: c ? b[4] + (c - 1) * .28 + i * .07 : .6 + i * .1, busy: 1, mute: i > 0 });
  put(Clipping('reads one a minute', 54, { bg: 'yellow' }), 790, 180, { at: b[1] + .6, r: -2 }); put(Clipping('each sends one', 52), 215, 185, { at: b[2] + .5, r: 2 }); put(Clipping('every 8 minutes', 52), 245, 258, { at: b[2] + 1.3, r: -2 });
  const kraft = Slip('white', 150, 60);
  if (t < b[3]) for (let i = 0; i < 4; i++) ride(kraft, [[170, Y(i)], [470, 640], D], b[0] + 1.1 + i * .35, .8, { gone: 1 });
  else if (!w12) { for (let q = 0; q < 12; q++) { const at = m4 + q * 2 * M; ride(kraft, [[170, Y(q % 4)], [470, 640], D], at - .3, .3, { gone: 1 }); if (t >= at && t < at + M) put(kraft, ...D, { boil: 0 }); } const busy = Math.floor((t - m4) / M) % 2 === 0; if (t > m4) put(Clipping(busy ? 'reading' : 'free', 92, { bg: busy ? 'white' : 'green', seed: 'st' }), 800, 870, { boil: 0, r: -2 }); }
  else { const min = clamp(Math.floor((t - m12) / span), 0, 60), n = min ? Math.floor(pile[min - 1]) : 0; for (let q = 0; q < 26; q++) ride(kraft, [[X[q % 3] + 60, Y(q % 4)], [560, 900], [800, 1240 - n * 17]], m12 - .3 + q * (60 * span / 26), .3, { gone: 1, v: .3 });
    for (let i = 0; i < n; i++) { const r = rng('pl' + i); put(Paper('rep' + i % 5, 236, 40, 'white', 4), 800 + (r() - .5) * 26, 1300 - i * 17, { r: (r() - .5) * 5, boil: 0 }); } if (t > m12) { put(Num(n + ' waiting', 90, 'pink', { seed: 'wt' }), 800, 690, { boil: 0, r: -2 }); put(Fig(`after ${min} minutes`), 330, 1310, { boil: 0 }); } }
}),

scene('compound', { rest: { 4: .5 }, tail: .8 }, (t, b, e) => {
  stock('book'); const C = TOY.compound, P = plot(0, 36, 0, 15, 170, 900, 1230, 400), path = k => [P(0, 0), ...C[k].map((v, i) => P(i + 1, v))]; put(Fig('Fig. 10   news that comes late'), 270, 60, { at: .4, mute: 1 });
  if (t < b[5] + .5) { words(['late', 'news'], 215, 130, b[0] + .5, .25, { cx: 330, max: 540 }); put(StampMark('OUR OWN TOY MODEL', 42), 790, 130, { at: b[1] + .5, r: 4, sound: 'stamp' }); inkAt('ax', [P(36.8, 0), P(0, 0), P(0, 15.4)], 7, b[1] + .7, .6);
    for (let i = 0; i <= 6; i += 2) put(Fig(i ? i + ' h' : '0'), ...P(i * 6, -.75), { at: b[1] + 1.1, mute: 1 }); put(Fig('finds'), 115, 380, { at: b[1] + 1.2, mute: 1 });
    [[1, 250], [2, 420], [4, 640]].forEach(([n, x], j) => { for (let i = 0; i < n; i++) put(Slip('green', 88, 62, i), x + (i % 2) * 74, 420 + Math.floor(i / 2) * 62 + (n < 3 ? 30 : 0) + (i % 2) * 8, { at: b[2] + .3 + j * .6 + i * .08, r: (i - 1) * 6 }); if (j) arrow('gr' + j, [[x - (j === 1 ? 108 : 86), 450], [x - 62, 450]], b[2] + .1 + j * .6, .12, 7); });
    const D = e[4] - b[4]; for (const [k, col, at, dur] of [['never_shared', PINK, b[3] + .2, 1.5], ['meeting_every_12_rounds', BROWN, b[4] + .1, D * .4], ['board_shared_at_once', BLUE, b[4] + D * .55, D * .42]]) inkAt(k, path(k), 13, at, dur, col);
    const end = (k, name, bg, at, y) => { put(Num(String(Math.round(C[k].at(-1))), 92, bg), 985, y, { at, r: 3, sound: 'thud' }); put(Clipping(name, 44, { bg, seed: k }), y < 500 ? 800 : y > 900 ? 830 : 800, y + (y < 500 ? -105 : y > 900 ? 66 : 122), { at: at + .1, r: -3, mute: 1 }); };
    end('never_shared', 'never shared', 'pink', b[3] + 1.7, P(36, C.never_shared.at(-1))[1] + 6); end('meeting_every_12_rounds', 'every two hours', 'yellow', b[4] + D * .46, P(36, C.meeting_every_12_rounds.at(-1))[1]); end('board_shared_at_once', 'at once', 'blue', b[4] + D, P(36, C.board_shared_at_once.at(-1))[1]); }
  page('c2', 'cream', b[5] - .1); if (t > b[5] - .1) { Board(540, 560, 1.26, { at: b[5] + .1 }); for (let i = 0; i < 11; i++) { const r = rng('nt' + i); Pinned(Slip(i % 3 ? 'white' : 'green', 150, 106, i), 210 + (i % 4) * 220 + (r() - .5) * 40, 375 + Math.floor(i / 4) * 175 + (r() - .5) * 30, b[5] + .5 + i * .16); } words(['ahead,', 'over', 'time'], 1150, 140, b[5] + 1.5, .3); put(Fig('what Letta reports; no toy this time'), 540, 1290, { at: b[5] + 1.2, mute: 1 }); }
}),

scene('notebook', { rest: { 2: .2 } }, (t, b, e) => {
  stock('grey'); put(Fig('Fig. 11   the second test'), 250, 60, { at: .4, mute: 1 }); const z = b[3] - .1, o = { until: z, exit: 'left' }, W3 = [[560, 470], [760, 640], [560, 810]];
  if (t < z + .6) { put(Cutout('books', .78), 235, 660, { at: .4, sound: 'thud', boil: 0, ...o }); W3.forEach(([x, y], i) => Worker(x, y, .3, { at: b[0] + 1 + i * .12, busy: 1, lead: i === 1, ...o })); if (t < z) { Watch(890, 300, .36, clamp((t - b[1]) / (z - b[1])) * 60, { at: b[1] + .5, sound: 'thud' }); put(Num('60 minutes', 72), 640, 215, { at: b[1] + .8, r: -3, sound: 'thud' }); for (let i = 0; i < 9; i++) ride(Slip('white', 96, 68, i), [[330, 560 + i * 22], W3[i % 3]], b[1] + 1.4 + i * .19, .5, { gone: 1 }); for (let i = 0; i < 6; i++) ride(Slip('green', 84, 58, i), [W3[i % 3], [500, 1130]], b[2] + .1 + i * .2, .45, { gone: 1 }); } }
  put(Notebook(250, 330), t < z ? 500 : lerp(500, 660, ease((t - z) / .5)), t < z ? 1170 : lerp(1170, 640, ease((t - z) / .5)), { at: b[2] + .9, r: 4, sound: 'thud', boil: 0 });
  Worker(320, 600, .56, { at: z + .4, tint: 'green', busy: 1 }); put(Clipping('a newcomer', 86, { bg: 'green' }), 330, 880, { at: z + .8, r: -3 });
  for (let i = 0; i < 7; i++) { const x = 126 + i * 138, y = 1190, at = b[3] + 1.6 + i * .12; put(Paper('job' + i, 122, 160, 'white', 6), x, y, { at, r: (rng('jb' + i)() - .5) * 8, boil: 0 }); if (t < b[4] + .4 + i * .22) put(Clipping('?', 80, { font: FAT, weight: 400, base: .34, seed: 'j' }), x, y, { at: at + .1, mute: 1 }); if ([1, 5].includes(i)) cross('jx' + i, x, y, 34, b[4] + .4 + i * .22); else tick('jt' + i, x - 6, y, b[4] + .4 + i * .22, .85); cue('paste', b[4] + .4 + i * .22, .6); }
}),

scene('twist', { rest: { 1: .3, 3: .4 } }, (t, b, e) => {
  stock('cream'); put(Fig('Fig. 12   jobs passed, out of 45'), 280, 52, { at: .4, mute: 1 });
  const grid = (cx, y, n, bg, at, dur, key) => { put(Paper('gd' + key, 452, 266, 'kraft', 6), cx, y, { at: at - .35, boil: 0 }); if (t < at - .3) return; const done = clamp((t - at) / dur) * n; for (let i = 0; i < 45; i++) { const x = cx - 192 + (i % 9) * 48, yy = y - 96 + Math.floor(i / 9) * 48; if (i < done) put(Paper('cell' + i % 4 + bg, 41, 41, bg, 5), x, yy, { boil: 0 }); else { g.strokeStyle = 'rgba(25,22,23,.42)'; g.lineWidth = 2; g.strokeRect(x - 17, yy - 17, 34, 34); } } cue('shuffle', at, .5); put(Num(String(n), 120, bg), cx + 170, y + 128, { at: at + dur, r: 4, sound: 'thud' }); };
  const m = i => ({ recipe: L.memory.recipe[i], board: L.memory.board[i] }); words(['a', 'twist'], 800, 190, b[0] + .9, .25, { until: b[2] - .15 });
  put(Clipping('with Gemini', 76), 270, 140, { at: b[0] + 1.6, r: -2 }); put(Clipping('the recipe', 52, { bg: RECIPE }), 640, 138, { at: b[0] + 2.2, r: 2 }); put(Clipping('the board', 52, { bg: BOARD }), 890, 142, { at: b[0] + 2.4, r: -2 });
  grid(280, 340, m(2).recipe, RECIPE, b[1] + .1, 1.0, 'a'); grid(800, 340, m(2).board, BOARD, b[1] + 2.2, .8, 'b');
  if (t > b[2] - .15) { put(Cutout('books', .4), 150, 720, { at: b[2] + .1, sound: 'thud', boil: 0 }); put(Paper('rc', 280, 170, RECIPE, 8), 450, 640, { at: b[2] + .3, r: -2 }); put(Hand('Recipe', 86), 450, 620, { at: b[2] + .4, mute: 1 }); [[800, 572], [965, 655], [800, 738]].forEach(([x, y], i) => { Worker(x, y, .17, { at: b[2] + .5 + i * .1, busy: 1 }); arrow('dl' + i, [[602, 625 + i * 16], [x - 78, y + 4]], b[2] + .8 + i * .12, .2, 6); ride(Slip('white', 76, 54, i), [[230, 680], [450, 660], [x, y]], b[2] + 1.1 + i * .2, .6, { gone: 1 }); });
    for (let i = 0; i < 4; i++) put(Slip('green', 108, 76, i), 330 + i * 96, 805 + (i % 2) * 14, { at: b[2] + 1.9 + i * .12, r: (i - 1.5) * 9 }); inkAt('lft', ring(476, 812, 236, 74), 9, b[2] + 2.6, .4, PINK); put(Clipping('left out', 62), 905, 838, { at: b[2] + 2.9, r: 3, sound: 'thud' }); }
  if (t > b[2]) put(Clipping('with GPT Astra', 76), 310, 950, { at: b[2] + .7, r: 2 }); grid(280, 1155, m(1).recipe, RECIPE, b[3] + .1, .7, 'c'); grid(800, 1155, m(1).board, BOARD, b[3] + 1.7, .8, 'd');
  put(StampMark('ONE SLIP', 66), 640, 1398, { at: b[4] + 1.6, r: -4, sound: 'stamp' });
}),

scene('score', { rest: { 1: .4 }, tail: .8 }, (t, b, e) => {
  stock('white'); put(Fig('Fig. 13   six contests'), 230, 52, { at: .4, mute: 1 }); const X = i => 285 + i * 278, Y = [560, 985], S = [230 / 45, 230 / 32], D = [L.engine, L.memory], NM = ['Claude', 'Astra', 'Gemini'];
  NM.forEach((n, i) => put(Clipping(n, 62), X(i), 172, { at: b[0] + .5 + i * .2, r: (i - 1) * 3 })); put(Clipping('engine', 54), 84, 440, { at: b[0] + .4, r: -90 }); put(Clipping('memory', 54, { bg: 'green' }), 84, 865, { at: b[0] + .6, r: -90 });
  D.forEach((d, q) => NM.forEach((n, i) => { const at = b[0] + 1.2 + (q * 3 + i) * .14, y = Y[q]; put(Paper(`sc${q}${i}`, 262, 370, 'kraft', 8), X(i), y - 125, { at, boil: 0 }); ROUTES.forEach(([r, bg], j) => { const x = X(i) - 78 + j * 78, h = d[r][i] * S[q] + 6, a = at + .4 + j * .08; if (t > a) Strip(x, y + 40, x, y + 40 - h * ease((t - a) / .4), 62, bg, `sb${q}${i}${r}`); });
    const o = b[1] + .5 + (q * 3 + i) * .24; inkAt(`lo${q}${i}`, ring(X(i) - 78, y + 40 - d.rooms[i] * S[q] / 2, 52, 40 + d.rooms[i] * S[q] / 2, 40), 9, o, .22, PINK); cue('paste', o, .7); }));
  const mean = r => [L.engine[r].reduce((a, c) => a + c) / 3, L.memory[r].reduce((a, c) => a + c) / 135 * 100]; put(Paper('avg', 1010, 330, 'kraft', 12), 540, 1255, { at: b[2] - .1, how: 'left' }); if (t > b[2]) { put(Fig('averages (our arithmetic)'), 290, 1130, { at: b[2] + .2, mute: 1 }); [0, 1].forEach(q => { put(Clipping(['engine', 'memory'][q], 44, { bg: ['white', 'green'][q], seed: 'av' }), 130, 1210 + q * 124, { at: b[2] + .3 + q * .2, r: -3, mute: 1 }); ROUTES.forEach(([r, bg], j) => put(Num(Math.round(mean(r)[q]) + '%', r === 'board' ? 98 : 76, bg, { seed: 'av' + q }), 330 + j * 250, 1210 + q * 124, { at: b[2] + .5 + q * .5 + j * .15, r: (j - 1) * 3, sound: r === 'board' ? 'thud' : 'paste' })); }); }
  inkAt('won', ring(X(2), Y[1] + 40 - L.memory.recipe[2] * S[1] / 2, 56, 40 + L.memory.recipe[2] * S[1] / 2, 44), 13, b[3] + .4, .4, BLUE); put(Clipping('if…', 90, { bg: RECIPE }), 985, 700, { at: b[3] + 1.2, r: 8, sound: 'thud' });
}),

scene('price', { rest: { 2: .5 } }, (t, b, e) => {
  stock('grey'); put(Fig('Fig. 14   the price of talk'), 260, 52, { at: .4, mute: 1 }); const c = [540, 610], N = 8, at = i => [c[0] + Math.cos(i / N * 6.2832 - 1.57) * 390, c[1] + Math.sin(i / N * 6.2832 - 1.57) * 400], nt = i => [c[0] + Math.cos(i / N * 6.2832 - 1.57) * 215, c[1] + Math.sin(i / N * 6.2832 - 1.57) * 205];
  put(Cork(640, 600), ...c, { at: .4, sound: 'thud', boil: 0 }); if (t < b[1] - .1) put(Cutout('coins', .7), ...c, { at: .8, sound: 'thud', boil: 0 }); put(Clipping('not free', 130), c[0], c[1] + 250, { at: 1.1, r: -4, sound: 'thud', until: b[1] - .1 });
  const g0 = b[2] + .3, dt = (e[2] - g0 - .5) / N, k = clamp(Math.floor((t - g0) / dt) + 1, 0, N), dry = t > b[4] - .1; for (let i = 0; i < k && t > g0; i++) for (let j = 0; j < N; j++) if (i !== j) { const [x, y] = nt(i), [u, v] = at(j); Ink(`w${i}${j}`, [[x, y], [lerp(x, u, .8), lerp(y, v, .8)]], 4.5, (t - g0 - i * dt) / .25, i === k - 1 ? PINK : '#5b534e'); }
  for (let i = 0; i < N; i++) { cue('paste', g0 + i * dt, .8); Worker(...at(i), .2, { at: b[1] + .1 + i * .09, busy: 1, mute: i > 3 }); put(Slip(i % 2 ? 'white' : 'yellow', 104, 74, i), ...nt(i), { at: b[1] + 1 + i * .13, r: (i - 4) * 4 }); }
  if (t > g0) put(Num(String(k * (N - 1)), 190, 'white', { seed: 'cnt' }), ...c, { r: -3, boil: 0 }); put(Clipping('8 × 7 = 56 readings', 78), 540, 1190, { at: e[2] - .1, r: -2, sound: 'thud', until: b[4] - .1 });
  for (let i = 0; i < 6; i++) put(Cutout('coins', .24), 130 + i * 164, 1345, { at: b[3] + .3 + i * .16, sound: 'thud', boil: 0, until: b[4] - .1 });
  if (dry) { page('p2', 'cream', b[4] - .1); const p = clamp((t - b[4] - .5) / 1.7), h = Math.round(lerp(3, 15, p)) * 68; put(Clipping('the board', 78, { bg: BOARD }), 290, 170, { at: b[4] + .2, r: -3 }); if (t > b[4] + .4) put(Receipt(h, 0), 290, 270 + h / 2, { boil: 0 }); for (let i = 0; i < 12; i++) cue('shuffle', b[4] + .5 + i * .14, .3);
    put(Clipping('the recipe', 78, { bg: RECIPE }), 770, 170, { at: b[5] + .1, r: 3 }); put(Paper('bill', 440, 560, RECIPE, 10), 770, 560, { at: b[5] + .3, how: 'right' }); [['side by side', 390], ['check', 560], ['combine', 730]].forEach(([w, y], i) => { put(Clipping(w, 48, { seed: 'bl' }), 690, y, { at: b[5] + .7 + i * .25, r: i - 1, mute: 1 }); put(Cutout('coins', .17), 915, y, { at: b[5] + 1 + i * .3, sound: 'thud', boil: 0 }); }); tick('plan', 770, 960, b[5] + 2, 1.5); }
}),

scene('strong', { rest: { 0: .1 }, tail: .7 }, (t, b, e) => {
  stock('book'); const S = L.strong, k = 25.5, x0 = 90, D = [[S.small, 560, b[1]], [S.large, 980, b[2]]]; put(Fig('Fig. 15   the engine again: one agent, then a swarm with a recipe'), 535, 60, { at: .4, mute: 1 }); words(['who', 'gains', 'most?'], 190, 130, b[0] + .4, .25);
  D.forEach(([d, y, a], i) => { put(Clipping(['a small AI', 'a leading AI'][i], [62, 86][i]), [375, 480][i], y - 150, { at: a + .1, r: -2 }); Worker([130, 140][i], y - 150, [.15, .25][i], { at: a, busy: 1 }); [[d[1], 'white', 0, .2], [d[2], RECIPE, 104, .5]].forEach(([v, bg, dy, u], j) => { const at = a + (e[1 + i] - a) * u; if (t > at) Strip(x0, y + dy, x0 + v * k * ease((t - at) / .6), y + dy, 92, bg, `st${i}${j}`); put(Num(`+${v}%`, 84), x0 + v * k + (v > 25 ? -120 : 130), y + dy + (v > 25 ? 0 : 0), { at: at + .5, r: 2 - j * 4, sound: 'thud' }); }); put(Fig(d[0]), 850, y - 130, { at: a + .3, mute: 1 }); });
  put(Clipping('a skill, and a hard one', 92), 540, 1290, { at: b[3] + .8, r: -2, sound: 'thud' });
}),

scene('limits', { rest: { 3: .2 }, tail: .7 }, (t, b, e) => {
  stock('grey'); put(Fig('Fig. 16   what this does not show'), 290, 52, { at: .4, mute: 1 }); ROUTES.forEach(([r, bg, name], i) => { const x = 192 + i * 348, y = 400; Pinned(Paper('lm' + r, 316, 500, bg, 10), x, y, .5 + i * .18, { sound: 'thud', r: (i - 1) * 1.6 }); Worker(x - 6, y + 40, .3, { at: .8 + i * .18, lead: true, mute: 1 }); put(Clipping(['tool one', 'tool two', 'tool three'][i], 54), x, y + 200, { at: b[2] + .4 + i * .22, r: (i - 1) * -4 }); });
  put(Paper('own', 330, 96, 'white', 7), 540, 500, { at: b[2] + 1.6, r: -7 }); put(StampMark('LETTA’S OWN', 38), 540, 500, { at: b[2] + 1.9, r: -7, sound: 'stamp' }); put(Clipping('more than talk?', 92), 540, 690, { at: b[3] + .8, r: -2, sound: 'thud' });
  if (t > b[1]) { put(Paper('tapem', 1000, 150, 'yellow', 5), 540, 830, { at: b[1] + .1, how: 'left', boil: 0 }); if (t > b[1] + .6) for (let i = 0; i < 49; i++) { g.fillStyle = COL.ink; g.fillRect(60 + i * 20, 757, 3, i % 5 ? 22 : 40); } [['1 lab', 200], ['2 tests', 500], ['a few runs', 840]].forEach(([w, x], i) => put(Clipping(w, 70, { seed: 'tm' }), x, 855, { at: b[1] + .5 + i * .75, r: (i - 1) * 3, sound: 'thud' })); }
  if (t > b[4] - .1) { put(Paper('sf', 960, 440, 'white', 12), 540, 1160, { at: b[4] - .05, how: 'right', r: -.8 }); put(Fig('Salesforce AI Research, arXiv 2612.31265'), 560, 985, { at: b[4] + .5, mute: 1 }); put(Clipping('how work is organised', 88, { bg: 'green' }), 540, 1110, { at: b[4] + 1.1, r: -1.5, sound: 'thud' }); put(Clipping('how richly workers talk', 54), 540, 1290, { at: b[5] + 1.3, r: 2 }); if (t > b[5]) put(Clipping('often matters more than', 40, { bg: 'yellow' }), 540, 1208, { at: b[5] + .2, r: 1, mute: 1 }); }
}),

scene('ending', { rest: { 2: 1.2, 3: .5, 4: .5 }, tail: 4.6 }, (t, b, e) => {
  const out = i => b[3] + .5 + [5.4, 1.2, 0, .6, 2.4, 1.8, 3][i] * (e[3] - b[3] + .3) / 5.6, z = b[4] - .15, green = Slip('green', 118, 82), cut = e[2] - .1;
  if (t < z + .5) { stock('grey'); plan(null, { gone: out }); if (t < out(0)) inkAt('keep', ring(552, 700, 190, 200), 12, b[1] + 1.2, .5, BLUE);
    if (t < cut + .7) put(green, 940, 390, { at: b[2] + .5, r: 6, sound: 'thud' }); [[2, 3, 182, 'a'], [1, 2, 182, 'b'], [4, 5, 1186, 'c'], [5, 6, 1186, 'd']].forEach(([p, q, y, k], i) => { const x = (ROOM[p][0] + ROOM[q][0]) / 2, at = cut + (i ? .9 + i * .25 : .35); put(Window(), x, y + 40, { at, sound: 'thud', boil: 0 }); });
    if (t > cut - .4 && t < cut + .5) put(Cutout('scissors', .42), 707, 330 + Math.sin((t - cut) * 24) * 14, { r: 0, boil: 0 }); cue('slide', cut - .4); if (t >= cut + .7) ride(green, [[940, 390], [800, 240], [707, 222], [600, 240], [470, 250], [250, 235]], cut + .7, 1.3); }
  if (t > z) { page('wall', 'cream', z); hush(b[4] - .2, 1.6); Pin(540, 690, e[5] + .45, .3, { sound: 'thud' }); const c = e[5] + 1.5; [['After “Studying Swarm Architectures”, Letta, 29 December 2026'], ['The queue, the curves, the 56 and the averages are our own'], ['Collage style inspired by Artful Being’s film on Boolean logic']].forEach(([s], i) => { if (t > c + i * .4) put(Fig(s), 540, 1240 + i * 62); }); }
}),
];
function bug(x, y, s, at) { put(sprite('bug', 90, 76, (c, r) => { c.fillStyle = COL.ink; c.strokeStyle = COL.ink; c.lineWidth = 5; for (const q of [-1, 0, 1]) for (const d of [-1, 1]) { c.beginPath(); c.moveTo(45 + q * 11, 40); c.lineTo(45 + q * 20 + 3, 40 + d * 22); c.lineTo(45 + q * 26 + 3, 40 + d * 34); c.stroke(); } c.beginPath(); c.ellipse(45, 40, 27, 17, 0, 0, 7); c.fill(); c.beginPath(); c.arc(74, 40, 10, 0, 7); c.fill(); }, .4), x, y, { at, s, boil: 1, sound: 'flip', r: 12 }); }
