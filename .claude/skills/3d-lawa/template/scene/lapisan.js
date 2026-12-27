// Enjin lapisan teks: tetingkap babak + sari kata + nombor langkah di atas + tanda air
import { BABAK } from './skrip.js'; import { G } from './babak.js'; import { kk, sari } from './komponen.js';
const L = BABAK.filter(b => b.langkah), $ = s => document.querySelector(s);
export function lapisan(t, b, s, Kx) { $('#bawah').style.opacity = s.g ?? .8; $('#ui').innerHTML = G[b.id].ui(t - b.t0, Kx) + sari(t); const kini = L.indexOf(b), lepas = s.sudah ?? L.filter(l => l.t1 <= t + 1e-6).length;
  $('#tetap').innerHTML = `<div id="kepala">${L.map((_, j) => kk(j + 1, j === kini ? 'a' : j < lepas ? 's' : '')).join('')}</div><div id="nama">Mamat<b>Kilat</b></div>`; }
