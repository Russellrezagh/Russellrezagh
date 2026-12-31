// DOMAIN: the materials on the cutting table, and the gestures a hand can make with them.
// Paper · Cutout · Clipping · Formula · Ink · Strip · Numeral · Stamp · Caption   /   paste · slide · boil
const W = 1080, H = 1920, FPS = 12;                       // shot "on twos", like stop-motion
const COL = { yellow:'#fcf7cb', green:'#5faa5c', kraft:'#cba98e', pink:'#e394c0', blue:'#93b0ea', white:'#fcfbf7', ink:'#191617' };
const SERIF = '"Frank Ruhl Libre"', FAT = '"Abril Fatface"', SANS = '"Work Sans"', SUB = '"Open Sans"', ITAL = '"Tinos"', HAND = '"Covered By Your Grace"';
let g, IMG = {}, cache = new Map(), cues = null, sceneStart = 0;

const hash = s => { let h = 2166136261; for (const c of String(s)) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; };
const rng = s => { let a = hash(s); return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, p) => a + (b - a) * p, out3 = p => 1 - Math.pow(1 - clamp(p), 3);
const frameOf = (t, at) => Math.floor((t - at) * FPS + 1e-6);

function sprite(key, w, h, paint, shadow = 1) {            // everything physical is painted once, with its own small shadow
  if (cache.has(key)) return cache.get(key);
  const pad = 26, a = new OffscreenCanvas(w + 2 * pad, h + 2 * pad), x = a.getContext('2d'); x.translate(pad, pad); paint(x, rng(key));
  const b = new OffscreenCanvas(a.width, a.height), y = b.getContext('2d');
  if (shadow) { y.shadowColor = 'rgba(46,34,22,.42)'; y.shadowBlur = 7 * shadow; y.shadowOffsetX = 2 * shadow; y.shadowOffsetY = 4 * shadow; }
  y.drawImage(a, 0, 0); cache.set(key, b); return b;
}
const trace = (x, pts) => { x.beginPath(); pts.forEach((p, i) => i ? x.lineTo(...p) : x.moveTo(...p)); x.closePath(); };
function fillPaper(x, r, pts, color, w, h) {
  trace(x, pts); x.save(); x.clip(); x.fillStyle = color; x.fillRect(-30, -30, w + 60, h + 60); x.globalCompositeOperation = 'multiply'; x.globalAlpha = .62;
  const ox = r() * 300 | 0, oy = r() * 300 | 0; for (let i = -30; i < w + 30; i += 724) for (let j = -30; j < h + 30; j += 724) x.drawImage(IMG.grain, ox, oy, 724, 724, i, j, 724, 724);
  x.restore(); x.strokeStyle = 'rgba(255,255,255,.45)'; x.lineWidth = 1.6; trace(x, pts); x.stroke();
}
// scissor-cut shapes: straight snips only, never a true curve
const rectPts = (r, w, h, j) => [[r()*j, r()*j], [w*.5+(r()-.5)*w*.2, r()*j*.6], [w-r()*j, r()*j], [w-r()*j*.7, h*.55], [w-r()*j, h-r()*j], [w*.45, h-r()*j*.6], [r()*j, h-r()*j]];
const ovalPts = (r, w, h, n = 15) => Array.from({ length: n }, (_, i) => { const a = (i + (r()-.5)*.5) / n * 6.2832, q = .97 + r()*.05; return [w/2 + Math.cos(a)*w/2*q, h/2 + Math.sin(a)*h/2*q]; });
const Paper = (key, w, h, color, j = 10) => sprite(`paper:${key}:${w}:${h}:${color}`, w, h, (x, r) => fillPaper(x, r, rectPts(r, w, h, j), COL[color] || color, w, h), 1.5);
const Oval = (key, w, h, color) => sprite(`oval:${key}:${w}:${h}`, w, h, (x, r) => fillPaper(x, r, ovalPts(r, w, h), COL[color], w, h), 1.2);
const Shape = (key, w, h, color, pts) => sprite(`shape:${key}`, w, h, (x, r) => fillPaper(x, r, pts, COL[color], w, h), 1.2);
const Cutout = (name, s = 1) => sprite(`cut:${name}:${s}`, IMG[name].width * s | 0, IMG[name].height * s | 0, x => x.drawImage(IMG[name], 0, 0, IMG[name].width * s | 0, IMG[name].height * s | 0), 1.4);

const meter = new OffscreenCanvas(8, 8).getContext('2d');
const widthOf = (txt, font) => { meter.font = font; return meter.measureText(txt).width; };
function Clipping(txt, size = 90, o = {}) {                // a word cut out of a newspaper
  const font = `${o.style || ''} ${o.weight || 900} ${size}px ${o.font || SERIF}`, w = Math.ceil(widthOf(txt, font) + size * .34), h = Math.ceil(size * (o.tall || 1.16));
  return sprite(`clip:${txt}:${size}:${o.bg || 'white'}:${o.font || ''}:${o.seed || ''}`, w, h, (x, r) => {
    fillPaper(x, r, rectPts(r, w, h, size * .11), COL[o.bg || 'white'], w, h);
    x.filter = 'url(#press)'; x.fillStyle = COL.ink; x.font = font; x.textAlign = 'center'; x.textBaseline = 'alphabetic'; x.fillText(txt, w / 2, h * .5 + size * (o.base || .315)); x.filter = 'none';
  });
}
function Formula(txt, size = 90, o = {}) {                 // a clipping that can carry powers: 'q^4', '(1−y)^n'. Braces group: 'x^{10}'
  const parts = [...txt.matchAll(/\^\{([^}]*)\}|\^(.)|([^^]+)/g)].map(m => m[3] != null ? [m[3], 0] : [m[1] ?? m[2], 1]), font = up => `900 ${up ? size * .58 : size}px ${SERIF}`;
  const ws = parts.map(([s, up]) => widthOf(s, font(up))), w = Math.ceil(ws.reduce((a, b) => a + b, 0) + size * .4), h = Math.ceil(size * 1.22);
  return sprite(`formula:${txt}:${size}:${o.bg || 'white'}`, w, h, (x, r) => { fillPaper(x, r, rectPts(r, w, h, size * .1), COL[o.bg || 'white'], w, h); x.filter = 'url(#press)'; x.fillStyle = COL.ink; let at = size * .2; parts.forEach(([s, up], i) => { x.font = font(up); x.fillText(s, at, h * .5 + size * (up ? -.04 : .33)); at += ws[i]; }); x.filter = 'none'; });
}
function Printed(txt, size, o = {}) {                      // ink straight onto the page: numerals, figure labels, handwriting
  const font = `${o.style || ''} ${o.weight || 400} ${size}px ${o.font || FAT}`, w = Math.ceil(widthOf(txt, font) + size * .3), h = Math.ceil(size * 1.35);
  return sprite(`print:${txt}:${size}:${font}:${o.color || ''}`, w, h, x => {
    x.filter = size > 200 ? 'url(#bleed)' : 'url(#press)'; x.fillStyle = o.color || COL.ink; x.font = font; x.textAlign = 'center'; if (o.track) x.letterSpacing = o.track; x.fillText(txt, w / 2, h * .74); x.filter = 'none';
  }, 0);
}
let FIGS = null;                                           // a cut that borrows a scene may renumber its figures
const Fig = txt => Printed(txt.replace(/^Fig\. (\d+)/, (m, n) => `Fig. ${(FIGS && FIGS[n]) || n}`), 37, { font: ITAL, weight: 700, style: 'italic', track: '-1.2px' });
const Hand = (txt, size = 130) => Printed(txt, size, { font: HAND });
function StampMark(txt, size = 64) {
  const font = `900 ${size}px ${SANS}`, w = Math.ceil(widthOf(txt, font) + size * .8), h = Math.ceil(size * 1.6);
  return sprite(`stampmark:${txt}:${size}`, w, h, x => { x.filter = 'url(#worn)'; x.strokeStyle = x.fillStyle = '#a8336b'; x.lineWidth = size * .1; x.strokeRect(size*.1, size*.1, w - size*.2, h - size*.2); x.font = font; x.textAlign = 'center'; x.fillText(txt, w / 2, h * .5 + size * .36); x.filter = 'none'; }, 0);
}

// GESTURES -------------------------------------------------------------------------------------------------------------
let NOW = 0, CLOCK = 0, HOLDS = [], ENDS = Infinity;                         // NOW: scene time, which can hold for the narrator. CLOCK: film time, so paper keeps breathing
const hush = (at, dur) => cue('hush', at, dur);            // the band holds its breath
const later = at => at + HOLDS.reduce((s, [h, e]) => s + (at > h ? e : 0), 0);
const cue = (kind, at, v = 1) => { if (cues && at < ENDS) cues.push([kind, +(sceneStart + later(at)).toFixed(3), v]); };
function put(spr, x, y, o = {}) {                          // paste | slide a thing into place; it then breathes ("boils") slightly
  const at = o.at ?? -9, how = o.how || 'paste'; if (at > -9 && !o.mute) cue(o.sound || (how === 'paste' ? 'paste' : 'slide'), at, o.v || 1);
  const k = frameOf(NOW, at); if (k < 0 || (o.until != null && NOW >= o.until && !o.exit)) return;
  let s = o.s || 1, r = o.r || 0, dx = 0, dy = 0;
  if (at > -9) {
    if (how === 'paste') { s *= [1.16, 1.05, .985][k] || 1; r += [5, 1.6, -.4][k] || 0; dy += [-16, -4][k] || 0; }
    else { const p = 1 - out3((k + 1) / 6), v = { left: [-1, 0], right: [1, 0], up: [0, -1], down: [0, 1] }[how]; dx = v[0] * p * 1250; dy = v[1] * p * 1700; r += p * 6; }
  }
  if (o.until != null && NOW >= o.until) { const q = (frameOf(NOW, o.until) + 1) / 5; if (q >= 1.3) return; const v = { left: [-1, 0], right: [1, 0], up: [0, -1], down: [0, 1] }[o.exit]; dx += v[0] * q * q * 1300; dy += v[1] * q * q * 1800; r += q * 7; }
  if (o.boil !== 0) { const b = rng(`${x | 0},${y | 0},${spr.width},${Math.floor(CLOCK * 4)}`); dx += (b() - .5) * 1.5; dy += (b() - .5) * 1.5; r += (b() - .5) * .35; }
  g.save(); g.translate(x + dx, y + dy); g.rotate(r * Math.PI / 180); g.scale(s, s); if (o.mul) g.globalCompositeOperation = 'multiply'; if (o.alpha != null) g.globalAlpha = o.alpha; g.drawImage(spr, -spr.width / 2, -spr.height / 2); g.restore();
}
function Ink(key, pts, width = 7, p = 1, color = COL.ink) { // a dry brush line, drawn up to fraction p
  if (p <= 0) return; const r = rng(key + Math.floor(CLOCK * 4)), L = [0]; for (let i = 1; i < pts.length; i++) L.push(L[i-1] + Math.hypot(pts[i][0]-pts[i-1][0], pts[i][1]-pts[i-1][1]));
  const tot = L.at(-1); let i = 1, wob = 0; g.fillStyle = color;
  for (let d = 0; d < tot * clamp(p); d += 2.6) { while (L[i] < d) i++; const u = (d - L[i-1]) / (L[i] - L[i-1] || 1); wob += (r() - .5) * .5; wob *= .93; if (r() < .045) continue;
    const q = width / 2 * (.86 + wob * .5 + r() * .2); g.beginPath(); g.ellipse(lerp(pts[i-1][0], pts[i][0], u) + (r()-.5), lerp(pts[i-1][1], pts[i][1], u) + (r()-.5), Math.max(.8, q), Math.max(.8, q * .85), 0, 0, 7); g.fill(); }
}
const ring = (cx, cy, rx, ry = rx, n = 60, a0 = -2.2) => Array.from({ length: n + 1 }, (_, i) => [cx + Math.cos(a0 + i / n * 6.2832) * rx, cy + Math.sin(a0 + i / n * 6.2832) * ry]);
const inkAt = (key, pts, w, at, dur, color) => { cue('scratch', at, dur); Ink(key, pts, w, (frameOf(NOW, at) + 1) / (dur * FPS), color); };
const tick = (key, x, y, at, s = 1) => inkAt(key, [[x - 34*s, y - 4*s], [x - 8*s, y + 30*s], [x + 52*s, y - 56*s]], 13 * s, at, .25);
function Strip(x0, y0, x1, y1, w, color, key) {            // a straight ribbon of coloured paper
  const L = Math.hypot(x1-x0, y1-y0); if (L < 4) return; g.save(); g.translate(x0, y0); g.rotate(Math.atan2(y1-y0, x1-x0)); g.shadowColor = 'rgba(40,30,20,.35)'; g.shadowBlur = 4; g.shadowOffsetY = 2; g.fillStyle = COL[color]; const r = rng(key); g.beginPath(); g.moveTo(0, -w/2+r()*2); g.lineTo(L, -w/2+r()*2); g.lineTo(L+r()*3, w/2); g.lineTo(0, w/2-r()*2); g.fill(); g.restore();
}
function words(list, y, size, at, gap = .28, o = {}) {      // paste a sentence one clipping at a time
  const fit = z => { const ss = list.map(w => Clipping(w, z, o)), sp = z * .2; return [ss, sp, ss.reduce((a, s) => a + s.width - 52 + sp, -sp)]; };
  let [ss, sp, tot] = fit(size); const max = o.max || 960; if (tot > max) [ss, sp, tot] = fit(size = Math.floor(size * max / tot)); const r = rng(list.join()); let x = (o.cx || W / 2) - tot / 2;
  return ss.map((s, i) => { const w = s.width - 52, cx = x + w / 2, cy = y + (r() - .5) * size * .34; put(s, cx, cy, { ...o, at: at + i * gap, r: (r() - .5) * 9 }); x += w + sp; return [cx, cy, w]; });
}
function Caption(txt) {
  const size = 47, lines = txt.split('\n'); g.font = `500 ${size}px ${SUB}`; const w = Math.max(...lines.map(l => g.measureText(l).width)) + 44, lh = 63, h = lines.length * lh + 16, y = 1545 - h / 2;
  g.fillStyle = 'rgba(56,53,50,.93)'; g.fillRect(W/2 - w/2, y, w, h); g.fillStyle = '#fff'; g.textAlign = 'center'; lines.forEach((l, i) => g.fillText(l, W/2, y + 8 + lh * i + 47));
}
const stock = name => g.drawImage(IMG['stock_' + name], 0, 0, W, H);

// SHORTHANDS ----------------------------------------------------------------------------------------------------------
const fresh = (key, stock) => sprite(key, W + 60, H + 60, x => x.drawImage(IMG[stock], 0, 0, W + 60, H + 60), 2);
const step = (t, times) => times.findLastIndex(a => t >= a);
function line(list, y, at, gap, o = {}) {                   // like words(), but for ready-made pieces: formulae, sums, tiles
  const sp = o.sp ?? 12, ws = list.map(s => s.width - 52), z = Math.min(1, (o.max || 980) / (ws.reduce((a, b) => a + b + sp, -sp))), r = rng('ln' + y + list.length); let x = (o.cx || W / 2) - z * ws.reduce((a, b) => a + b + sp, -sp) / 2;
  return list.map((s, i) => { const w = ws[i] * z, cx = x + w / 2; put(s, cx, y + (r() - .5) * 10, { ...o, s: z, at: at + i * gap, r: (r() - .5) * 5 }); x += w + sp * z; return cx; });
}
const F = (s, z, bg) => Formula(s, z, { bg });
const plot = (x0, x1, y0, y1, X0, X1, Y0, Y1) => (x, y) => [lerp(X0, X1, (x - x0) / (x1 - x0)), lerp(Y0, Y1, (y - y0) / (y1 - y0))];
const dot = (x, y, color, at, s = 26, o = {}) => put(sprite(`dot:${color}:${s}`, s, s, (c, r) => fillPaper(c, r, ovalPts(r, s, s, 9), COL[color], s, s), .7), x, y, { at, mute: 1, boil: 0, ...o });
