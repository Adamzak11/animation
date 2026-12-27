// Alat gerak untuk babak.js. Semua babak ialah fungsi masa tulen: masa yang sama mesti beri gambar yang sama (render boleh disambung dan dipecah).
import { cakap } from './dialog.js';
const jp = (a, b, u) => Array.isArray(a) ? a.map((v, i) => jp(v, b[i], u)) : a + (b - a) * u;
export const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lc = u => u * u * (3 - 2 * u), kel = u => 1 - (1 - u) ** 3, jat = u => u * u; // lc licin, kel laju dahulu, jat jatuh (graviti)
export const lantun = u => { u = cl(u); return u === 1 ? 1 : 1 - Math.exp(-6.5 * u) * Math.cos(u * 13); };
// kf(t, [masa, nilai, gerak?], ...)  nilai boleh nombor atau [x,y,z]; gerak ialah cara sampai ke kunci itu (lalai lc)
export const kf = (t, ...K) => { if (t <= K[0][0]) return K[0][1]; for (let i = 1; i < K.length; i++) if (t < K[i][0]) return jp(K[i - 1][1], K[i][1], (K[i][2] || lc)((t - K[i - 1][0]) / (K[i][0] - K[i - 1][0]))); return K[K.length - 1][1]; };
const KL = [1.7]; for (const L = [1.6, 2.6, 2.9, 2.6, 1.7, 3.2, 1.9, 2.5, 2.9, 3.3, 4.7, 2.8, 3.5, 2.3]; KL[KL.length - 1] < 200;) KL.push(KL[KL.length - 1] + L[(KL.length - 1) % 14]);
const kelip = (t, s) => { for (const b of KL) { const d = Math.abs(t - b - s); if (d < .09) return d / .09; } return 1; };
export const nafas = (t, s = 0) => .012 * Math.sin(t * Math.PI + s), rentak = t => Math.exp(-((t % .5) / .5) * 5); // rentak = denyut setiap ketukan 120 BPM
// kamera: jarak, tinggi sasaran, x sasaran, anjakan sisi, anjakan atas
export const pandang = (d, y, x = 0, dx = 0, dy = .25) => ({ kam: [x + dx, y + dy, d], sasar: [x, y, 0] });
// muka watak 'M' atau 'K' dengan kelip mata dan mulut ikut celoteh
export const muk = (s, t, o) => { const c = cakap(s, t), [a, , l] = o.mulut || [.5, 0, 1]; return { ...o, mata: (o.mata ?? 1) * (o.gembira ? 1 : kelip(t, s === 'M' ? 0 : .8)), mulut: [c > .05 ? Math.max(a, -.1) : a, Math.max(c * .85, o.mulut?.[1] || 0), l ?? 1] }; };
