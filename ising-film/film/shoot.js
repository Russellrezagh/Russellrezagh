// The rostrum camera. node shoot.js WORKDIR OUTDIR stills t1 t2 …  |  node shoot.js WORKDIR OUTDIR film WORKER WORKERS  |  … cues
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'); const [,, WORK, OUT, mode, ...rest] = process.argv;
const roots = { film: __dirname, fonts: path.join(WORK, 'fonts/node_modules/@fontsource'), cut: path.join(WORK, 'cut') }, type = { '.html':'text/html', '.js':'text/javascript', '.json':'application/json', '.png':'image/png', '.jpg':'image/jpeg', '.woff2':'font/woff2' };
(async () => { fs.mkdirSync(OUT, { recursive: true });
  const srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]).slice(1), [a, ...b] = u.split('/'); const f = a === 'evidence.json' ? path.join(WORK, a) : roots[a] && path.join(roots[a], path.normalize('/' + b.join('/'))); if (!f || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': type[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0, '127.0.0.1');
  await new Promise(r => srv.on('listening', r)); const b = await chromium.launch(), p = await b.newPage(); p.on('pageerror', e => console.log('PAGE', e.message)); p.on('console', m => m.type() === 'error' && console.log('CONSOLE', m.text()));
  await p.goto(`http://127.0.0.1:${srv.address().port}/film/index.html`); await p.evaluate(() => window.ready);
  const save = async (T, f, q) => fs.writeFileSync(f, Buffer.from(await p.evaluate(([T, q]) => window.frame(T, q), [T, q]), 'base64'));
  if (mode === 'stills') for (const t of rest) await save(+t, path.join(OUT, `s${String(t).padStart(6, '0')}.jpg`), .9);
  if (mode === 'cues') { const c = await p.evaluate(() => collectCues()); fs.writeFileSync(path.join(OUT, 'cues.json'), JSON.stringify(c, null, 1)); console.log('total', c.total, 'cues', c.cues.length, JSON.stringify(c.scenes)); }
  if (mode === 'film') { const [w, n] = rest.map(Number), N = Math.round(await p.evaluate(() => TOTAL) * 12), a = Math.floor(N * w / n), z = Math.floor(N * (w + 1) / n), t0 = Date.now(); for (let i = a; i < z; i++) await save(i / 12, path.join(OUT, `f${String(i).padStart(5, '0')}.jpg`), .95); console.log(`worker ${w}: ${z - a} frames in ${((Date.now() - t0) / 1000).toFixed(0)}s`); }
  await b.close(); srv.close(); })();
