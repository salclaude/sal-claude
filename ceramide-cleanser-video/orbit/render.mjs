// Guna: node render.mjs <url> <folder_bingkai> <lebar> <mula> <langkah> [masa,masa,...]
import { createRequire } from 'module'; import fs from 'fs'; const { chromium } = createRequire('/usr/')('playwright');
const [url, out, w, s0, st, list] = process.argv.slice(2), W = +w, FPS = 30; fs.mkdirSync(out, { recursive: true });
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: W, height: Math.round(W * 16 / 9) } });
p.on('console', m => m.type() == 'error' && console.log(m.text().slice(0, 900))); p.on('pageerror', e => console.log('ERR', e.message));
await p.goto(`${url}${url.includes('?') ? '&' : '?'}w=${W}`); await p.waitForFunction('window.ready', null, { timeout: 60000 }); const dur = await p.evaluate('DUR');
const fr = list ? list.split(',').map(x => Math.round(x * FPS)) : Array.from({ length: Math.round(dur * FPS) }, (_, i) => i).filter(i => i % +st == +s0);
for (const i of fr) { const f = `${out}/${String(i).padStart(4, '0')}.jpg`; if (fs.existsSync(f)) continue; const t = Date.now(); const d = await p.evaluate(t => { draw(t); return document.querySelector('canvas').toDataURL('image/jpeg', .96); }, i / FPS); fs.writeFileSync(f, Buffer.from(d.split(',')[1], 'base64')); if (list) console.log(i, Date.now() - t, 'ms'); }
await b.close();
