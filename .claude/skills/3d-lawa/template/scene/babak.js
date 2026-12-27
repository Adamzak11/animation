// TOPIK. Setiap babak: kamera(u) dan ui(u, Kx). u = saat selepas babak bermula; Kx('CtrlR') = kedudukan kekunci pada skrin.
// Guna di('babak', 'perkataan') supaya gerakan ikut suara. Kalau suara berubah, gerakan ikut sendiri.
import { di, ucap, panjang } from './skrip.js'; import { buka, rapat, sampai, latar, tutup, taip, kira } from './gerak.js';
import { tajuk, tajukNombor, tajukIkon, tetingkap, mesejTaip, serlah, balasan, pil, label, kadUcap, senarai, follow } from './komponen.js';
const TEKS = 'Hai semua';
export const G = {
  cangkuk: {
    kamera(u) { const S = taip(u, TEKS, .3, .17); return { ...buka(u, panjang('cangkuk')), ...S, sudah: kira(u, 2, di('cangkuk', 'semua'), S) }; },
    ui: u => tajuk(u, -.42, ['Contoh', '*3D *lawa'], { y: 258 }) + tetingkap(u, -.3, 'Sembang', mesejTaip(u, TEKS), { y: 620, w: 850 }),
  },
  satu: {
    kamera: u => rapat(u, 'CtrlR', .9, di('satu', '5', 1, true) + .18, { undur: di('satu', 'Beli') - .5, T: panjang('satu') }),
    ui: (u, Kx) => tajukNombor(u, 1, ['Silap cakap?', '*Betulkan *je.']) + label(u, 1.1, di('satu', 'Beli') - .65, Kx('CtrlR'), 'Ctrl kanan', 'Mac: Command kanan') + kadUcap(u, ucap('satu'), { buang: [1, 2, 3, 4], nota: '“3, eh silap” dibuang sendiri' }),
  },
  dua: {
    kamera: u => sampai(u, 'AltR', di('dua', 'Alt') - .1, di('dua', 'taip', 1, true) + .3, { T: panjang('dua') }),
    ui: (u, Kx) => { const a = di('dua', 'Alt'), b = di('dua', 'taip', 1, true) + .3; return tajukNombor(u, 2, ['Tak payah', '*cakap *pun.']) + tetingkap(u, .35, 'Emel', `<div class="kcl" style="margin-bottom:10px">Aina</div>${serlah(u, .9, 'Boleh jumpa hari Khamis?')}${balasan(u, b + .05, 'Boleh, jumpa hari Khamis. Terima kasih.')}`) + label(u, a, a + .9, Kx('AltR'), 'Alt kanan', 'Mac: Option kanan', -240, -62) + pil(u, a + .95, b, 'Alt', 'Setuju, sopan', { taip: a + 1.1, laju: 24 }); },
  },
  simpan: { kamera: u => latar(u, .7, { T: panjang('simpan'), malap: .6 }), ui: u => tajukIkon(u, 'buku', ['*Save dulu!']) + senarai(u, 'Senarai trik', [['Silap cakap, betulkan terus', 'Ctrl'], ['Taip arahan senyap-senyap', 'Alt']]) },
  follow: { kamera: u => tutup(u, 'Kilat', 1.6, panjang('follow')), ui: u => follow(u, { a: 1.6 }) },
};
