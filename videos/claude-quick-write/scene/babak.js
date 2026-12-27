// Kamera dan kekunci setiap babak. Fungsi masa tulen: (t saat video, u saat selepas babak bermula)
import { kf, cl, kel } from './alat.js'; import { PETAK } from './kekunci.js';
export const TAIP = ['SAYA LAMBAT SEPULUH MINIT', .3, .17];
const taip = (t, L, sela) => { const N = {}, D = {}; [...L].forEach((c, i) => { const d = t - i * sela, k = c === ' ' ? 'Space' : c; if (d > -.05 && d < .5) { D[k] = Math.max(D[k] || 0, d < 0 ? 0 : d < .09 ? d / .09 : cl(1 - (d - .09) / .16)); if (c !== ' ') N[k] = Math.max(N[k] || 0, d < 0 ? 0 : cl(1 - (d - .06) / .4)); } }); return [N, D]; };
const on = (u, a, b) => kf(u, [a, 0], [a + .16, 1]) * kf(u, [b, 1], [b + .2, 0]);
// kamera: titik sasaran (x, z), jarak, condong, anjakan sisi, tinggi sasaran
const K = (x, z, d, a, sx, atas) => ({ kam: [x + sx, .4 + d * Math.sin(a), z + d * Math.cos(a)], sasar: [x, .4 + atas, z] });
export const G = {
  cangkuk(t, u) { const [nyala, tekan] = taip(u - TAIP[1], TAIP[0], TAIP[2]); for (let j = 1; j < 5; j++) { const v = kf(u, [4.5 + j * .17, 0], [4.58 + j * .17, 1]); if (v > 0) { nyala[j] = v; tekan[j] = v * kf(u, [4.62 + j * .17, 1], [4.85 + j * .17, 0]); } } return { ...K(kf(u, [0, -3.6], [7, -2.9]), kf(u, [0, -1.2], [7, -1.8]), kf(u, [0, 14], [7, 15.8]), .52, kf(u, [0, 1.5], [7, .6]), 1.9), fokus: [-3, .4, .3], nyala, tekan, g: .55 }; },
  satu(t, u) { const a = on(u, .9, 6.5); return { ...K(kf(u, [0, 3.9], [1.2, 5.05, kel], [3.1, 4.98], [4.2, 4.6], [9.5, 4.42]), kf(u, [0, .8], [1.2, 1.8, kel], [9.5, 1.9]), kf(u, [0, 13], [1.2, 9.6, kel], [3.1, 9.2], [4.2, 12], [9.5, 13]), .6, -.9, kf(u, [0, -.1], [3.1, -.62], [4.2, -.42], [9.5, -.4])), fokus: [5.2, .4, 1.9], nyala: { CtrlR: a }, tekan: { CtrlR: a }, g: .3 }; },
  dua(t, u) { const a = on(u, 2.95, 6.05); return { ...K(kf(u, [0, .3], [2.8, .9], [3.4, 1.45], [4.1, 1.5], [8.5, 1.28]), kf(u, [0, .4], [2.8, 1.2], [3.4, 1.9], [8.5, 1.9]), kf(u, [0, 14.5], [2.8, 13], [3.4, 11.2], [8.5, 12.9]), .6, kf(u, [0, .9], [8.5, .38]), kf(u, [0, .2], [3.4, -.38], [8.5, -.3])), fokus: [1.5, .4, 1.9], nyala: { AltR: a }, tekan: { AltR: a }, g: .35 }; },
  tiga(t, u) { const a = on(u, 3.95, 5.2); return { ...K(kf(u, [0, 1.6], [7, 1.92]), 0, kf(u, [0, 15.4], [7, 14.1]), .5, kf(u, [0, -.6], [7, -.2]), 2.6), fokus: [1.5, .4, 1.5], nyala: { AltR: a }, tekan: { AltR: a }, malap: .8 }; },
  empat(t, u) { return { ...K(kf(u, [0, -1.2], [7, -.4]), -.2, kf(u, [0, 15.4], [7, 14.2]), .5, .6, 2.6), malap: .72 }; },
  privasi(t, u) { return { ...K(kf(u, [0, 3.4], [7, 2.7]), -.2, kf(u, [0, 14.6], [7, 15.6]), .48, -.7, 2.7), malap: .68 }; },
  simpan(t, u) { return { ...K(kf(u, [0, .6], [2.5, .8]), -.2, kf(u, [0, 15], [2.5, 14.6]), .5, .4, 2.7), malap: .6 }; },
  follow(t, u) { const a = kf(u, [1.6, 0], [1.75, 1]), d = kf(u, [1.55, 0], [1.68, 1], [1.95, 0]); return { ...K(kf(u, [0, 2.5], [4, 2.8]), 1.9, kf(u, [0, 12.6], [4, 11.2]), .6, kf(u, [0, .6], [4, .2]), -.42), fokus: [2.7, .4, 1.9], nyala: { Kilat: a }, tekan: { Kilat: d }, g: .3 }; },
};
