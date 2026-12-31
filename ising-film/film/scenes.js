// THE STORY. A silly everyday statement, broken by logic, that turns out to hold up the world.
let EV;                                                    // evidence.json: the only source of numbers on screen
const upTile = (s, big) => sprite(`up:${s}`, s, s, (x, r) => arrowTile(x, r, s, 'pink', 1)), dnTile = s => sprite(`dn:${s}`, s, s, (x, r) => arrowTile(x, r, s, 'blue', -1));
function arrowTile(x, r, s, color, d) {
  fillPaper(x, r, rectPts(r, s, s, s * .07), COL[color], s, s); x.save(); x.translate(s/2, s/2); x.scale(1, d); x.filter = 'url(#press)'; x.fillStyle = COL.ink; x.beginPath();
  [[0,-.34],[.27,-.03],[.1,-.05],[.1,.33],[-.1,.33],[-.1,-.05],[-.27,-.03]].forEach(([a, b], i) => i ? x.lineTo(a*s, b*s) : x.moveTo(a*s, b*s)); x.fill(); x.restore(); x.filter = 'none';
}
const TS = 68, GX = 62, GY = 262, cell = (i, j) => [GX + 34 + j * 71, GY + 34 + i * 71];
function crowd(state, at, o = {}) {                        // one slice of the simulated cube, as paper tiles
  for (let i = 0; i < EV.H; i++) for (let j = 0; j < EV.W; j++) { const [x, y] = cell(i, j), r = (rng(`t${i},${j}`)() - .5) * 5;
    if (o.skip && o.skip(i, j)) continue; const a = at < 0 ? -9 : at + (i * .09 + rng(`q${i},${j}`)() * .22); put(state[i * EV.W + j] === '1' ? upTile(TS) : dnTile(TS), x, y, { at: a, r, mute: 1, boil: 0 }); }
}
const plate = (cx, cy, w, h, at, key, o = {}) => { put(Oval(key, w, h, 'yellow'), cx, cy, { at, boil: 0, ...o }); if (o.until == null || NOW < o.until) inkAt(key + 'i', ring(cx, cy, w * .385, h * .35), 8, at + .2, .55); };
const FL = [[.46,0],[.6,.2],[.63,.4],[.75,.25],[.87,.46],[.97,.68],[.93,.87],[.78,1],[.22,1],[.07,.87],[.03,.64],[.13,.42],[.2,.26],[.29,.47],[.37,.3],[.33,.13]];
const flame = (w, h, k) => { const r = rng('fl' + k); return FL.map(([x, y]) => [(x + (r() - .5) * .07 * (1 - y)) * w, (y + (y < .97 ? (r() - .5) * .09 : 0) + .03) * h]); };

function zerosOnCircle(t, { cx, cy, R, at, pins, creep, over, ray = 1 }) {        // the 27 zeros of a 3x3x3 crowd, creeping towards 1 as it cools
  inkAt('ax', [[cx - R - 83, cy], [cx + R + 83, cy]], 4, at + .8, .4); inkAt('ay', [[cx, cy - R - 83], [cx, cy + R + 83]], 4, at + 1.1, .4); inkAt('unit', ring(cx, cy, R, R, 90), 11, at + 1.4, 1);
  const ks = EV.zeros, p = clamp((t - creep) / over), e = p * p * (3 - 2 * p), Z = ks[Math.round(e * (ks.length - 1))], A = [...Z.flatMap(a => [a, -a]), Math.PI].sort((a, b) => Math.abs(b) - Math.abs(a));
  A.forEach((a, i) => { const on = pins + i * .085; cue('pin', on, .5); if (t < on || !ray) return; const x = cx + Math.cos(a) * R, y = cy - Math.sin(a) * R; Strip(cx, cy, x, y, 8, 'blue', 'z' + i); });
  A.forEach((a, i) => { const on = pins + i * .085; if (t < on) return; put(sprite('pin', 34, 34, (x, r) => fillPaper(x, r, ovalPts(r, 34, 34, 9), COL.pink, 34, 34), .7), cx + Math.cos(a) * R, cy - Math.sin(a) * R, { at: on, mute: 1, boil: 0 }); });
  return A;
}

const SHORT = [
{ name: 'magnet', dur: 11, cap: [[.3, 2.4, 'This is a magnet.'], [3, 2.3, 'Heat it up enough…'], [5.6, 2, '…and it isn’t.'], [7.9, 2.9, 'At one exact temperature,\nit simply stops.']],
  draw(t) {
    hush(5.5, 5.2); stock('grey'); plate(540, 1040, 980, 640, -9, 'p1');
    if (t >= 2.9) for (const [i, c, w, h, x] of [[0,'kraft',430,560,540],[1,'pink',320,400,536],[2,'yellow',190,236,544]]) put(Shape(`flame${i}:${Math.floor(t * 6) % 4}`, w, h, c, flame(w, h, i + '' + Math.floor(t * 6) % 4)), x, 1290 - h / 2, { at: 2.9 + i * .17, how: 'down', until: 7.8, exit: 'down', sound: i ? 'slide' : 'fire' });
    const fall = clamp((t - 5.5) * 1.7, 0, 9), drop = fall * fall * 900;
    [[352,1112,-4,.36],[362,1262,7,.34],[724,1138,5,.36],[716,1290,-6,.34]].forEach(([x, y, r, s], i) => { if (i === 0) cue('clink', 5.75); const d = Math.max(0, drop - i % 2 * 0 - (i > 1 ? 60 : 0)); if (y + d < 2100) put(Cutout('clip', s), x, y + d, { r: r + d * .05 * (i % 2 ? 1 : -1) }); });
    if (t < 5.5) put(Cutout('magnet', 1.02), 540, 740, { r: -2 }); else put(Cutout('magnet_cold', 1.02), 540, 740, { at: 5.5, r: -2, sound: 'thud' });
    if (t >= 3.1) { const T = Math.round(lerp(20, 770, out3((t - 3.1) / 2.3)) / 10) * 10; put(Clipping((t > 5.4 ? 770 : T) + '°C', 118, { font: FAT, weight: 400, base: .34, seed: 'T' }), 540, 1345, { at: 3.1, r: 2 }); }
    const w = words(['This', 'is', 'a', 'magnet.'], 268, 116, .25, .3, { max: 900 });
    if (t >= 5.9) { inkAt('caret', [[w[1][0] + 44, 372], [w[1][0] + 74, 318], [w[1][0] + 106, 374]], 10, 5.9, .25); put(Hand('n’t', 190), w[1][0] + 84, 158, { at: 6.15, r: -6, sound: 'scratch' }); }
  } },

{ name: 'title', dur: 4.2, cap: [], draw(t) {
    stock('grey'); plate(540, 1240, 1000, 660, .1, 'p2'); put(Cutout('cube', 1), 540, 1020, { at: .45, r: 0, sound: 'thud' });
    g.save(); const k = frameOf(t, .9); if (k >= 0) { cue('thud', .9); g.translate(540, 390); g.scale(k ? 1 : 1.08, k ? 1 : 1.08); g.fillStyle = '#fff'; g.fillRect(-452, -205, 904, 410); g.fillStyle = '#000'; g.textAlign = 'center'; g.font = `900 148px ${SANS}`; g.letterSpacing = '-2px'; g.fillText('100 YEARS', 0, -26); g.fillText('OF YES/NO', 0, 134); g.letterSpacing = '0px'; } g.restore();
  } },

{ name: 'crowd', dur: 17.6, cap: [[.4, 2.7, 'Why? Picture a crowd\nof tiny magnets.'], [3.5, 2.7, 'Each one can only say\nup, or down.'], [6.7, 2.7, 'Each one likes to agree\nwith its neighbours.'], [9.9, 2.4, 'But heat makes them fidget.'], [12.7, 3.8, 'Too much, and the whole\nagreement falls apart.']],
  draw(t) {
    stock('cream'); const n = EV.heat.length, f = t < 9.9 ? 0 : Math.min(n - 1, Math.floor((t - 9.9) * 7.2)), S = EV.heat[f]; cue('shuffle', .3, 1.6); for (let q = 0; q < 5; q++) cue('fidget', 10 + q * 1.15, .5 + q * .12);
    crowd(S.g, t < 3 ? .3 : -1);
    put(Fig('Fig. 1'), 122, 208, { at: .3, mute: 1 }); if (t > 9.9) put(Fig('a real simulation: 110,592 magnets, one slice shown'), 560, 208, { at: 9.9, mute: 1 });
    // thermometer
    put(Paper('th', 92, 990, 'white', 8), 985, 760, { at: 1.6, how: 'right' }); if (t > 2.1) { const T = S.T, y1 = 1190, y0 = lerp(1110, 330, clamp((T - 2) / 5.7)); Strip(985, y1, 985, y0, 30, 'pink', 'merc'); Ink('tube', [[966,1160],[966,318],[985,298],[1004,318],[1004,1160]], 6); Ink('bulb', ring(985, 1192, 34), 7); g.fillStyle = COL.pink; g.beginPath(); g.arc(985, 1192, 27, 0, 7); g.fill(); const yc = lerp(1110, 330, (4.5115 - 2) / 5.7); if (t > 12.6) inkAt('tc', [[944, yc], [1026, yc]], 9, 12.6, .2); }
    if (t > 3.3 && t < 7) { put(upTile(380), 300, 720, { at: 3.6, r: -4, until: 6.4, exit: 'left', sound: 'thud' }); put(dnTile(380), 690, 800, { at: 4.7, r: 5, until: 6.4, exit: 'right', sound: 'thud' }); }
    if (t > 6.7 && t < 9.9) { const [x, y] = cell(6, 5); for (const [dx, dy, i] of [[0,-1,0],[1,0,1],[0,1,2],[-1,0,3]]) { const a = 7.3 + i * .22; cue('paste', a, .6); if (t > a) Strip(x + dx * 24, y + dy * 24, x + dx * 24 + dx * 78 * clamp((t - a) * 5), y + dy * 24 + dy * 78 * clamp((t - a) * 5), 15, 'yellow', 's' + i); } inkAt('circ', ring(x, y, 128, 122), 10, 8.2, .6); }
  } },

{ name: 'dimensions', dur: 15.6, holds: [[4.1, 1.35], [7.7, .85]], cap: [[.3, 3.7, 'It’s called the Ising model.\nIn a line, it was solved in 1925.'], [4.3, 3.2, 'On a flat sheet, Lars Onsager\nsolved it in 1944.'], [7.9, 2.6, 'But we don’t live\non a flat sheet.'], [11.1, 4.1, '82 years later, the cube\nhad still not been solved.']],
  draw(t) {
    stock('book');
    put(Paper('d1', 960, 292, 'yellow', 16), 540, 300, { at: .3, r: -1.2, how: 'left' }); put(Cutout('line', .82), 420, 318, { at: .8, r: -1 }); put(Fig('Fig. 2a   a line'), 214, 205, { at: .9, mute: 1, r: -1 });
    put(StampMark('SOLVED 1925', 43), 846, 372, { at: 2.4, r: -9, sound: 'stamp', mul: 1, boil: 0 });
    put(Paper('d2', 960, 432, 'green', 16), 540, 690, { at: 4.2, r: .9, how: 'right' }); put(Cutout('sheet', .74), 400, 726, { at: 4.7, r: 1 }); put(Fig('Fig. 2b   a sheet'), 232, 522, { at: 4.8, mute: 1 }); put(Paper('d2w', 330, 118, 'white', 8), 822, 800, { at: 6, r: -6, mute: 1 }); put(StampMark('SOLVED 1944', 38), 822, 800, { at: 6.2, r: -6, sound: 'stamp', mul: 1, boil: 0 });
    put(Paper('d3', 960, 506, 'kraft', 16), 540, 1180, { at: 7.8, r: -.8, how: 'left' }); put(Cutout('cube', .585), 380, 1200, { at: 8.3, r: 0, sound: 'thud' }); put(Fig('Fig. 2c   a cube'), 214, 962, { at: 8.4, mute: 1 }); put(Clipping('?', 250, { font: FAT, weight: 400, base: .35 }), 800, 1180, { at: 9.2, r: 8, sound: 'thud' });
    hush(10.8, 1.3); if (t >= 10.9) { put(sprite('flood', W + 60, H + 60, x => x.drawImage(IMG.stock_cream, 0, 0, W + 60, H + 60), 2), 540, 960, { at: 10.9, how: 'down', boil: 0 });
      if (t > 11.4) { const y = Math.round(lerp(1944, 2026, out3((t - 11.4) / 1.7))); put(Printed(String(y - 1944), 760), 540, 690, { at: 11.4, sound: 'thud', boil: 0 }); put(Printed('years', 150, { font: SERIF, weight: 900 }), 540, 1110, { at: 12.3 }); put(Fig(`1944 – ${y}`), 540, 1240, { at: 12.3, mute: 1 }); for (let q = 0; q < 8; q++) cue('tick', 11.45 + q * q * .025 + q * .05, .5); } }
  } },

{ name: 'circle', dur: 17.4, holds: [[3.3, 1.55], [7.1, .7]], cap: [[.3, 2.9, 'In 1952, Lee and Yang\nfound a strange clue.'], [3.5, 3.5, 'Turn the crowd into one equation,\nand ask when it equals zero.'], [7.3, 2.8, 'Every answer lands\non a perfect circle.'], [10.4, 2.9, 'As the crowd cools,\nthey creep towards one point.'], [13.6, 3.5, 'In an endless cube, touching it\nis how a magnet is born.']],
  draw(t) {
    stock('grey'); const cx = 540, cy = 860, Ra = 372; put(Paper('gr', 980, 980, 'green', 14), cx, cy, { at: .3, r: -1.2, how: 'right', boil: 0 });
    put(Fig('Fig. 3   27 magnets, 27 zeros, computed exactly'), 540, 322, { at: 1.2, mute: 1 }); zerosOnCircle(t, { cx, cy, R: Ra, at: .3, pins: 7.3, creep: 10.5, over: 5.6 });
    if (t > 10.4) { inkAt('target', ring(cx + Ra, cy, 44, 44, 40), 9, 10.4, .4); put(Clipping('here', 58), cx + Ra + 6, cy + 112, { at: 10.9, r: -6 }); cue('creep', 10.7, 5); }
    if (t > 3.4) { const w = words(['crowd', '=', '0'], 212, 118, 3.8, .45); }
  } },

{ name: 'claim', dur: 17.6, holds: [[3.7, 1.35], [14, .9]], cap: [[.3, 3.2, 'In December 2026, four physicists\nsaid they’d cracked the cube.'], [3.8, 2.6, 'An AI supplied\nthe main derivations.'], [6.8, 3.7, 'Not with a neat formula, but an\nendless list of whole numbers.'], [10.9, 2.9, 'For this film, we recounted\nthe first three rows by hand.'.replace('by hand', 'from scratch')], [14.2, 2.8, 'They match.']],
  draw(t) {
    stock('book'); const ex = { until: 6.6, exit: 'left' };
    if (t < 7.6) { put(Paper('np', 900, 1010, 'white', 22), 540, 760, { at: .3, r: -2.5, how: 'down', ...ex }); const tilt = (x, y) => [540 + (x - 540) * .999 + (y - 760) * .0436, 760 + (y - 760) * .999 - (x - 540) * .0436], pr = (s, x, y, at) => put(s, ...tilt(x, y), { at, r: -2.5, mute: 1, ...ex });
      pr(Printed('The Daily Lattice', 104, { font: '"Chomsky"' }), 540, 336, .85); pr(Fig('18 December 2026'), 540, 424, .85);
      if (t < 6.6 && t > .9) for (const y of [394, 456]) { const a = tilt(130, y), b = tilt(950, y); Ink('rl' + y, [a, b], 4); }
      pr(Printed('Cube solved,', 124, { font: SERIF, weight: 900 }), 540, 540, 1.2); pr(Printed('say physicists', 124, { font: SERIF, weight: 900 }), 540, 668, 1.5); cue('paste', 1.2); cue('paste', 1.5); pr(Cutout('cube', .56), 330, 990, 1.9); cue('thud', 1.9);
      if (t < 6.6 && t > 1.9) for (let i = 0; i < 11; i++) { const y = 822 + i * 33, a = tilt(562, y), b = tilt(562 + (i === 10 ? 200 : 352 + (rng('l' + i)() - .5) * 24), y); Ink('tx' + i, [a, b], 7, 1, '#6d6762'); }
      put(Clipping('+ 1 AI', 150, { bg: 'yellow' }), 700, 1190, { at: 3.9, r: 7, sound: 'thud', ...ex }); }
    if (t > 6.7) { const rows = EV.pal, Y = [330, 520, 710], sz = [118, 104, 88];
      rows.forEach((row, i) => { const at = 7 + i * .75, bg = ['pink', 'yellow', 'white'][i]; words(row.map(String), Y[i], sz[i], at, .1, { bg, cx: 480, seed: i, max: 850 }); tick('ok' + i, 968, Y[i] + 4, 11.3 + i * .75, .85); });
      for (let i = 0; i < 4; i++) { const n = 9 + 2 * i, y = 880 + i * 128, s = 70 - i * 9; for (let j = 0; j < n; j++) put(sprite(`blank:${i}:${j}`, s, s * 1.1 | 0, (x, r) => { fillPaper(x, r, rectPts(r, s, s * 1.1, 7), COL[['pink','yellow','white','blue'][i]], s, s * 1.1); x.fillStyle = COL.ink; for (let q = -1; q < 2; q++) { x.beginPath(); x.arc(s/2 + q * s * .2, s * .58, s * .055, 0, 7); x.fill(); } }), 520 + (j - (n - 1) / 2) * (s + 12), y + (rng('b' + i + j)() - .5) * 14, { at: 9.4 + i * .28 + j * .02, r: (rng('c' + i + j)() - .5) * 9, mute: j > 0, alpha: 1 - i * .2 }); }
      if (t > 14.1) put(StampMark('MATCH', 110), 540, 1130, { at: 14.2, r: -8, sound: 'stamp', mul: 1, boil: 0 }); }
  } },

{ name: 'stakes', dur: 13.6, cap: [[.3, 2.6, 'If it holds up,\nit’s a very big deal.'], [3.2, 3.9, 'Near its critical point, water obeys\nthe same numbers as the cube.'], [7.4, 2.8, 'And the cube has a twin\nin particle physics.'], [10.5, 2.9, 'Smooth things might just be\ncounting, underneath.']],
  draw(t) {
    stock('grey'); const o1 = { until: 7.3, exit: 'left' };
    if (t < 8.5) { plate(420, 1230, 760, 330, .2, 'p7', o1); put(Cutout('kettle', 1.12), 440, 960, { at: .6, r: 0, sound: 'thud', ...o1 });
      put(Clipping('374 °C, 221 bar', 58), 420, 1318, { at: 3.9, r: -2, ...o1 }); }
    // steam made of the paper's own integers
    const NUM = [1,1,1,3,6,9,8,7,10,30,60,85,105,84,64]; const src = [770, 800]; if (t > 1.4 && t < 7.2) for (let i = 0; i < 26; i++) { const t0 = 1.4 + i * .2, a = Math.floor((t - t0) * 12) / 12; if (a < 0) continue; const q = a % 5.2, r = rng('st' + i); const x = src[0] + Math.sin(q * 1.3 + i) * (30 + q * 34) + (r() - .5) * 90 * q * .55, y = src[1] - q * 165; if (y < 90) continue; put(Clipping(String(NUM[i % 15]), 62 + (r() * 26 | 0), { bg: ['white', 'white', 'yellow', 'pink'][i % 4], seed: i % 4 }), x, y, { r: Math.sin(q * 2 + i) * 16, boil: 0 }); } cue('steam', 1.4, 5.5);
    if (t > 7.2 && t < 11.4) { const c = 7.4, ox = { until: 10.3, exit: 'left' }; put(Paper('tw', 1000, 640, 'yellow', 16), 540, 800, { at: c, how: 'right', r: 1, ...ox }); put(Cutout('cube_pink', .62), 300, 800, { ...ox, at: c + .5, r: -3, sound: 'thud' }); put(Cutout('cube_blue', .62), 780, 800, { ...ox, at: c + 1, r: 3, sound: 'thud' }); if (t < 10.3) { inkAt('eq1', [[506, 780], [574, 780]], 12, c + 1.4, .15); inkAt('eq2', [[506, 822], [574, 822]], 12, c + 1.6, .15); } put(Fig('Fig. 4   magnets, and a lattice gauge theory'), 540, 440, { ...ox, at: c + .6, mute: 1, r: 1 }); }
    if (t > 10.4) { const wave = u => [60 + u * 960, 760 - Math.sin(u * 6.6 - .5) * 330 * (.45 + u * .6)]; inkAt('wave', Array.from({ length: 120 }, (_, i) => wave(i / 119)), 17, 10.6, .9);   // a smooth curve…
      for (let i = 0; i < 40; i++) { const at = 11.55 + i * .034, [x, y] = wave(i / 39); put(Clipping(String(NUM[i % 15]), 58, { bg: ['white', 'pink', 'yellow', 'blue'][i % 4], seed: 'w' + i % 4 }), x, y + (rng('w' + i)() - .5) * 26, { at, r: (rng('v' + i)() - .5) * 30, v: .35, boil: 0 }); } }   // …made of whole numbers
  } },

{ name: 'homework', dur: 17.6, holds: [[8.7, .6]], cap: [[.3, 3, 'But it’s brand new,\nand not yet peer reviewed.'], [3.7, 2.2, 'One: do the numbers fit?'], [6.1, 3.5, 'To one part in a million, going by\nthe first 34 rows.'], [9.9, 2.2, 'Two: did a computer\ncheck the proof?'], [12.3, 2, 'The authors say yes.'], [14.6, 2.8, 'Three: did they prove\nthe right thing?']],
  draw(t) {
    stock('book'); words(['Check', 'your', 'working'], 250, 116, .5, .3);
    const box = (y, at, k) => inkAt('bx' + k, [[92, y - 52], [196, y - 50], [194, y + 52], [94, y + 50], [92, y - 56]], 9, at, .35);
    box(470, 3.6, 1); put(Printed('the numbers', 92, { font: SERIF, weight: 900 }), 500, 462, { at: 3.7 });
    put(Paper('n1', 800, 118, 'yellow'), 600, 615, { at: 4.6, r: -1, how: 'right' }); put(Paper('n2', 800, 118, 'blue'), 600, 742, { at: 5, r: .8, how: 'right' });
    put(Fig('this paper'), 330, 612, { at: 5, mute: 1, r: -1 }); put(Fig('simulations'), 336, 740, { at: 5.4, mute: 1, r: .8 }); put(Printed('4.51151873', 92, { font: SERIF, weight: 900 }), 720, 608, { at: 5, mute: 1, r: -1, boil: 0 }); put(Printed('4.51152326', 92, { font: SERIF, weight: 900 }), 720, 736, { at: 5.4, mute: 1, r: .8, boil: 0 });
    put(Fig('critical temperature, in units of J/k'), 600, 838, { at: 5.6, mute: 1 });
    if (t > 6.2 && t < 9.8) { const p = out3((t - 6.2) / 1.6), x = lerp(520, 848, p); put(Cutout('glass', .82), x + 94, 742, { at: 6.2, until: 9, exit: 'right', how: 'right', boil: 0 }); }
    tick('k1', 148, 466, 8.9);
    box(985, 9.8, 2); put(Printed('the steps', 92, { font: SERIF, weight: 900 }), 442, 977, { at: 9.9 }); put(Clipping('Lean 4', 74, { bg: 'green' }), 812, 985, { at: 11, r: 5 }); tick('k2', 148, 981, 12.7);
    box(1210, 14.5, 3); put(Printed('the question', 92, { font: SERIF, weight: 900 }), 506, 1202, { at: 14.6 }); if (t > 15.6) put(Hand('?', 230), 152, 1196, { at: 15.7, r: 9, sound: 'scratch' }); inkAt('und', [[258, 1268], [500, 1276], [742, 1264]], 9, 16, .4);
  } },

{ name: 'syllogism', dur: 18, cap: [[.3, 2, 'Because logic has a catch.'], [2.6, 2.3, '“All magnets are cupcakes.”'], [5.1, 2, '“This is a magnet.”'], [7.3, 2.4, '“So this is a cupcake.”'], [10.35, 2.75, 'Perfectly logical.\nCompletely wrong.'], [13.3, 4.3, 'A computer can check every step.\nPeople must check the start.']],
  draw(t) {
    hush(9.4, 1.2); stock('cream'); plate(540, 1120, 980, 470, .2, 'p8'); if (t < 6) put(Cutout('cupcake', .84), 540, 900, { at: .5, until: 4.9, exit: 'left', sound: 'thud' }); put(Cutout('magnet', .84), 540, 950, { at: 5.2, how: 'right', r: 0 });
    words(['All', 'magnets', 'are', 'cupcakes.'], 178, 92, 2.6, .28); words(['This', 'is', 'a', 'magnet.'], 302, 92, 5.5, .26, { bg: 'yellow' }); words(['So', 'this', 'is', 'a', 'cupcake.'], 426, 92, 7.3, .24, { bg: 'pink' });
    if (t > 8.5) put(Cutout('icing', .86), 540, 700, { at: 8.6, r: 0, sound: 'splat' });
    if (t > 9.6) { const k = t - 9.7, y = k < .25 ? lerp(560, 1010, k * 4) : k < .55 ? 1010 : lerp(1010, -400, clamp((k - .55) * 2.4)); if (k < 1) put(Cutout('stamp', .95), 560, y - 150, { boil: 0 }); if (k > .25) put(Paper('vp', 520, 200, 'white', 12), 560, 1150, { at: 9.95, mute: 1, r: -7, boil: 0 }), put(StampMark('VALID', 104), 560, 1150, { at: 9.95, sound: 'stamp', r: -7, mul: 1, boil: 0 }); }
    if (t > 13.3) { inkAt('st0', ring(540, 178, 508, 78, 70), 9, 14.9, .8); }
  } },

{ name: 'close', dur: 17.6, credits: [['The claim', 860, 0], ['Li, Li, Qi and Sun, arXiv 2612.31314, 18 December 2026', 915, 1], ['Preprint. Not peer reviewed as of 30 December 2026.', 965, 1], ['Made for this film', 1075, 0], ['Simulation, zeros and integer recount: original calculations', 1130, 1], ['Comparison value: Ferrenberg, Xu and Landau, 2018', 1180, 1], ['Narration: a synthetic voice (Piper, “Cori”)', 1230, 1], ['Collage style inspired by Artful Being’s film on Boolean logic', 1325, 1]],
  cap: [[.3, 2.4, 'So, has the cube been solved?'], [3.1, 3, 'A hundred years\nof yes and no…'], [6.5, 3.4, '…and now we wait\nfor one more.']],
  draw(t) {
    stock('grey'); const f = Math.min(EV.cool.length - 1, Math.max(0, Math.floor((t - 2.2) * 9))), hole = (i, j) => i >= 4 && i <= 9 && j >= 3 && j <= 8; cue('shuffle', .2, 1.6); for (let q = 0; q < 4; q++) cue('fidget', 2.4 + q * 1.1, .8 - q * .17);
    g.save(); g.translate(46, 0); crowd(EV.cool[f].g, t < 3 ? .2 : -1, { skip: hole }); g.restore();
    const cx = 540, cy = GY + 7 * 71 - 1; put(Paper('hole', 418, 418, 'white', 12), cx, cy, { at: 1.4, sound: 'thud', boil: 0 });
    // the undecided one: flips ever more slowly, and never settles
    let k = 0, a = 1.9, d = .22; while (t > a && k < 40) { cue('flip', a, .8); a += d; d *= 1.17; k++; } const flat = clamp((a - t) * 12) < 1 || k === 0;
    const spr = k % 2 ? upTile(330) : dnTile(330); if (t > 1.7) { g.save(); g.translate(cx, cy); g.scale(1, flat ? .28 : 1); g.translate(-cx, -cy); put(spr, cx, cy, { r: k % 2 ? -2 : 2 }); g.restore(); }
    if (t > 10.3) { put(sprite('endc', W + 60, H + 60, x => x.drawImage(IMG.stock_cream, 0, 0, W + 60, H + 60), 2), 540, 960, { at: 10.3, how: 'down', boil: 0 });
      if (t > 10.8) { words(['Yes?'], 420, 210, 10.9, .3, { cx: 300, bg: 'pink' }); words(['No?'], 580, 210, 11.3, .3, { cx: 770, bg: 'blue' });
        this.credits.forEach(([s, y, b], i) => put(Printed(s, b ? 36 : 54, b ? { font: ITAL, weight: 700, style: 'italic', track: '-.6px' } : { font: SERIF, weight: 900 }), 540, y, { at: 11.7 + i * .1, mute: 1 })); } }
  } },
];
let SCENES, TOTAL;                                         // a CUT is a running order of scenes
function useCut(list) { SCENES = list; TOTAL = 0; for (const s of SCENES) { s.holds ||= []; s.t0 = TOTAL; s.len = s.dur + s.holds.reduce((a, h) => a + h[1], 0); TOTAL += s.len; } }
useCut(SHORT);
const sceneTime = (s, u) => { for (const [h, e] of s.holds) { if (u <= h) break; u = Math.max(h, u - e); if (u === h) break; } return u; };   // film time -> scene time
const spans = s => s.cap.map(([a, d, x]) => { HOLDS = s.holds; const b = later(a), e = s.holds.filter(([h]) => h > a && h <= a + d + .35).reduce((q, h) => q + h[1], 0); return [b, d + e, x]; });

function renderAt(T) {                                     // one photographed frame
  const i = Math.max(0, SCENES.findLastIndex(s => T >= s.t0 - 1e-6)), s = SCENES[i], u = T - s.t0, t = sceneTime(s, u), k = frameOf(t, 0); CLOCK = T; g.setTransform(1, 0, 0, 1, 0, 0);
  if (i > 0 && k < 5) {                                    // the next page is slid over the last one
    const p = SCENES[i-1]; NOW = p.dur - 1 / FPS; sceneStart = p.t0; p.draw(NOW); const q = 1 - out3((k + 1) / 5), dir = i % 2 ? 1 : -1; g.save(); g.translate(dir * q * W * 1.05, 0); g.rotate(dir * q * .06); g.shadowColor = 'rgba(30,20,10,.55)'; g.shadowBlur = 40; g.fillStyle = '#ddd'; g.fillRect(0, 0, W, H); g.shadowColor = 'transparent'; g.beginPath(); g.rect(0, 0, W, H); g.clip(); NOW = t; sceneStart = s.t0; s.draw(t); g.restore();
  } else { NOW = t; sceneStart = s.t0; s.draw(t); }
  for (const [a, d, txt] of spans(s)) if (u >= a && u < a + d) Caption(txt);
}
function collectCues() { cues = []; for (const s of SCENES) { sceneStart = s.t0; HOLDS = s.holds; ENDS = s.dur; if (s.t0) cues.push(['page', s.t0, 1]); for (let t = 0; t < s.dur; t += .25) { NOW = t; s.draw(t); } } const seen = new Set(), out = cues.filter(c => { const k = c[0] + c[1]; return seen.has(k) ? 0 : seen.add(k); }).sort((a, b) => a[1] - b[1]); cues = null; return { total: TOTAL, scenes: SCENES.map(s => [s.name, s.t0, s.len, s.holds]), cues: out, captions: SCENES.flatMap(s => spans(s).map(([a, d, x]) => [+(s.t0 + a).toFixed(2), +d.toFixed(2), x])) }; }
