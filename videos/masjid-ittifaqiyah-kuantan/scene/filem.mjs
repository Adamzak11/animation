// node scene/filem.mjs <lebar> <folder keluar> <senarai bingkai: a-b[:langkah],...> [kualiti]   (bingkai yang sudah ada dilangkau, jadi boleh disambung)
import { sentak } from './sentak.mjs'; import http from 'http'; import fs from 'fs'; import path from 'path'; import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)(process.env.PW || 'playwright'), root = path.resolve(import.meta.dirname, '..'), [, , w = '270', out = 'renders/f', list = '0-2699:30', q = '.96'] = process.argv;
const T = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json' }, srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(root) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': T[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0);
fs.mkdirSync(out, { recursive: true }); const F = list.split(',').flatMap(s => { const [r, k = 1] = s.split(':'), [a, b = a] = r.split('-').map(Number); return Array.from({ length: Math.floor((b - a) / k) + 1 }, (_, i) => a + i * k); }), nm = i => `${out}/${String(i).padStart(5, '0')}.jpg`;
// Saat 6-8 dalam laluan dipadatkan menjadi 6-7 (lengkung lembut), jadi filem 45 s = 2700 bingkai dan semua selepas itu awal 1 s
const asal = n => { if (n < 360) return n; if (n >= 420) return n + 60; const u = (n - 360) / 60, a = u * u, b = a * u; return 360 * (2 * b - 3 * a + 1) + 480 * (3 * a - 2 * b) + 60 * (b - 2 * a + u) + 60 * (b - a); };
const LL = JSON.parse(fs.readFileSync(path.join(root, 'data/laluan.json'))), baris = x => { const a = Math.floor(x), f = x - a, r = LL.data[a], q = f ? LL.data[a + 1] : r; return Object.fromEntries(LL.kunci.map((k, j) => [k, r[j] + (q[j] - r[j]) * f])); };
let left = F.filter(i => !fs.existsSync(nm(i))), n = 0, t0; const H = Math.round(w * 16 / 9);
while (left.length) { // pelayar dimulakan semula setiap 400 bingkai supaya memori tidak bertambah
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: 400, height: 700 } }); let bad = 0; p.on('console', m => m.type() === 'error' && (bad++, console.log('ERR', m.text().slice(0, 700)))); p.on('pageerror', e => { bad++; console.log('PAGE', e.message.slice(0, 300)); process.exit(1); });
  await p.goto(`http://localhost:${srv.address().port}/scene/index.html?w=${w}&h=${H}`); await p.waitForFunction('window.ready', null, { timeout: 180000 }); t0 ??= Date.now();
  for (const i of left.slice(0, 400)) { const ms = await p.evaluate(a => window.film(...a), [asal(i), sentak(i, baris(asal(i)))]); const d = await p.evaluate(q => window.jpg(q), +q); fs.writeFileSync(nm(i) + '.tmp', Buffer.from(d, 'base64')); fs.renameSync(nm(i) + '.tmp', nm(i)); n++; if (n % 20 === 0 || F.length < 40) console.log(i, ms, 'ms; purata', ((Date.now() - t0) / n / 1000).toFixed(2), 's; siap', n, '/', F.length); if (bad > 3) process.exit(1); }
  await b.close(); left = F.filter(i => !fs.existsSync(nm(i)));
}
srv.close(); console.log('SELESAI');
