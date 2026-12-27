// TOPIK: gerakan setiap babak. G.<id>(t, u): t = saat video, u = saat selepas babak bermula. Mesti fungsi masa tulen (tiada rawak, tiada keadaan).
// Pulangkan {...pandang(...), ada: { M|K|B|teh|qr|fon|bank|semakan|kon|peti|wang: {di, pusing, skala, gaya} }, siang: 0|1, skrin, papan: [baris1, baris2], kilat: 0..1, sambar: true|[x,y,z]}
// Objek yang tiada dalam `ada` disembunyikan. Pustaka gerakan lain (bot, peti besi, telefon kena sambar, bayar tunai): videos/app-bank-offline/scene/filem.js
import { kf, kel, jat, lantun, nafas, rentak, pandang, muk } from './alat.js';
// titik mula peralihan kilat (px pada 1080x1920). Babak yang tiada di sini bermula dengan potongan terus
export const PUSAT = { satu: [700, 1010] };
export const G = {
  // cangkuk: Mamat dekat kamera, telefon bermasalah
  cangkuk(t) { const c = pandang(kf(t, [0, 11.7], [4, 10.9]), 2.2, 0, kf(t, [0, .5], [4, .1])); return { ...c, skrin: { app: 'App Contoh', cop: 'TERGENDALA', kecil: 'Cuba sebentar lagi' }, ada: {
    M: { di: [.38, 0, 0], gaya: { condong: .02 + nafas(t), kepala: [kf(t, [0, .1], [2, .04], [4, .1]), kf(t, [0, -.18], [1, -.05], [3, -.1]), .05 + .03 * Math.sin(t * 1.6)], L: [-.8, .92 + nafas(t), 1.12], R: [1.2, .2, .9], muka: muk('M', t, { kening: [.42, .02], mulut: [-.75, 0, 1], sayu: .3 }) } },
    fon: { di: [-.93, 1.5 + nafas(t), 1.2], pusing: [-.06, .24, .07 + .015 * Math.sin(t * 3)], skala: .86 }, teh: { di: [1.42, 0, 1.5], skala: .95 } } }; },
  // masuk: Kilat jatuh dari atas (cecah meja pada u = .42), meja bergegar, kopiah melompat
  masuk(t, u) { const x = kf(u, [0, 2.9], [.42, 1.05, kel]), y = kf(u, [0, 3.4], [.24, 2.4], [.42, 0, jat]), pk = kf(u, [.42, 0], [.48, .3, kel], [.62, -.12], [.8, .05], [.95, 0]), c = pandang(kf(u, [0, 13.2], [.5, 14.6, kel], [5, 14]), 2.05, 0, kf(u, [0, -.4], [5, .4])), g = .05 * Math.exp(-(u - .42) * 9) * (u > .42) * Math.sin(u * 70), kj = kf(u, [.4, 0], [.48, .16, kel], [.7, 0]); c.sasar[1] += g;
    return { ...c, kilat: u < .42 ? 0 : kf(u, [.42, .28], [.58, 0]), ada: {
      M: { di: [-1, kj, 0], gaya: { condong: nafas(t), picit: -kj * .3, kopiah: kf(u, [.42, 0], [.55, .22, kel], [.75, 0]), kepala: [kf(u, [.4, .05], [.55, -.08]), kf(u, [.3, 0], [.6, .42]), .02], L: [-1.15, .25, .8], R: [1.02, .22, .95], muka: muk('M', t, { besar: kf(u, [.4, 1], [.5, 1.18], [1.2, 1]), lihat: [.09, 0], kening: [.08, .08], mulut: u < 1 ? [0, .7, .8] : [.35, 0, .8] }) } },
      K: { di: [x, y, .9], pusing: [0, 0, kf(u, [0, -.5], [.42, 0])], gaya: { picit: pk + nafas(t, 1), senget: .03 * Math.sin(t * 4), pusing: -.12, L: kf(u, [.7, [-1, .95, .4]], [.95, [-.95, 1.85, .5], lantun], [2.2, [-.95, 1.85, .5]], [2.5, [-.98, 1, .4]]), R: kf(u, [.5, [1, 1, .3]], [.9, [1.1, 2, .3], lantun], [2.3, [1.1, 2, .3]], [2.6, [.98, .9, .4]]), muka: muk('K', t, { gembira: u > 1.4 && u < 2.3, mulut: [.8, 0, 1] }) } },
      teh: { di: [-2.05, 0, 1.55], skala: .85 } } }; },
  // langkah: papan bertulis muncul, Kilat menerangkan. Biarkan ruang atas (y > 3.6) kosong untuk kad
  satu(t, u) { const nn = kf(u, [.5, 0], [1, 1, lantun]); return { ...pandang(kf(u, [0, 13.2], [4.5, 12.4]), 1.82, .02, kf(u, [0, .5], [4.5, -.3])), papan: ['CONTOH', 'PAPAN'], ada: {
    semakan: { di: [-.92, .35, .5], skala: Math.max(.01, nn) * 1.3 }, K: { di: [1.05, 0, .95], gaya: { picit: nafas(t, 1) + .03 * rentak(t), pusing: -.18, senget: .04 * Math.sin(t * 4), L: kf(u, [.1, [-1, 1, .4]], [.4, [-.95, 1.9, .5], lantun], [1.8, [-.95, 1.9, .5]], [2.2, [-1.0, 1.0, .6]]), R: kf(u, [.1, [1, 1, .4]], [.4, [.9, 2.1, .5], lantun], [1.1, [.9, 2.1, .5]], [1.5, [1, .85, .4]]), muka: muk('K', t, { lihat: u > 1.7 ? [-.06, .01] : [0, 0], mulut: [.7, 0, 1] }) } } } }; },
  // follow: siap diguna. Kad profil turun pada u = .5, butang Follow ditekan pada u = 3.5. Panjang elok 6 s
  follow(t, u) { const wv = Math.sin(t * 9), kl = u > 3.5, lo = kl ? Math.abs(Math.sin((u - 3.5) * Math.PI * 2)) * .28 : 0; return { ...pandang(kf(u, [0, 14.6], [6, 14.2]), 2.5, 0, kf(u, [0, -.3], [6, .3])), siang: 1, ada: {
    M: { di: [-1, 0, 0], gaya: { condong: nafas(t), kepala: [-.03, .08, .05 * Math.sin(t * 3.14)], L: [-1.35, 1.95 + .06 * wv, .7], sikuL: [-.35, -.35, .1], R: [1, .25, .95], muka: muk('M', t, { gembira: kl || (u > 1 && u < 2), kening: [0, .08], mulut: [.85, kl ? .6 : 0, 1.1] }) } },
    teh: { di: [.02, 0, 1.6], skala: .8 }, K: { di: [1.05, lo, .9], gaya: { picit: nafas(t, 1) + (kl ? -lo * .15 : .02 * rentak(t)), pusing: -.12, senget: .04 * Math.sin(t * 4), L: [-1, kl ? 2 : 1, .4], R: [1.12, 2 + .1 * wv, .4], muka: muk('K', t, { gembira: kl, mulut: [.85, 0, 1] }) } } } }; },
};
