// Kamera dan kekunci. u = saat selepas babak bermula.
import { kf, cl, kel } from './alat.js'; import { PETAK } from './kekunci.js';
const kunci = n => PETAK[n] || (() => { throw new Error(`kekunci "${n}" tiada. Pilihan: ${Object.keys(PETAK).join(' ')}`); })();
// kamera: titik sasaran x, z, jarak d, condong a (rad), anjakan sisi sx, tinggi sasaran (lebih rendah = papan kekunci naik dalam bingkai)
export const K = (x, z, d, a, sx, atas) => ({ kam: [x + sx, .4 + d * Math.sin(a), z + d * Math.cos(a)], sasar: [x, .4 + atas, z] });
// kekunci ditekan dari a hingga b
export const tahan = (u, a, b) => kf(u, [a, 0], [a + .16, 1]) * kf(u, [b, 1], [b + .2, 0]);
// menaip sendiri: huruf besar, satu huruf setiap `sela` saat. pulang { nyala, tekan }
export const taip = (u, teks, mula = .3, sela = .17) => { const N = {}, D = {}; [...teks.toUpperCase()].forEach((c, i) => { const d = u - mula - i * sela, k = c === ' ' ? 'Space' : c; kunci(k); if (d > -.05 && d < .5) { D[k] = Math.max(D[k] || 0, d < 0 ? 0 : d < .09 ? d / .09 : cl(1 - (d - .09) / .16)); if (c !== ' ') N[k] = Math.max(N[k] || 0, d < 0 ? 0 : cl(1 - (d - .06) / .4)); } }); return { nyala: N, tekan: D }; };
// kekunci nombor 1..n menyala satu demi satu; pulang bilangan yang sudah menyala (untuk `sudah`)
export const kira = (u, n, mula, S, sela = .17) => { let k = 0; for (let j = 1; j <= n; j++) { const a = mula + j * sela, v = kf(u, [a, 0], [a + .08, 1]); if (v > 0) { S.nyala[j] = v; S.tekan[j] = v * kf(u, [a + .12, 1], [a + .35, 0]); } if (u > a) k = j; } return k; };
// --- lima syot siap ---
// jauh, papan kekunci di separuh bawah: pembukaan
export const buka = (u, T = 7) => ({ ...K(kf(u, [0, -3.6], [T, -2.9]), kf(u, [0, -1.2], [T, -1.8]), kf(u, [0, 14], [T, 15.8]), .52, kf(u, [0, 1.5], [T, .6]), 1.9), fokus: [-3, .4, .3], g: .55 });
// turun rapat pada satu kekunci (sampai 1.2 s), kemudian undur supaya ada ruang untuk kad pada saat `undur`
export const rapat = (u, n, a, b, { undur = 3.1, T = 9.5 } = {}) => { const { x, z } = kunci(n), v = tahan(u, a, b); return { ...K(kf(u, [0, x - 1.375], [1.2, x - .225, kel], [undur, x - .295], [undur + 1.1, x - .675], [T, x - .855]), kf(u, [0, z - 1.4], [1.2, z - .4, kel], [T, z - .3]), kf(u, [0, 13], [1.2, 9.6, kel], [undur, 9.2], [undur + 1.1, 12], [T, 13]), .6, -.9, kf(u, [0, -.1], [undur, -.62], [undur + 1.1, -.42], [T, -.4])), fokus: [x - .075, .4, z - .3], nyala: { [n]: v }, tekan: { [n]: v }, g: .3 }; };
// tetingkap dahulu, kamera sampai pada kekunci tepat bila ia ditekan (saat a)
export const sampai = (u, n, a, b, { T = 8.5 } = {}) => { const { x, z } = kunci(n), v = tahan(u, a, b), p = Math.max(.3, a - .15), q = p + .6; return { ...K(kf(u, [0, x - 1.225], [p, x - .625], [q, x - .075], [q + .7, x - .025], [Math.max(T, q + .8), x - .245]), kf(u, [0, z - 1.8], [p, z - 1], [q, z - .3]), kf(u, [0, 14.5], [p, 13], [q, 11.2], [Math.max(T, q + .1), 12.9]), .6, kf(u, [0, .9], [T, .38]), kf(u, [0, .2], [q, -.38], [Math.max(T, q + .1), -.3])), fokus: [x - .025, .4, z - .3], nyala: { [n]: v }, tekan: { [n]: v }, g: .35 }; };
// latar gelap di belakang tetingkap besar. x = bahagian papan kekunci yang nampak (-6 kiri .. 6 kanan), masuk = kamera mendekat, selain itu menjauh
export const latar = (u, x = 1, { T = 7, malap = .72, masuk = true, tekan: n, a = 0, b = 0 } = {}) => { const v = n ? tahan(u, a, b) : 0; return { ...K(kf(u, [0, x - .3], [T, x + .3]), -.2, kf(u, [0, masuk ? 15.4 : 14.4], [T, masuk ? 14.2 : 15.4]), .5, kf(u, [0, -.4], [T, .1]), 2.6), malap, nyala: n ? { [n]: v } : {}, tekan: n ? { [n]: v } : {} }; };
// penutup: kekunci (biasanya Kilat) ditekan bersama butang Follow pada saat a, dan kekal menyala
export const tutup = (u, n = 'Kilat', a = 1.6, T = 4) => { const { x, z } = kunci(n); return { ...K(kf(u, [0, x - .275], [T, x + .025]), z - .3, kf(u, [0, 12.6], [T, 11.2]), .6, kf(u, [0, .6], [T, .2]), -.42), fokus: [x - .075, .4, z - .3], nyala: { [n]: kf(u, [a, 0], [a + .15, 1]) }, tekan: { [n]: kf(u, [a - .05, 0], [a + .08, 1], [a + .35, 0]) }, g: .3 }; };
