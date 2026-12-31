// THE LONG CUT. The same story, but this time every idea is worked through on the table: what a quarrel costs, why shape matters,
// where the zeros live, and how the paper's whole numbers fall out of the circle. Borrows scenes from the short cut.
const Q = T => Math.exp(-2 / T), CRIT = 4.51152326;          // what one quarrel multiplies the odds by, at temperature T (units of J/k)
const fresh = (key, stock) => sprite(key, W + 60, H + 60, x => x.drawImage(IMG[stock], 0, 0, W + 60, H + 60), 2);
const step = (t, times) => times.findLastIndex(a => t >= a);
const quarrels = (b, n) => { let q = 0; for (let i = 0; i < n * n; i++) { if (i % n < n - 1 && b[i] !== b[i + 1]) q++; if (i < n * n - n && b[i] !== b[i + n]) q++; } return q; };
const Mini = (b, n, s) => sprite(`mini:${b}:${n}:${s}`, n * s + 12, b.length / n * s + 12, (x, r) => { const h = b.length / n * s + 12; fillPaper(x, r, rectPts(r, n * s + 12, h, 5), COL.white, n * s + 12, h); [...b].forEach((c, i) => { x.save(); x.translate(6 + i % n * s, 6 + Math.floor(i / n) * s); arrowTile(x, r, s - 2, c === '1' ? 'pink' : 'blue', c === '1' ? 1 : -1); x.restore(); }); });
const messy = (k, n = 3) => { const r = rng('mess' + k); return Array.from({ length: n * n }, () => r() < .5 ? '1' : '0').join(''); };
const Sigma = s => sprite(`sigma:${s}`, s * .82 | 0, s, (x, r) => { const w = s * .82; fillPaper(x, r, rectPts(r, w, s, s * .06), COL.white, w, s); x.filter = 'url(#press)'; x.fillStyle = COL.ink; trace(x, [[.12,.1],[.86,.1],[.88,.32],[.8,.32],[.7,.18],[.36,.18],[.62,.49],[.34,.83],[.72,.83],[.83,.67],[.9,.67],[.87,.92],[.12,.92],[.12,.86],[.42,.51],[.12,.16]].map(([a, b]) => [a * w, b * s])); x.fill(); x.filter = 'none'; }, 1);
function line(list, y, at, gap, o = {}) {                   // like words(), but for ready-made pieces: formulae, sums, tiles
  const sp = o.sp ?? 12, ws = list.map(s => s.width - 52), z = Math.min(1, (o.max || 980) / (ws.reduce((a, b) => a + b + sp, -sp))), r = rng('ln' + y + list.length); let x = (o.cx || W / 2) - z * ws.reduce((a, b) => a + b + sp, -sp) / 2;
  return list.map((s, i) => { const w = ws[i] * z, cx = x + w / 2; put(s, cx, y + (r() - .5) * 10, { ...o, s: z, at: at + i * gap, r: (r() - .5) * 5 }); x += w + sp * z; return cx; });
}
const F = (s, z, bg) => Formula(s, z, { bg });
const plot = (x0, x1, y0, y1, X0, X1, Y0, Y1) => (x, y) => [lerp(X0, X1, (x - x0) / (x1 - x0)), lerp(Y0, Y1, (y - y0) / (y1 - y0))];
const dot = (x, y, color, at, s = 26, o = {}) => put(sprite(`dot:${color}:${s}`, s, s, (c, r) => fillPaper(c, r, ovalPts(r, s, s, 9), COL[color], s, s), .7), x, y, { at, mute: 1, boil: 0, ...o });

function borrow(name, o = {}) { const base = SHORT.find(s => s.name === name), f = o.figs || null; return { ...base, ...o, t0: 0, holds: o.holds || base.holds, draw(t) { FIGS = f; base.draw.call(this, t); FIGS = null; } }; }

const LONG = [
borrow('magnet'), borrow('title'), borrow('crowd'),

{ name: 'price', dur: 20, cap: [[.3, 2.6, 'So what does it cost\nto disagree?'], [3.2, 2.8, 'Each quarrel between neighbours\ntakes a little energy.'], [6.4, 4.8, 'And every quarrel multiplies the odds\nby the same number. Call it q.'], [11.6, 3.5, 'In the cold, q is tiny.\nQuarrels are rare.'], [15.5, 4.2, 'In the heat, q is nearly one.\nQuarrels cost almost nothing.']],
  draw(t) {
    stock('book'); put(Fig('Fig. 2   the price of a quarrel'), 300, 150, { at: .4, mute: 1 });
    const row = (y, a, tiles, bg, at) => { put(Paper('pr' + y, 1000, 236, bg, 14), 540, y, { at, how: 'left', r: (y % 3 - 1) * .5 });
      tiles.forEach((u, i) => { if (i && t > at + .6 + i * .16) { const x = 130 + i * 158, bad = u !== tiles[i - 1]; bad ? inkAt('zz' + y + i, [[x - 96, y], [x - 88, y - 20], [x - 76, y + 22], [x - 66, y - 18], [x - 58, y]], 8, at + .8 + i * .16, .2, '#a8336b') : Strip(x - 100, y, x - 56, y, 16, 'white', 'lk' + y + i); } });
      tiles.forEach((u, i) => put(u ? upTile(116) : dnTile(116), 130 + i * 158, y, { at: at + .35 + i * .16, r: (rng('rt' + y + i)() - .5) * 8 })); };
    row(320, 0, [1, 1], 'yellow', .5); put(Clipping('free', 96), 500, 320, { at: 1.6, r: -4 });
    row(585, 0, [1, 0], 'kraft', 3.1); put(Clipping('a quarrel', 84), 560, 585, { at: 4.2, r: 3 });
    put(F('× 1', 120), 880, 320, { at: 7, r: 3 }); put(F('× q', 120, 'pink'), 890, 585, { at: 8.1, r: -4, sound: 'thud' });
    row(850, 0, [1, 0, 0, 1], 'green', 9.1); put(F('× q^2', 120, 'pink'), 880, 850, { at: 10.4, r: 3, sound: 'thud' });
    if (t > 11.3) { put(Paper('qs', 1000, 384, 'white', 14), 540, 1200, { at: 11.3, how: 'up', r: .5 });
      const T = t < 15.5 ? 1 : lerp(1, 20, Math.pow(clamp((t - 15.5) / 2.2), 2)), q = Q(T); put(Clipping('q = ' + q.toFixed(2), 150, { bg: T < 4 ? 'blue' : 'pink', font: FAT, weight: 400, base: .29, tall: 1.36, seed: 'q' }), 540, 1125, { at: 11.7, r: -1.5, sound: 'thud', boil: 0 }); for (let i = 0; i < 9; i++) cue('tick', 15.6 + i * .24, .5);
      const x = v => lerp(120, 960, v); if (t > 12) { Strip(x(0), 1268, x(q), 1268, 34, T < 4 ? 'blue' : 'pink', 'qb'); inkAt('qa', [[x(0), 1290], [x(1), 1290]], 6, 12, .4); for (const [v, s] of [[0, '0'], [1, '1']]) put(Fig(s), x(v), 1330, { at: 12.3, mute: 1 }); }
      if (t > 17.3) { inkAt('qc', [[x(Q(CRIT)), 1240], [x(Q(CRIT)), 1308]], 8, 17.4, .15); put(Fig('0.64 at the tipping point'), x(Q(CRIT)) - 20, 1336, { at: 17.5, mute: 1 }); } }
  } },

{ name: 'balance', dur: 19.2, cap: [[.3, 2.6, 'Then why doesn’t everything\njust agree?'], [3.2, 4.2, 'Take 27 magnets. Only two patterns\nagree completely.'], [7.8, 2.7, '134 million don’t.'], [10.9, 2.9, 'So order is cheap,\nbut mess is everywhere.'], [14.3, 4.5, 'A magnet is a tug of war.\nHeat it, and the balance tips.']],
  draw(t) {
    hush(14.9, 1); stock('grey'); plate(540, 1200, 700, 230, .2, 'pb'); put(Fig('Fig. 3   order against mess'), 270, 150, { at: .4, mute: 1 });
    const cx = 540, cy = 470, hot = clamp((t - 15.2) / .9), swing = (a, w) => t > a ? Math.exp(-(t - a) * 1.6) * Math.sin((t - a) * 5) * w : 0;
    let a = 0; if (t > 3.9) a = -9 * out3((t - 3.9) / .6) + swing(4.3, 3); if (t > 8) a = -9 + 3.5 * out3((t - 8) / .8) + swing(8.6, 2); if (t > 15.2) a = lerp(-5.5, 11, out3(hot)) + swing(16, 4); a = Math.round(a * 2) / 2;
    if (t > 15) for (const [i, c, w, h] of [[0, 'kraft', 330, 380], [1, 'pink', 240, 270], [2, 'yellow', 140, 160]]) put(Shape(`bf${i}:${Math.floor(t * 6) % 4}`, w, h, c, flame(w, h, i + '' + Math.floor(t * 6) % 4)), cx, 1330 - h / 2, { at: 15 + i * .15, how: 'down', sound: i ? 'slide' : 'fire' });
    put(Cutout('post', 1.02), cx, 795, { at: .5, sound: 'thud', boil: 0 });
    const rad = a * Math.PI / 180, end = d => [cx + d * 352 * Math.cos(rad), cy + d * 352 * Math.sin(rad) + 30];
    for (const d of [-1, 1]) { const [x, y] = end(d); put(Cutout('pan', .84), x, y + 176, { at: .95 + (d + 1) * .12, boil: 0, sound: 'clink' });
      const base = y + 292; if (d < 0) { put(Mini('1'.repeat(27), 9, 22), x - 4, base - 38, { at: 3.7, r: -3, sound: 'thud', boil: 0 }); put(Mini('0'.repeat(27), 9, 22), x + 5, base - 116, { at: 4.4, r: 4, sound: 'thud', boil: 0 }); }
      else for (let i = 0; i < 24; i++) { const r = rng('hp' + i), lay = i < 8 ? 0 : i < 15 ? 1 : i < 21 ? 2 : 3, n = [8, 7, 6, 3][lay], j = i - [0, 8, 15, 21][lay]; put(Mini(messy(i, 6).slice(0, 27), 9, 13), x + (j - (n - 1) / 2) * (24 - lay * 2) + (r() - .5) * 14, base - 30 - lay * 42 + (r() - .5) * 16, { at: 7.7 + i * .07, r: (r() - .5) * 50, v: .5, boil: 0 }); } }
    put(Cutout('beam', .9), cx, cy, { at: .8, r: a, boil: 0, sound: 'thud' });
    put(Clipping('2', 150, { font: FAT, weight: 400, base: .34 }), 170, 1010 + (t > 15.2 ? -40 : 0), { at: 5.2, r: -4, sound: 'thud' }); put(Clipping('134,217,726', 78, { font: FAT, weight: 400, base: .34 }), 842, 1010, { at: 8.7, r: 3, sound: 'thud' });
    put(Clipping('cheap', 84, { bg: 'yellow' }), 176, 1150, { at: 11.3, r: 5 }); put(Clipping('everywhere', 74, { bg: 'blue' }), 856, 1136, { at: 12.5, r: -4 });
    if (t > 14.3) put(Clipping(Math.round(lerp(20, 770, out3((t - 15) / 1.2)) / 10) * 10 + '°C', 110, { font: FAT, weight: 400, base: .34, seed: 'T' }), cx, 285, { at: 14.4, r: -2, boil: 0 });
  } },

{ name: 'sum', dur: 16.4, cap: [[.3, 3.7, 'Now add up every pattern,\neach weighted by its odds.'], [4.5, 3, 'That one sum knows everything\nthe crowd will ever do.'], [8.1, 4, 'But a cube just ten magnets wide\nhas this many patterns.'], [13.1, 3, 'Nobody can list them.\nYou need a shortcut.']],
  draw(t) {
    hush(12.9, 1.2); stock('cream'); const P = ['111111111', '111101111', '110111111', '000111111', '101010101', '100110111', '000000000', messy(3)];
    if (t < 8.6) { P.forEach((b, i) => { const x = 170 + (i % 2) * 490, y = 270 + Math.floor(i / 2) * 226, at = .5 + i * .38, n = quarrels(b, 3); if (i) put(Clipping('+', 92, { font: FAT, weight: 400, base: .34, seed: 'pl' + i % 3 }), x - 116 - (i % 2 ? 6 : -4), y, { at: at - .1, mute: 1, r: i % 2 ? 6 : -5 }); put(Mini(b, 3, 56), x + 28, y, { at, r: (rng('mi' + i)() - .5) * 8 }); put(F(n ? `× q^{${n}}` : '× 1', 82, ['yellow', 'white', 'pink'][i % 3]), x + 228, y, { at: at + .16, r: (rng('mj' + i)() - .5) * 8, mute: 1 }); });
      put(Clipping('+ …', 110), 540, 1150, { at: 3.7, r: -3 }); if (t > 4.5) { put(Paper('zz', 760, 220, 'green', 14), 540, 1320, { at: 4.7, how: 'up', r: -1.5 }); put(Clipping('the one sum', 118), 540, 1320, { at: 5.2, r: -2, sound: 'thud' }); } }
    if (t > 7.9) { put(fresh('sumw', 'stock_white'), 540, 960, { at: 7.9, how: 'down', boil: 0 });
      if (t > 8.4) { const D = String(2n ** 1000n), per = 17, n = Math.floor(clamp((t - 8.5) / 3.6) * D.length); for (let q = 0; q < 18; q++) cue('tick', 8.6 + q * .2, .55); g.fillStyle = COL.ink; g.font = `400 84px ${FAT}`; g.textAlign = 'center'; for (let i = 0; i < n; i++) { const r = rng('dg' + i); g.fillText(D[i], 84 + (i % per) * 57 + (r() - .5) * 2, 178 + Math.floor(i / per) * 71 + (r() - .5) * 3); } }
      if (t > 13) { put(Paper('sc', 760, 230, 'white', 12), 540, 760, { at: 13.1, mute: 1, r: -7, boil: 0 }); put(StampMark('302 DIGITS', 104), 540, 760, { at: 13.1, r: -7, sound: 'stamp', mul: 1, boil: 0 }); } }
  } },

{ name: 'walls', dur: 19, cap: [[.3, 4.8, 'And shape matters. In a line, one\nquarrel cuts the crowd in half.'], [5.6, 2.9, 'That’s cheap. So a line\nnever stays a magnet.'], [9.1, 3.8, 'On a sheet, rebels need a wall of\nquarrels all the way round.'], [13.4, 4.8, 'Bigger patch, longer wall, higher\nprice. So the crowd can hold.']],
  draw(t) {
    stock('book'); put(Paper('wl', 1010, 380, 'yellow', 16), 540, 320, { at: .4, how: 'left', r: -.6 }); put(Fig('Fig. 4a   a line'), 190, 176, { at: .8, mute: 1 });
    for (let i = 0; i < 10; i++) { const x = 98 + i * 98, turn = 2.6 + (i - 5) * .16, dn = i >= 5 && t >= turn; if (i >= 5) cue('flip', turn, .8); if (i && t > 1.4 && !(i === 5 && t > 2.5)) Strip(x - 60, 300, x - 38, 300, 14, 'white', 'wk' + i); put(dn ? dnTile(80) : upTile(80), x, 300, { at: .7 + i * .06, r: (rng('wt' + i)() - .5) * 7, v: .5 }); }
    inkAt('cut', [[538, 214], [546, 262], [534, 312], [544, 386]], 12, 2.5, .2, '#a8336b'); put(F('one quarrel:  × q', 78, 'pink'), 400, 446, { at: 3.4, r: -1.5, sound: 'thud' }); put(StampMark('CHEAP', 62), 860, 440, { at: 5.7, r: -9, sound: 'stamp', mul: 1, boil: 0 });
    if (t > 8.8) { put(Paper('ws', 1010, 760, 'green', 16), 540, 960, { at: 8.9, how: 'right', r: .5 }); put(Fig('Fig. 4b   a sheet'), 200, 616, { at: 9.4, mute: 1 });
      const k = step(t, [10.3, 13.6, 15.2]), R = [0, 1, 2][k] ?? -1, X = j => 122 + j * 84, Y = i => 704 + i * 84; [10.3, 13.6, 15.2].forEach(a => cue('shuffle', a, .25));
      for (let i = 0; i < 7; i++) for (let j = 0; j < 7; j++) put(Math.max(Math.abs(i - 3), Math.abs(j - 3)) <= R ? dnTile(74) : upTile(74), X(j), Y(i), { at: 9.2 + i * .06, mute: i || j, r: (rng('w' + i + j)() - .5) * 5, boil: 0 });
      if (R >= 0) { const d = 42 + R * 84, a = [10.6, 13.9, 15.5][k]; inkAt('wall' + k, [[X(3) - d, Y(3) - d], [X(3) + d, Y(3) - d], [X(3) + d, Y(3) + d], [X(3) - d, Y(3) + d], [X(3) - d, Y(3) - d - 6]], 15, a, .5, '#a8336b'); }
      [['× q^4', 11.3], ['× q^{12}', 14.6], ['× q^{20}', 16.2]].forEach(([s, a], i) => put(F(s, 116, ['white', 'yellow', 'pink'][i]), 868, 740 + i * 200, { at: a, r: [4, -4, 3][i], sound: 'thud' })); }
  } },

borrow('dimensions', { figs: { 2: 5 } }),

{ name: 'loops', dur: 23.2, cap: [[.3, 4.5, 'Why is the cube so hard? Because the\nsame sum can be done by counting loops.'], [5.3, 4.8, 'Per magnet: three small squares, then\ntwenty-two loops of six, and so on.'], [10.7, 4.3, 'On a flat sheet, loops lie flat,\nand the sum can be tamed.'], [15.6, 3.1, 'In a cube, they can tie\nthemselves in knots.'], [19.2, 3.6, 'This is the shortest one that fits:\n24 steps.']],
  draw(t) {
    stock('grey'); const P = (x, y, z, s = 200) => [540 + (x - 1) * s * .92 - (y - 1) * s * .62, 640 - (z - 1) * s * .98 + (x - 1) * s * .3 + (y - 1) * s * .42];
    const loop = (pts, color, at, w = 24) => { const L = [...pts, pts[0]], n = Math.floor((t - at) * 12); pts.forEach((_, i) => cue('paste', at + i / 12 * 1.5, .5)); for (let i = 0; i < pts.length; i++) if (n >= i * 1.5) Strip(...P(...L[i]), ...P(...L[i + 1]), w, color, 'lp' + at + i); };
    if (t < 11.2) { put(Paper('lb', 1000, 900, 'white', 18), 540, 640, { at: .4, how: 'right', r: -.8 }); put(Fig('Fig. 6a   loops in a cube'), 250, 232, { at: .8, mute: 1 }); cue('scratch', 1, 1.2);
      if (t > 1) { const E = []; for (let a = 0; a < 3; a++) for (let b = 0; b < 3; b++) E.push([P(0, a, b), P(2, a, b)], [P(a, 0, b), P(a, 2, b)], [P(a, b, 0), P(a, b, 2)]); const n = clamp((t - 1) / 1.2) * E.length; E.forEach(([a, b], i) => { if (i < n) { g.strokeStyle = 'rgba(25,22,23,.5)'; g.lineWidth = 3; g.beginPath(); g.moveTo(...a); g.lineTo(...b); g.stroke(); } });
        if (t >= 5.6 || t < 5.2) { if (t < 5.2) loop([[1,0,1],[2,0,1],[2,0,2],[1,0,2]], 'pink', 2.9); }
        if (t >= 5.6 && t < 8.2) { loop([[1,1,1],[2,1,1],[2,1,2],[1,1,2]], 'pink', 6.2); loop([[1,1,1],[1,2,1],[1,2,2],[1,1,2]], 'yellow', 6.6); loop([[1,1,1],[2,1,1],[2,2,1],[1,2,1]], 'blue', 7); }
        if (t >= 8.2) { const S6 = [[[0,1,1],[1,1,1],[2,1,1],[2,1,2],[1,1,2],[0,1,2]], [[1,1,1],[2,1,1],[2,2,1],[2,2,2],[1,2,2],[1,1,2]], [[1,1,1],[2,1,1],[2,1,2],[2,2,2],[1,2,2],[1,2,1]]], k = Math.min(2, Math.floor((t - 8.2) / .75)); loop(S6[k], ['green', 'blue', 'pink'][k], 8.2 + k * .75, 28); }
        for (let x = 0; x < 3; x++) for (let y = 0; y < 3; y++) for (let z = 0; z < 3; z++) { const [a, b] = P(x, y, z); g.fillStyle = COL.ink; g.beginPath(); g.arc(a, b, 12, 0, 7); g.fill(); } }
      if (t > 6) { put(F('3 squares', 76, 'pink'), 245, 1250, { at: 7.5, r: -3 }); put(F('+ 22 sixes', 76, 'green'), 630, 1256, { at: 9, r: 2 }); put(F('+ …', 76), 915, 1250, { at: 9.9, r: -3 }); } }
    if (t > 10.5) { put(fresh('lfl', 'stock_book'), 540, 960, { at: 10.5, how: 'left', boil: 0 }); put(Paper('lg', 1000, 1000, 'green', 18), 540, 720, { at: 10.8, how: 'right', r: .8 }); put(Fig('Fig. 6b   loops on a sheet'), 260, 262, { at: 11.2, mute: 1 });
      if (t > 11.2 && t < 16) { for (let i = 0; i < 9; i++) for (let j = 0; j < 9; j++) { g.fillStyle = COL.ink; g.beginPath(); g.arc(140 + j * 100, 340 + i * 98, 7, 0, 7); g.fill(); } const G = p => p.map(([j, i]) => [140 + j * 100, 340 + i * 98]); [[[[0,0],[5,0],[5,2],[3,2],[3,4],[0,4],[0,0]], 'yellow'], [[[1,1],[2,1],[2,3],[1,3],[1,1]], 'pink'], [[[6,1],[8,1],[8,5],[5,5],[5,3],[6,3],[6,1]], 'blue'], [[[1,5],[4,5],[4,8],[2,8],[2,7],[1,7],[1,5]], 'white'], [[[2,6],[3,6],[3,7],[3,7],[3,6],[2,6]], 'pink'], [[[6,6],[8,6],[8,8],[6,8],[6,6]], 'pink']].forEach(([p, c], q) => { if (q === 4) return; const L = G(p), at = 11.5 + q * .4; cue('slide', at, .6); for (let i = 1; i < L.length; i++) if (t > at + i * .08) Strip(...L[i - 1], ...L[i], 22, c, 'sl' + q + i); }); } }
    if (t > 15.3) { put(fresh('lkn', 'stock_grey'), 540, 960, { at: 15.3, how: 'right', boil: 0 }); if (t > 15.7) plate(540, 1130, 900, 360, 15.7, 'pk'); put(Cutout('knot_pink', 1.42), 540, 700, { at: 16.2, r: -3, sound: 'thud' }); put(Fig('Fig. 6c   a knot on the grid'), 270, 190, { at: 16.4, mute: 1 });
      if (t > 19.4) { const n = Math.min(24, 1 + Math.floor((t - 19.5) * 10)); for (let i = 0; i < 24; i++) cue('tick', 19.5 + i * .1, .5); put(Clipping(Math.max(1, n) + ' steps', 150, { font: SERIF, seed: 'st' }), 540, 1270, { at: 19.4, r: -3, boil: 0 }); } }
  } },

{ name: 'pull', dur: 24.6, cap: [[.3, 3.6, 'In 1952, Lee and Yang\ntried something odd.'], [4.3, 3.1, 'Give every down magnet\na tag, called t.'], [7.9, 3.3, 'For two magnets, the whole sum\nis this short.'], [12.2, 2, 'Now ask: when is it zero?'], [14.6, 4.2, 'Only when t sits here: q to the left,\nand the rest straight up.'], [19.3, 4.9, 'By Pythagoras, that’s always exactly\none from the middle. A circle.']],
  draw(t) {
    stock('cream'); const ox = { until: 7.6, exit: 'left' };
    if (t < 8.8) { words(['1952'], 330, 230, .5, .2, { font: FAT, weight: 400, base: .34, bg: 'white', cx: 540, ...ox }); words(['Lee', '&', 'Yang'], 590, 150, 1.3, .3, { bg: 'yellow', ...ox });
      put(upTile(300), 300, 960, { at: 4.4, r: -4, sound: 'thud', ...ox }); put(dnTile(300), 740, 960, { at: 4.8, r: 4, sound: 'thud', ...ox }); if (t > 5.5 && t < 7.6) { const s = Math.sin(t * 3) * 8; inkAt('str', [[790, 1090], [830, 1140], [846 + s, 1180]], 6, 5.5, .15); } put(sprite('tag', 170, 220, (x, r) => { fillPaper(x, r, [[40, 0], [130, 0], [170, 46], [170, 220], [0, 220], [0, 46]], COL.yellow, 170, 220); x.fillStyle = COL.ink; x.beginPath(); x.arc(85, 34, 11, 0, 7); x.fill(); x.filter = 'url(#press)'; x.font = `900 140px ${SERIF}`; x.textAlign = 'center'; x.fillText('t', 85, 172); x.filter = 'none'; }), 850, 1262, { at: 5.6, r: Math.sin(t * 3) * 5, sound: 'thud', ...ox }); }
    if (t > 7.7) { [['11', '1', 0], ['10', 'qt', 1], ['01', 'qt', 2], ['00', 't^2', 3]].forEach(([b, s, i]) => { const x = 160 + i * 253, at = 8 + i * .5; if (t < 14.3) { [...b].forEach((c, j) => put(c === '1' ? upTile(92) : dnTile(104), x - 57 + j * 114, 340, { at: at + j * .1, r: (rng('pp' + i + j)() - .5) * 8, until: 14, exit: 'up' })); put(F(s, 124, ['white', 'pink', 'pink', 'yellow'][i]), x, 560, { at: at + .3, r: (rng('pq' + i)() - .5) * 8, until: 14, exit: 'up' }); } });
      const y = t < 14.1 ? 880 : Math.round(lerp(880, 250, out3((t - 14.1) / .5))); line([F('1', 150), F('+', 150), F('2qt', 150, 'pink'), F('+', 150), F('t^2', 150, 'yellow')].concat(t > 12.2 ? [F('=', 150), F('0', 150, 'blue')] : []), y, t > 12.2 ? -9 : 10.5, .16, { max: 960 }); cue('thud', 12.2); }
    if (t > 14.2) { const q = t < 19.8 ? .5 : .5 + .42 * Math.sin((Math.round(t * 6) / 6 - 19.8) * 1.5), cx = 540, cy = 860, Rr = 390, x = cx - q * Rr, h = Math.sqrt(1 - q * q), y = cy - h * Rr; put(Paper('pg', 1000, 940, 'green', 16), 540, 860, { at: 14.2, how: 'up', r: -.6, boil: 0 }); put(Fig('Fig. 7   two magnets, one circle'), 300, 1290, { at: 14.6, mute: 1 });
      inkAt('px', [[cx - 455, cy], [cx + 455, cy]], 4, 14.6, .3); inkAt('py', [[cx, cy - 425], [cx, cy + 425]], 4, 14.8, .3); if (t > 20.6) inkAt('pc', ring(cx, cy, Rr, Rr, 90), 11, 20.6, 1.2);
      const p1 = clamp((t - 16.4) * 3), p2 = clamp((t - 17.6) * 3); cue('slide', 16.4); cue('slide', 17.6); if (t > 19.6) { cue('slide', 19.7); Strip(cx, cy, lerp(cx, x, clamp((t - 19.6) * 4)), lerp(cy, y, clamp((t - 19.6) * 4)), 22, 'blue', 'hy'); }
      if (p1 > 0) Strip(cx, cy, cx - q * Rr * p1, cy, 26, 'pink', 'lq'); if (p2 > 0) Strip(x, cy, x, cy - h * Rr * p2, 26, 'yellow', 'lh');
      if (t > 16.6) put(F('q', 82, 'pink'), cx - q * Rr / 2, cy + 74, { at: 16.7, boil: 0 }); if (t > 17.9) dot(x, y, 'pink', 17.9, 52, { mute: 0, sound: 'pin' }); if (t > 18.3 && t < 19.8) put(F('t', 90), x - 6, y - 84, { at: 18.3, r: -5 }); if (t > 19.9) put(F('1', 82, 'blue'), lerp(cx, x, .5) + 58, lerp(cy, y, .5) - 34, { at: 20, boil: 0, sound: 'thud' });
      if (t > 21.6) { line([F('q^2', 84, 'pink'), F('+', 84), F('(1 − q^2)', 84, 'yellow'), F('=', 84), F('1', 84, 'blue')], 1368, 21.7, .16); } }
  } },

{ name: 'circle', dur: 18.8, cap: [[.3, 4, '27 magnets give 27 zeros.\nAll on the circle.'], [4.8, 4.5, 'Only one point on it is real life:\nt equals one, with no outside pull.'], [9.9, 3.5, 'As the crowd cools,\nthe zeros creep towards it.'], [13.9, 4.2, 'In an endless cube, touching it\nis how a magnet is born.']],
  draw(t) {
    stock('grey'); const cx = 540, cy = 800, Ra = 372; put(Paper('gr', 980, 980, 'green', 14), cx, cy, { at: .2, r: -1.2, how: 'right', boil: 0 }); put(Fig('Fig. 8   27 magnets, 27 zeros, computed exactly'), 540, 252, { at: .8, mute: 1 });
    zerosOnCircle(t, { cx, cy, R: Ra, at: -.2, pins: 1.5, creep: 10, over: 5.6 });
    if (t > 5) { inkAt('target', ring(cx + Ra, cy, 44, 44, 40), 9, 5.6, .4); inkAt('arr', [[968, cy + 262], [972, cy + 170], [946, cy + 66]], 8, 6.1, .25); inkAt('arh', [[930, cy + 92], [944, cy + 60], [976, cy + 78]], 8, 6.35, .15); put(F('t = 1', 96), 910, cy + 322, { at: 6.4, r: -4, sound: 'thud' }); put(Clipping('no pull', 66, { bg: 'yellow' }), 900, cy + 426, { at: 7.8, r: 4 }); cue('creep', 10.2, 5); }
  } },

{ name: 'snap', dur: 13.6, cap: [[.3, 3.8, 'Why? Because small crowds\nchange their minds smoothly.'], [4.8, 2.4, 'But an endless crowd\ncan snap.'], [8, 4.9, 'Smooth sums never snap. A zero is the\nonly place they’re allowed to break.']],
  draw(t) {
    hush(5.8, 1.7); stock('book'); put(Paper('sn', 1000, 1080, 'white', 18), 540, 760, { at: .3, how: 'down', r: -.6, boil: 0 }); put(Fig('Fig. 9   how far the crowd leans, as you pull harder'), 540, 280, { at: .6, mute: 1 }); const p = plot(-.35, .35, -1, 1, 120, 960, 1140, 400);
    inkAt('sx', [p(-.35, 0), p(.35, 0)], 4, .7, .3); inkAt('sy', [p(0, -1.06), p(0, 1.06)], 4, .9, .3); [['pull down', -.265, -.09], ['pull up', .275, -.09]].forEach(([s, x, y]) => put(Fig(s), ...p(x, y), { at: 1.1, mute: 1 }));
    inkAt('sm', EV.h.map((h, i) => p(h, EV.mSmall[i])), 14, 1.4, 1.7, '#5277c9'); put(Clipping('27 magnets', 62, { bg: 'blue' }), 280, 520, { at: 2.6, r: -4 });
    if (t > 4.8) { const L = [...EV.hBig.map((h, i) => [-h, -EV.mBig[i]]).reverse(), ...EV.hBig.map((h, i) => [h, EV.mBig[i]])]; L.forEach(([h, m], i) => { const at = 5 + (i < 12 ? i * .06 : .95 + (i - 12) * .06); cue('tick', at, .6); if (t > at) dot(...p(h, m), 'pink', at, 34); }); put(Clipping('32,768 magnets', 62, { bg: 'pink' }), 790, 1010, { at: 6.6, r: 3 }); }
    if (t > 5.9) { inkAt('sg', [p(0, -EV.mBig[0]), [530, 900], [552, 800], [528, 690], p(0, EV.mBig[0])], 13, 5.9, .16, '#a8336b'); cue('stamp', 5.95); put(Clipping('snap!', 130), 786, 660, { at: 6, r: -9, sound: 'thud' }); }
    if (t > 9.9) { put(sprite('bigpin', 146, 146, (x, r) => fillPaper(x, r, ovalPts(r, 146, 146, 13), COL.pink, 146, 146), 1.4), ...p(0, 0), { at: 10, sound: 'pin' }); put(Printed('0', 104, { font: SERIF, weight: 900 }), p(0, 0)[0], p(0, 0)[1] - 6, { at: 10.4, mute: 1 }); }
  } },

borrow('claim', { dur: 11.4, cap: SHORT.find(s => s.name === 'claim').cap.slice(0, 3) , holds: [[3.7, 1.35]] }),

{ name: 'shadows', dur: 21.4, cap: [[.3, 2.7, 'Where do the numbers\ncome from? The circle.'], [3.4, 4, 'Let every zero drop its shadow\non a ruler, from nought to one.'], [8.1, 3.4, 'Average the shadows,\nand you get one, one, one.'], [12, 5.1, 'Average their squares: three, six,\nnine, eight, seven.'], [17.7, 3, 'Then their cubes,\nand so on, for ever.']],
  draw(t) {
    stock('cream'); const cx = 540, cy = 480, Rr = 270, Z = EV.zeros[24], A = [...Z.flatMap(a => [a, -a]), Math.PI], ry = 880; put(Paper('sg', 720, 700, 'green', 14), cx, cy, { at: .2, how: 'left', r: .8, boil: 0 }); put(Fig('Fig. 10   our 27 zeros, and their shadows'), 540, 86, { at: .6, mute: 1 });
    inkAt('su', ring(cx, cy, Rr, Rr, 80), 10, .7, .7); put(Paper('ruler', 700, 104, 'yellow', 5), cx, ry + 38, { at: 3.6, how: 'up', boil: 0 }); if (t > 4) { for (let i = 0; i <= 20; i++) { const x = cx - Rr + i * Rr / 10; g.fillStyle = COL.ink; g.fillRect(x - 1.5, ry - 10, 3, i % 10 ? i % 5 ? 18 : 28 : 40); } [['0', -1], ['1', 1]].forEach(([s, d]) => put(Fig(s), cx + d * (Rr + 26), ry + 44, { at: 4.1, mute: 1 })); }
    A.map((a, i) => [cx + Math.cos(a) * Rr, cy - Math.sin(a) * Rr, i]).sort((a, b) => a[0] - b[0]).forEach(([x, y], i) => { const at = 4.7 + i * .085, k = clamp((t - at) * 3.5); cue('tick', at + .28, .5); if (t > at) { g.strokeStyle = 'rgba(25,22,23,.6)'; g.lineWidth = 3; g.setLineDash([9, 9]); g.beginPath(); g.moveTo(x, y); g.lineTo(x, lerp(y, ry, k)); g.stroke(); g.setLineDash([]); } if (k >= 1) { g.fillStyle = 'rgba(25,22,23,.72)'; g.beginPath(); g.ellipse(x, ry + 28, 8, 17, 0, 0, 7); g.fill(); } dot(x, y, 'pink', .9 + i * .03, 34); });
    if (t > 8) put(Fig('average shadow = ½ (1 − y)(1 + y + y²),  where y = q²'), 540, 992, { at: 8.6, mute: 1 });
    [['shadow', EV.rows[0], 1080, 92, 9.2, 'pink'], ['shadow^2', EV.rows[1], 1206, 88, 13.4, 'yellow'], ['shadow^3', EV.rows[2], 1330, 66, 18.6, 'white']].forEach(([s, row, y, z, at, bg], i) => { put(F(s, 62), 170, y, { at: at - .8, r: -3 }); words(row.map(String), y, z, at, [.35, .45, .1][i], { bg, cx: 680, seed: 's' + i, max: 660 }); });
  } },

{ name: 'recipe', dur: 24, cap: [[.3, 3.6, 'Swap every up for down,\nand nothing changes.'], [4.5, 5.3, 'Galois theory is the maths of swaps like\nthat. It gives a formula for every number.'], [10.4, 3, 'And then the whole cube\nfits in one sum.'], [14.3, 4.1, 'We counted seven rows ourselves.\nThe three in the paper match.'], [18.9, 4.3, 'The rest agree with a series physicists\nhave trusted for decades.']],
  draw(t) {
    stock('book'); const ox = { until: 10, exit: 'left' };
    if (t < 11.2) { const b = messy('sw', 5).slice(0, 15), flipd = t > 1.6 && t < 3.2; [1.6, 3.2].forEach(a => { cue('shuffle', a, .3); cue('flip', a); }); [...b].forEach((c, i) => { const w = (i % 5) * .05; put((c === '1') !== (t > 1.6 + w && t < 3.2 + w) ? upTile(150) : dnTile(150), 208 + (i % 5) * 166, 290 + Math.floor(i / 5) * 166, { at: .4 + i * .03, r: (rng('sw' + i)() - .5) * 7, v: .5, ...ox }); });
      words(['Galois'], 860, 190, 4.6, .2, { bg: 'yellow', ...ox }); put(Fig('Évariste Galois, 1811–1832'), 540, 1000, { at: 5, mute: 1, ...ox }); if (t > 5.8) { put(F('x^2 = 4', 110), 540, 1130, { at: 6, r: -2, ...ox }); const sw = Math.floor((t - 6.6) / .8) % 2; [6.6, 7.4, 8.2, 9].forEach(a => cue('flip', a)); if (t > 6.5) { put(F('x = 2', 104, 'pink'), sw === 1 ? 780 : 300, 1296, { at: 6.6, r: -3, ...ox }); put(F('x = −2', 104, 'blue'), sw === 1 ? 300 : 780, 1296, { at: 6.6, r: 3, ...ox }); } } }
    if (t > 10.2) { const o2 = { until: 13.9, exit: 'up' }; if (t < 15) { put(Paper('fm', 1020, 1010, 'green', 18), 540, 790, { at: 10.2, how: 'right', r: -.8, ...o2 }); line([F('the answer', 104, 'yellow'), F('=', 104)], 440, 10.7, .2, { ...o2 }); line([F('log 2', 110), F('+', 110), F('3K', 110), F('−', 110)], 600, 11.1, .16, { ...o2 });
        line([Sigma(230), F('row n', 110, 'pink'), F('÷ n', 110), F('× (¼ − ¼y)^n', 110)], 830, 11.7, .22, { sp: 16, ...o2 }); put(F('row 2 = 3 + 6y + 9y^2 + 8y^3 + 7y^4', 66, 'pink'), 540, 1040, { at: 12.7, r: 1, ...o2 }); [['the answer: the log of the one sum, for each magnet', 1150], ['no outside pull.  K = J ⁄ kT,  y = q²,  n = 1, 2, 3 …', 1204]].forEach(([s, y]) => put(Fig(s), 540, y, { at: 12.9, mute: 1, ...o2 })); }
      if (t > 13.8) { put(Paper('rw', 1020, 1240, 'white', 18), 540, 780, { at: 13.9, how: 'down', r: .5, boil: 0 }); let y = 262; EV.rows.forEach((row, i) => { const z = [96, 86, 74, 43, 46, 44, 41][i], per = [9, 9, 9, 9, 6, 5, 5][i], at = 14.4 + i * .28, lines = []; for (let k = 0; k < row.length; k += per) lines.push(row.slice(k, k + per).join('  ')); const y0 = y; lines.forEach((s, k) => { put(Printed(s, z, { font: SERIF, weight: 900 }), 490, y, { at: at + k * .06, mute: k > 0, boil: 0 }); y += z * 1.12; }); tick('rt' + i, 980, (y0 + y - z * 1.12) / 2, i < 3 ? 16.9 + i * .3 : 20.4 + (i - 3) * .4, .72); y += 30; }); } }
  } },

{ name: 'test', dur: 22, cap: [[.3, 4.1, 'But does it work? We simulated the\ncube at its hardest temperature.'], [5, 3.4, 'With no rows, the answer\nis far too high.'], [9, 2.9, 'Each new row brings it\ndown towards the truth.'], [12.6, 4.5, 'It always gets there. But halving the\ndoubt can take four times the rows.'], [17.8, 3.4, 'So “exact” means a recipe\nthat never ends.']],
  draw(t) {
    stock('cream'); put(Paper('ts', 1020, 1080, 'white', 18), 540, 800, { at: .3, how: 'up', r: .5, boil: 0 }); put(Fig('Fig. 11   the answer at the critical temperature, row by row'), 540, 330, { at: .8, mute: 1 }); const y0 = 1150, X = n => 138 + n * 116, Yv = v => y0 - v * 1120;
    const gap = EV.partial.map(p => p - EV.simPressure), at = n => n ? 9.1 + (n - 1) * .42 : 5.2;
    gap.forEach((v, n) => { if (t < at(n)) return; const k = out3((t - at(n)) / .4); cue(n ? 'slide' : 'thud', at(n)); Strip(X(n), y0, X(n), lerp(y0, Yv(v), k), 84, ['blue', 'pink', 'yellow', 'green'][n % 4], 'br' + n); if (k > .95) put(Fig(EV.partial[n].toFixed(2)), X(n), Yv(v) - 34, { at: at(n) + .4, mute: 1 }); });
    inkAt('truth', [[80, y0], [1000, y0 + 3]], 13, 1.6, .7, '#a8336b'); put(Clipping('our simulation: ' + EV.simPressure.toFixed(3), 60, { bg: 'pink' }), 700, y0 + 84, { at: 2.5, r: -1.5, sound: 'thud' }); if (t > 5) for (let n = 0; n < 8; n++) put(Fig(n === 0 ? 'no rows' : String(n)), X(n) + (n ? 0 : 8), y0 + (n ? 30 : 34), { at: at(n) + .1, mute: 1, s: n ? 1 : .86 });
    if (t > 13) { inkAt('bound', Array.from({ length: 40 }, (_, i) => { const n = 2.1 + i / 39 * 5.3; return [X(n), Yv(1 / Math.sqrt(n))]; }), 9, 13.2, 1.1, '#5277c9'); put(F('error^2 ≤ 1 ⁄ rows', 74, 'blue'), 690, 432, { at: 14.6, r: -2 }); }
    if (t > 17.7) { put(Clipping('exact', 190, { bg: 'yellow' }), 540, 200, { at: 17.9, r: -3, sound: 'thud' }); put(Hand('…and on, and on', 120), 640, 1408, { at: 19.5, r: -3, sound: 'scratch' }); }
  } },

{ name: 'zoom', dur: 21, cap: [[.3, 4.1, 'And right at that temperature,\nsomething strange happens.'], [5, 2.4, 'Stand back,\nand it looks the same.'], [7.9, 2.6, 'Stand back again.\nStill the same.'], [11.1, 3.7, 'With no natural size,\nthe details stop mattering.'], [15.5, 4.3, 'So every magnet like this one\nfades along the same curve.']],
  draw(t) {
    stock('grey'); const S0 = 40, X0 = 60, Y0 = 250, times = [.4, 5.5, 8.3, 9.9], k = step(t, times), Big = z => sprite(`zoom${z}`, 960, 960, (x, r) => { for (let i = 0; i < 24; i++) for (let j = 0; j < 24; j++) { x.save(); x.translate(j * S0 + 1 + r() * 2, i * S0 + 1 + r() * 2); x.fillStyle = EV.zoom[z][i * 24 + j] === '1' ? COL.pink : COL.blue; trace(x, rectPts(r, 37, 37, 3)); x.fill(); x.restore(); } x.globalCompositeOperation = 'multiply'; x.globalAlpha = .5; x.drawImage(IMG.grain, 0, 0, 960, 960); }, 1.2);
    put(Fig('Fig. 12   one corner of a cube of 7 million magnets'), 540, 176, { at: .5, mute: 1 }); times.forEach((a, i) => { if (i) cue('page', a - .4); });
    if (k >= 0) { const nx = times[k + 1], q = nx && t > nx - .5 ? out3((t - nx + .5) / .5) : 0; if (k === 0) put(Big(0), 540, 730, { at: .4, how: 'down', boil: 0, s: 1 }); else if (q === 0) put(Big(k), 540, 730, { boil: 0 }); if (q > 0) { const s = lerp(1, .5, q); g.save(); g.globalAlpha = q; put(Big(k + 1), 540, 730, { boil: 0 }); g.restore(); put(Big(k), X0 + 480 * s, Y0 + 480 * s, { boil: 0, s }); }
      put(Clipping(['1 × 1', '2 × 2', '4 × 4', '8 × 8'][k], 110, { font: FAT, weight: 400, base: .34 }), 540, 1290, { at: times[k], r: [-2, 2, -2, 2][k], sound: 'thud' }); if (t < 11) put(Fig('magnets in each square, by majority vote'), 540, 1392, { at: 1.4, mute: 1 }); }
    if (t > 11.2 && t < 15.4) put(Cutout('glass', 1.1), 640 + Math.sin((t - 11.2) * 1.4) * 120, 800, { at: 11.3, how: 'right', boil: 0 });
    if (t > 15) { put(fresh('zf', 'stock_book'), 540, 960, { at: 15, how: 'down', boil: 0 }); put(Paper('fd', 1000, 1060, 'white', 18), 540, 760, { at: 15.2, how: 'down', r: -.6, boil: 0 }); put(Fig('Fig. 13   agreement, as the crowd warms'), 420, 300, { at: 15.7, mute: 1 }); const p = plot(3.85, 4.95, 0, .85, 130, 970, 1170, 390), M = T => { const x = 1 - T / CRIT; return x <= 0 ? 0 : x ** .32694109 * (1.6919045 - .34357731 * x ** .50842026 - .42572366 * x); };
      inkAt('fx', [p(3.85, 0), p(4.95, 0)], 5, 15.8, .3); inkAt('fy', [p(3.85, 0), p(3.85, .87)], 5, 15.9, .3); inkAt('fc', Array.from({ length: 160 }, (_, i) => { const T = i < 130 ? CRIT - (CRIT - 3.87) * (1 - i / 129) ** 3 : lerp(CRIT, 4.93, (i - 130) / 29); return p(T, M(T)); }), 13, 16.3, 1.3, '#a8336b');
      EV.fadeT.forEach((T, i) => { const a = 17.7 + i * .06; cue('tick', a, .5); dot(...p(T, EV.fadeM[i]), 'blue', a, 32); }); put(F('power 0.326', 84, 'yellow'), 410, 1050, { at: 18.9, r: -3, sound: 'thud' }); put(Fig('dots: our simulation.  line: Talapov and Blöte, 1996'), 540, 1240, { at: 17.8, mute: 1 }); }
  } },

borrow('stakes', { figs: { 4: 14 } }), borrow('homework'), borrow('syllogism'),
borrow('close', { credits: [['The claim', 850, 0], ['Li, Li, Qi and Sun, arXiv 2612.31314, 18 December 2026', 903, 1], ['Preprint. Not peer reviewed as of 30 December 2026.', 951, 1], ['Made for this film', 1045, 0], ['Simulations, zeros, shadows, knot and seven rows: our own', 1098, 1], ['Critical temperature: Ferrenberg, Xu and Landau, 2018', 1146, 1], ['Magnet curve: Talapov and Blöte, 1996', 1194, 1], ['Shortest knot: proved by Diao, 1993', 1242, 1], ['Narration: a synthetic voice (Piper, “Cori”)', 1290, 1], ['Collage style inspired by Artful Being’s film on Boolean logic', 1375, 1]] }),
];
