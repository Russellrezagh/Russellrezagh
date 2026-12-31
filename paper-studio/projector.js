// THE PROJECTOR. Runs a film: a cut is a running order of scenes, a scene is {name, dur, cap, draw(t), holds?}.
let EV;                                                    // evidence.json: the only source of numbers on screen
let SCENES, TOTAL;                                         // a CUT is a running order of scenes
function useCut(list) { SCENES = list; TOTAL = 0; for (const s of SCENES) { s.holds ||= []; s.t0 = TOTAL; s.len = s.dur + s.holds.reduce((a, h) => a + h[1], 0); TOTAL += s.len; } }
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
