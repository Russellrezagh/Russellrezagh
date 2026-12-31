// THE DOMAIN. What there is in a swarm, and what each thing looks like on the table.
//   Worker  a typewriter                      Lead   a typewriter with a bowler hat on
//   Desk    a kraft sheet: finite context     Find   a green slip: something one worker has learnt
//   Route   the way a find may travel:        rooms (pink)  |  recipe (yellow)  |  board (blue)
const ROOMS = 'pink', RECIPE = 'yellow', BOARD = 'blue', PINK = '#a8336b', BLUE = '#3f5fb0', BROWN = '#80602a';
const SAY = EV.script, SEC = EV.voice, FRAME = 1 / FPS, onTwos = t => Math.round(t * FPS) / FPS;

// A scene takes its beats from the narrator: b[i] is when line i starts, e[i] when it ends. rest[i] is a pause for the picture after line i.
function scene(name, o, draw) {
  let t = o.lead ?? .4; const L = SAY[name] || [], b = [], e = [], cap = L.map((x, i) => { const at = t, d = SEC[x], gap = .34 + ((o.rest || {})[i] || 0); b.push(onTwos(at)); e.push(at + d); t += d + gap; return [at, d + (gap < .6 ? gap - .06 : .35), x]; });
  const dur = Math.ceil((o.dur || t + (o.tail ?? .4)) * FPS) / FPS; return { name, dur, cap, b, e, draw: t => draw(t, b, e), fig: (String(draw).match(/Fig\. (\d+)/) || [])[1], again: (words, more = {}) => scene(words, { ...o, ...more }, draw) };
}

// MOVEMENT --------------------------------------------------------------------------------------------------------------
const ease = q => { const p = clamp(q); return p < .5 ? 2 * p * p : 1 - 2 * (1 - p) * (1 - p); };
function along(pts, p) { const L = [0]; for (let i = 1; i < pts.length; i++) L.push(L[i-1] + Math.hypot(pts[i][0] - pts[i-1][0], pts[i][1] - pts[i-1][1])); const d = L.at(-1) * clamp(p); let i = 1; while (i < L.length - 1 && L[i] < d) i++; const u = (d - L[i-1]) / (L[i] - L[i-1] || 1); return [lerp(pts[i-1][0], pts[i][0], u), lerp(pts[i-1][1], pts[i][1], u), Math.atan2(pts[i][1] - pts[i-1][1], pts[i][0] - pts[i-1][0]), L.at(-1)]; }
function ride(spr, pts, at, dur, o = {}) {                   // a slip travels a route. It stays where it lands, unless gone
  cue(o.sound || 'paste', at, o.v || .4); if (NOW < at || (o.gone && NOW > at + dur) || (o.until != null && NOW >= o.until)) return; const [x, y] = along(pts, ease((NOW - at) / dur)), r = rng(`rd${pts[0]}${at.toFixed(2)}`); put(spr, x, y, { r: (r() - .5) * 14, boil: 0 });
}
function dots(pts, at, dur, color = COL.ink, size = 9, gap = 24) { const n = along(pts, 1)[3] / gap | 0, p = (NOW - at) / dur; if (p < 0) return; g.fillStyle = color; const r = rng('dt' + pts); for (let i = 0; i <= n; i++) { const w = r(); if (i / n > p) break; const [x, y] = along(pts, i / n); g.beginPath(); g.ellipse(x, y, size / 2 * (.85 + w * .3), size / 2 * (.8 + w * .25), 0, 0, 7); g.fill(); } }
function arrow(key, pts, at, dur, w = 8, color = COL.ink) { inkAt(key, pts, w, at, dur, color); const [x, y] = pts.at(-1), [a, b] = pts.at(-2), q = Math.atan2(y - b, x - a), h = 16 + w * 2.2; for (const s of [-1, 1]) inkAt(key + s, [[x + Math.cos(q) * w * .6, y + Math.sin(q) * w * .6], [x - Math.cos(q + s * .55) * h, y - Math.sin(q + s * .55) * h]], w, at + dur, .09, color); }
const cross = (key, x, y, z, at, color = PINK, w = 15) => { inkAt(key + 'a', [[x - z, y - z * .8], [x + z, y + z * .8]], w, at, .14, color); inkAt(key + 'b', [[x + z, y - z * .85], [x - z, y + z * .75]], w, at + .16, .14, color); };
const curve = (a, b, bend, n = 14) => Array.from({ length: n + 1 }, (_, i) => { const u = i / n, k = 4 * u * (1 - u) * bend; return [lerp(a[0], b[0], u) - (b[1] - a[1]) / Math.hypot(b[0] - a[0], b[1] - a[1]) * k, lerp(a[1], b[1], u) + (b[0] - a[0]) / Math.hypot(b[0] - a[0], b[1] - a[1]) * k]; });

// PEOPLE AND PAPER ------------------------------------------------------------------------------------------------------
function Worker(x, y, s, o = {}) {                           // o.lead: true, or the moment the hat lands. o.tag: a number on the page. o.busy: typing
  const { lead, tag, busy, tint, ...p } = o, k = busy && NOW > (p.at ?? -9) + .5 ? [0, -5, 2, -3][(Math.floor(CLOCK * 6) + hash(`${x},${y}`)) % 4] * s * 1.6 : 0;
  put(Cutout(tint ? 'typewriter_' + tint : 'typewriter', s), x, y + k, p); const q = { ...p, mute: 1, boil: 0 };
  if (tag) put(Printed(String(tag), 176 * s | 0), x + 36 * s, y - 252 * s + k, q);
  if (lead) put(Cutout('hat', s * .52), x + 36 * s, y - 428 * s + k, lead === true ? q : { ...p, at: lead, how: 'paste', sound: 'thud' });
}
const Slip = (c = 'green', w = 92, h = 66, k = 0) => sprite(`slip:${c}:${w}:${h}:${k}`, w, h, (x, r) => { fillPaper(x, r, rectPts(r, w, h, 5), COL[c], w, h); x.strokeStyle = 'rgba(25,22,23,.72)'; x.lineWidth = Math.max(2.2, h * .05); for (let i = 0; i < 3; i++) { x.beginPath(); x.moveTo(w * .15, h * (.27 + i * .22)); x.lineTo(w * (i < 2 ? .85 - r() * .08 : .5 + r() * .15), h * (.27 + i * .22) + r() * 2); x.stroke(); } }, .8);
const Failed = k => sprite(`failed:${k}`, 196, 134, (x, r) => { fillPaper(x, r, rectPts(r, 196, 134, 7), COL.white, 196, 134); x.strokeStyle = 'rgba(25,22,23,.6)'; x.lineWidth = 4; for (let i = 0; i < 4; i++) { x.beginPath(); x.moveTo(26, 28 + i * 25); x.lineTo(170 - r() * 60, 28 + i * 25 + r() * 3); x.stroke(); } x.strokeStyle = PINK; x.lineWidth = 9; x.lineCap = 'round'; x.beginPath(); x.moveTo(48 + r() * 12, 24 + r() * 8); x.lineTo(146, 108); x.moveTo(150 - r() * 12, 26); x.lineTo(44, 106 + r() * 8); x.stroke(); }, .9);
const Cork = (w, h) => sprite(`cork:${w}:${h}`, w, h, (x, r) => { fillPaper(x, r, [[0, 0], [w, 0], [w, h], [0, h]], COL.kraft, w, h); for (let i = 0; i < w * h / 420; i++) { const a = r() * w, b = r() * h, q = 1 + r() * 3.4; x.fillStyle = r() < .6 ? `rgba(74,48,30,${.16 + r() * .3})` : `rgba(255,238,214,${.14 + r() * .25})`; x.beginPath(); x.ellipse(a, b, q * 1.4, q * .8, r() * 3, 0, 7); x.fill(); } }, .8);
function Board(x, y, s, o = {}) { put(Cork(700 * s | 0, 490 * s | 0), x, y, { ...o, mute: 1, boil: 0 }); put(Cutout('frame', s), x, y, { ...o, sound: 'thud', boil: 0 }); }
const Pin = (x, y, at, s = .1, o = {}) => put(Cutout('pin', s), x + 172 * s, y - 300 * s, { at, sound: 'flip', boil: 0, ...o });
function Pinned(spr, x, y, at, o = {}) { put(spr, x, y, { at, r: (rng(`pn${x},${y}`)() - .5) * 9, boil: 0, ...o }); if (NOW >= at + .1 && !(o.until != null && NOW >= o.until)) Pin(x + 4, y - spr.height / 2 + 44, at + .1, .085, { mute: 1, ...(o.until != null ? { until: o.until } : {}) }); }
const Num = (txt, z, bg, o = {}) => Clipping(txt, z, { font: FAT, weight: 400, base: .34, tall: 1.34, bg, ...o });
function Watch(x, y, s, sec, o = {}) { put(Cutout('stopwatch', s), x, y, { boil: 0, ...o }); if (NOW < (o.at ?? -9) + .2 || (o.until != null && NOW >= o.until)) return; const a = sec / 60 * 6.2832, cx = x - 8 * s, cy = y + 116 * s, h = 175 * s; Ink('hand', [[cx - Math.sin(a) * h * .22, cy + Math.cos(a) * h * .22], [cx + Math.sin(a) * h, cy - Math.cos(a) * h]], 17 * s, 1, PINK); }
const Chip = z => sprite(`chip:${z}`, z, z, (x, r) => { x.fillStyle = COL.ink; const n = 5; for (let i = 0; i < n; i++) { const q = z * (.22 + i * .14); x.fillRect(q - z * .025, 0, z * .05, z); x.fillRect(0, q - z * .025, z, z * .05); } x.save(); x.translate(z * .11, z * .11); fillPaper(x, r, rectPts(r, z * .78, z * .78, 3), COL.green, z * .78, z * .78); x.restore(); x.strokeStyle = 'rgba(25,22,23,.6)'; x.lineWidth = 3; x.strokeRect(z * .33, z * .33, z * .34, z * .34); }, .8);
const Notebook = (w, h) => sprite(`nb:${w}`, w, h, (x, r) => { fillPaper(x, r, rectPts(r, w, h, 6), COL.yellow, w, h); x.strokeStyle = 'rgba(60,80,150,.35)'; x.lineWidth = 2.5; for (let y = h * .2; y < h * .95; y += h * .09) { x.beginPath(); x.moveTo(w * .2, y); x.lineTo(w * .93, y); x.stroke(); } x.strokeStyle = 'rgba(168,51,107,.5)'; x.beginPath(); x.moveTo(w * .24, 4); x.lineTo(w * .24, h - 4); x.stroke(); for (let y = h * .06; y < h * .97; y += h * .075) { x.fillStyle = '#4b4440'; x.beginPath(); x.arc(w * .1, y, w * .024, 0, 7); x.fill(); x.strokeStyle = '#6d6661'; x.lineWidth = w * .024; x.beginPath(); x.arc(w * .03, y, w * .07, -.4, 1.2); x.stroke(); } }, 1.2);
const Window = sprite.bind(null, 'window', 132, 112, (x, r) => { fillPaper(x, r, rectPts(r, 132, 112, 5), COL.white, 132, 112); for (const [a, b] of [[12, 12], [71, 12], [12, 60], [71, 60]]) { x.save(); x.translate(a, b); fillPaper(x, r, rectPts(r, 49, 40, 2), COL.blue, 49, 40); x.restore(); } }, 1);
const Receipt = (h, n) => sprite(`rc:${h}:${n}`, 250, h, (x, r) => { const z = []; for (let i = 0; i <= 10; i++) z.push([i * 25, i % 2 ? 0 : 9]); for (let i = 10; i >= 0; i--) z.push([i * 25, h - (i % 2 ? 0 : 9)]); fillPaper(x, r, z, COL.white, 250, h); x.fillStyle = COL.ink; for (let i = 0, y = 46; y < h - 30; i++, y += 34) { x.fillRect(26, y, 70 + r() * 50, 7); x.fillRect(178 + r() * 12, y, 38, 7); } }, 1);
// Three wide papers, one per route. Everywhere in the film: rooms are pink, the recipe is yellow, the board is blue.
const ROUTES = [['rooms', ROOMS, 'separate rooms'], ['recipe', RECIPE, 'the recipe'], ['board', BOARD, 'the noticeboard']];
const page = (key, stock, at, how = 'right') => put(fresh('pg' + key, 'stock_' + stock), W / 2, H / 2, { at, how, boil: 0, sound: 'page' });

// THE FLOOR PLAN: six closed rooms round a corridor with the lead in it. Used at the start of the story, and at the end.
const ROOM = { 1: [205, 320], 2: [540, 320], 3: [875, 320], 4: [205, 1130], 5: [540, 1130], 6: [875, 1130] }, HUB = [540, 760], DOOR = Object.fromEntries([1, 2, 3, 4, 5, 6].map(i => [i, [ROOM[i][0], i < 4 ? 488 : 962]]));
const inTo = i => [[HUB[0], HUB[1] - (i < 4 ? 40 : -40)], [DOOR[i][0], i < 4 ? 556 : 900], DOOR[i], [DOOR[i][0] + 74, ROOM[i][1] + (i < 4 ? 96 : -96)]];
function plan(at, o = {}) {
  put(Paper('plan', 1030, 1270, ROOMS, 10), 540, 725, at == null ? {} : { at, how: 'up', boil: 0 });
  for (const i of [1, 2, 3, 4, 5, 6]) { const [x, y] = ROOM[i], a = at == null ? {} : { at: at + .35 + i * .07 }; put(Paper('room' + i, 308, 338, 'white', 5), x, y, { boil: 0, ...a }); put(Paper('door' + i, 108, 22, 'kraft', 4), x, DOOR[i][1], { boil: 0, mute: 1, ...a }); if (!o.gone || NOW < o.gone(i)) Worker(x - 6, y + 28, .3, { tag: i, busy: 1, mute: i % 2, ...(at == null ? {} : { at: at + .6 + i * .09 }), ...(o.gone ? { until: o.gone(i) } : {}) }); }
  if (!o.gone || NOW < o.gone(0)) Worker(HUB[0], HUB[1] + 16, .36, { lead: true, ...(at == null ? {} : { at: at + 1.3 }) });
}
// FORTY-FIVE JOBS: n of them passed. One small square of the route's paper for every pass.
function Passes(cx, y, n, bg, at, dur, key) {
  put(Paper('gd' + key, 452, 266, 'kraft', 6), cx, y, { at: at - .35, boil: 0 }); if (NOW < at - .3) return; const done = clamp((NOW - at) / dur) * n;
  for (let i = 0; i < 45; i++) { const x = cx - 192 + (i % 9) * 48, yy = y - 96 + Math.floor(i / 9) * 48; if (i < done) put(Paper('cell' + i % 4 + bg, 41, 41, bg, 5), x, yy, { boil: 0 }); else { g.strokeStyle = 'rgba(25,22,23,.42)'; g.lineWidth = 2; g.strokeRect(x - 17, yy - 17, 34, 34); } }
  cue('shuffle', at, .5); put(Num(String(n), 120, bg), cx + 170, y + 128, { at: at + dur, r: 4, sound: 'thud' });
}
