// Pembantu untuk babak.js: masa ikut perkataan, kedudukan, animasi muncul
import { DATA } from './masa.js'; import { cl, kf, kel, lantun } from './alat.js'; export { DATA, cl, kf, kel };
const bersih = w => w.toLowerCase().replace(/[^a-z0-9]/g, '');
export const S = Math.sin, B = Object.fromEntries(DATA.BABAK.map(b => [b.id, b])), A = id => DATA.AYAT.filter(a => a.babak === id);
// W('babak', 'perkataan', k) = saat perkataan ke-k mula disebut. J('babak') = saat Mamat mula menjawab (tempat syot dipotong)
export const W = (id, s, k = 1) => { const w = A(id).flatMap(a => a.W).filter(w => bersih(w.w) === s)[k - 1]; if (!w) throw new Error(`babak.js: perkataan "${s}" (ke-${k}) tiada dalam babak "${id}"`); return w.a; };
export const J = id => { const a = A(id).find(a => a.s === 'M'); return a ? a.W[0].a - .1 : B[id].t1; };
// Mamat di MX, sotong di (CX, CZ) saiz SZ, prop di (PX, PY) atas kepala sotong
export const MX = -1.72, CX = 1.18, CZ = .7, SZ = .8, PX = 1.08, PY = 3.72;
export const nk = (t, a, d = .42) => lantun((t - a) / d) * (t >= a ? 1 : 0), lp = (a, b, u) => a + (b - a) * u;   // nk: 0 -> 1 dengan lantunan, mula pada a
