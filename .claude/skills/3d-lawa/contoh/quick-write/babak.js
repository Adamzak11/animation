// Filem penuh "4 trik Claude ramai tak tahu" (52.5 s) pada enjin 3d-lawa. Menunjukkan setiap komponen.
import { di, ucap, panjang } from './skrip.js'; import { kf } from './alat.js'; import { buka, rapat, sampai, tutup, taip, kira, tahan, K } from './gerak.js';
import { tajuk, tajukNombor, tajukIkon, tetingkap, mesejTaip, gelembung, serlah, balasan, pil, label, kadUcap, ringkas, betulkan, tetapan, barisFakta, nota, senarai, follow } from './komponen.js';
const TEKS = 'Saya lambat sepuluh minit';
export const G = {
  // papan kekunci menaip sendiri; nombor 1-4 menyala bila "empat trik" disebut
  cangkuk: {
    kamera(u) { const S = taip(u, TEKS); return { ...buka(u, 7), ...S, sudah: kira(u, 4, 4.5, S) }; },
    ui: u => tajuk(u, -.42, ['4 trik Claude', '*ramai *tak *tahu'], { y: 258 }) + tetingkap(u, -.3, 'Sembang', mesejTaip(u, TEKS, { hantar: 5.4 }), { y: 620, w: 850 }),
  },
  // rapat pada satu kekunci -> kad suara -> bahagian silap dipotong -> mesej siap
  satu: {
    kamera: u => rapat(u, 'CtrlR', .9, 6.5, { undur: 3.1, T: 9.5 }),
    ui: (u, Kx) => tajukNombor(u, 1, ['Silap cakap?', '*Betulkan *je.']) + label(u, 1.1, 2.95, Kx('CtrlR'), 'Ctrl kanan', 'Mac: Command kanan') + kadUcap(u, ucap('satu'), { buang: [1, 2, 3, 4], nota: '“pukul 3, eh silap” dibuang sendiri' }),
  },
  // tetingkap -> highlight -> kekunci ditekan -> arahan ditaip -> balasan
  dua: {
    kamera: u => sampai(u, 'AltR', 2.95, 6.05),
    ui: (u, Kx) => tajukNombor(u, 2, ['Tak payah', '*cakap *pun.']) + tetingkap(u, .35, 'Emel', `<div class="kcl" style="margin-bottom:10px">Aina</div>${serlah(u, 1.75, 'Boleh jumpa hari Khamis?')}${balasan(u, 6.1, 'Hai Aina, Khamis saya ada hal. Boleh kita jumpa hari Jumaat? Terima kasih.')}`) + label(u, 3.1, 4.2, Kx('AltR'), 'Alt kanan', 'Mac: Option kanan', -240, -62) + pil(u, 4.3, 6.02, 'Alt', 'Tukar ke Jumaat, sopan'),
  },
  // perenggan panjang -> satu ayat, dengan kiraan patah kata
  tiga: {
    kamera(u) { const a = tahan(u, 3.95, 5.2); return { ...K(kf(u, [0, 1.6], [7, 1.92]), 0, kf(u, [0, 15.4], [7, 14.1]), .5, kf(u, [0, -.6], [7, -.2]), 2.6), fokus: [1.5, .4, 1.5], nyala: { AltR: a }, tekan: { AltR: a }, malap: .8 }; },
    ui: u => tajukNombor(u, 3, ['Terlalu panjang?', '*Pendekkan.']) + ringkas(u, { panjang: 'Merujuk kepada perbincangan kita pada mesyuarat yang lepas, saya ingin memaklumkan bahawa pihak kami masih lagi menunggu pengesahan akhir daripada pembekal sebelum sebarang keputusan muktamad dapat dibuat.', pendek: 'Kami masih tunggu pengesahan pembekal sebelum buat keputusan.', serlah: 2.75, tukar: 5.2 }) + pil(u, 3.95, 5.12, 'Alt', 'Pendekkan', { y: 1010, laju: 14 }),
  },
  // ejaan salah -> tetapan -> ejaan betul
  empat: {
    kamera: u => ({ ...K(kf(u, [0, -1.2], [7, -.4]), -.2, kf(u, [0, 15.4], [7, 14.2]), .5, .6, 2.6), malap: .72 }),
    ui: u => tajukNombor(u, 4, ['Nama asyik', '*salah *eja?']) + tetingkap(u, .35, 'Sembang', betulkan(u, ['Follow', 'Mama Kilat', 'MamatKilat', 'di TikTok'], { ralat: 1.7, betulPada: 5.4 })) + tetapan(u, 2.75, { nama: 'Claude · Settings', judul: 'Words to recognize', kecil: 'Quick write', item: 'MamatKilat', lain: ['Syazwani', 'Bukit Kepong'] }) + (u > 2.75 ? nota(u, 3.2, 1112, 'Ilustrasi, rupa sebenar mungkin berbeza') : ''),
  },
  // fakta dengan ikon dan sumber
  privasi: {
    kamera: u => ({ ...K(kf(u, [0, 3.4], [7, 2.7]), -.2, kf(u, [0, 14.6], [7, 15.6]), .48, -.7, 2.7), malap: .68 }),
    ui: u => tajuk(u, .1, ['Privasi *pula?'], { z: 128 }) + tetingkap(u, .3, 'Data anda', barisFakta(u, [{ a: .55, ikon: 'mic', kecil: 'Rakaman suara', besar: 'Tidak disimpan ✓', warna: '#1f9a57', jawab: 1.7 }, { a: 3.05, ikon: 'senarai', kecil: 'Arahan dan dikte yang dikemaskan', besar: 'Masuk senarai. Boleh padam di Settings → Privacy' }]), { y: 470 }) + nota(u, 4.2, 1010, 'Sumber: Pusat Bantuan Claude. Anthropic menyimpan rekod arahan untuk tempoh terhad walaupun senarai dipadam.'),
  },
  simpan: {
    kamera: u => ({ ...K(kf(u, [0, .6], [2.5, .8]), -.2, kf(u, [0, 15], [2.5, 14.6]), .5, .4, 2.7), malap: .6 }),
    ui: u => tajukIkon(u, 'buku', ['*Save dulu!']) + senarai(u, 'Quick Write: 4 trik', [['Silap cakap, betulkan terus', 'Ctrl'], ['Taip arahan senyap-senyap', 'Alt'], ['Highlight, kemudian pendekkan', 'Alt'], ['Ajar nama dan istilah', 'Settings']], 'Hidupkan dahulu: Settings → Desktop app → Dictate anywhere'),
  },
  follow: { kamera: u => tutup(u, 'Kilat', 1.6, panjang('follow')), ui: u => follow(u, { a: 1.6 }) },
};
