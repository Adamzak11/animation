// TOPIK: "4 trik Claude yang ramai tak tahu". Masa ialah anggaran; ditukar ikut suara sebenar selepas suara dijana.
export const TAMAT = 50.5;
export const BABAK = [['cangkuk', 0], ['satu', 6], ['dua', 14.4], ['tiga', 22.6], ['empat', 29.2], ['privasi', 36.6], ['simpan', 44.2], ['follow', 46.5]].map(([id, t0], i, A) => ({ id, t0, t1: A[i + 1] ? A[i + 1][1] : TAMAT }));
// [mula, tamat, teks]  * = kata kunci
export const SARI = [
  [.2, 3.4, '*Quick *Write dalam Claude boleh menaip di hampir semua aplikasi.'], [3.6, 5.8, 'Ini *empat *trik yang ramai tak tahu.'],
  [6.2, 8.5, 'Satu. Tersilap cakap? *Betulkan *terus.'], [12.3, 14.2, 'Claude tulis yang *betul saja.'],
  [14.7, 17, 'Dua. Segan bercakap *depan *orang?'], [17.2, 20.1, 'Tahan *Alt *kanan, kemudian taip arahan.'], [20.4, 22.4, 'Claude siapkan *balasannya.'],
  [22.9, 25.1, 'Tiga. Ada ayat *panjang *berjela?'], [25.3, 29, '*Highlight dahulu, kemudian suruh Claude *pendekkan.'],
  [29.5, 31.8, 'Empat. Nama selalu *salah *eja?'], [32, 36.3, 'Masukkan dalam *Words *to *recognize, supaya Claude kenal.'],
  [36.9, 40, 'Pasal privasi, audio *tidak *disimpan.'], [40.2, 44, 'Arahan pula masuk senarai, dan boleh *dipadam.'],
  [44.4, 45.9, '*Save dulu video ni.'], [46.8, 49.8, 'Follow *MamatKilat untuk trik AI lagi.'] ];
// ayat yang diucap dalam babak 1 (kad suara, bukan sari kata)
export const UCAP = [8.8, 12.1, ['Jumpa', 'pukul', '3,', 'eh', 'silap,', 'pukul', '4.'], [1, 2, 3, 4]];
