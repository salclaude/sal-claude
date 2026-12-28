// node sprite.mjs <url> <folder> : 3 bahan x 180 sudut, latar hitam (b) & putih (w)
import { createRequire } from 'module'; import fs from 'fs'; const { chromium } = createRequire('/usr/')('playwright');
const [url, out, n = 180] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: 960, height: 1707 } });
p.on('pageerror', e => console.log('ERR', e.message)); await p.goto(url + '&w=960'); await p.waitForFunction('window.ready', null, { timeout: 60000 });
for (let i = 0; i < 3; i++) for (let k = 0; k < +n; k++) for (const w of [0, 1]) { const d = await p.evaluate(([i, a, w]) => sprite(i, a, w, 480), [i, k / n * Math.PI * 2, w]); fs.writeFileSync(`${out}/${i}_${String(k).padStart(3, '0')}_${'bw'[w]}.png`, Buffer.from(d.split(',')[1], 'base64')); }
await b.close();
