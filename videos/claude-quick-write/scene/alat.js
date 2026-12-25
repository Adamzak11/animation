// Alat gerak untuk babak.js. Semua babak ialah fungsi masa tulen: masa yang sama mesti beri gambar yang sama (render boleh disambung dan dipecah).
const jp = (a, b, u) => Array.isArray(a) ? a.map((v, i) => jp(v, b[i], u)) : a + (b - a) * u;
export const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lc = u => u * u * (3 - 2 * u), kel = u => 1 - (1 - u) ** 3, jat = u => u * u; // lc licin, kel laju dahulu, jat jatuh (graviti)
export const lantun = u => { u = cl(u); return u === 1 ? 1 : 1 - Math.exp(-6.5 * u) * Math.cos(u * 13); };
// kf(t, [masa, nilai, gerak?], ...)  nilai boleh nombor atau [x,y,z]; gerak ialah cara sampai ke kunci itu (lalai lc)
export const kf = (t, ...K) => { if (t <= K[0][0]) return K[0][1]; for (let i = 1; i < K.length; i++) if (t < K[i][0]) return jp(K[i - 1][1], K[i][1], (K[i][2] || lc)((t - K[i - 1][0]) / (K[i][0] - K[i - 1][0]))); return K[K.length - 1][1]; };
export const nafas = (t, s = 0) => .012 * Math.sin(t * Math.PI + s), rentak = t => Math.exp(-((t % .5) / .5) * 5); // rentak = denyut setiap ketukan 120 BPM
// kamera: jarak, tinggi sasaran, x sasaran, anjakan sisi, anjakan atas
export const pandang = (d, y, x = 0, dx = 0, dy = .25) => ({ kam: [x + dx, y + dy, d], sasar: [x, y, 0] });
