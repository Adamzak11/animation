// "4 trik Claude ramai tak tahu". Masa ikut suara sebenar (data/ayat.json -> tools/suara.py -> kata.js)
import { KATA } from './kata.js';
export const TAMAT = 52.5;
export const BABAK = [['cangkuk', 0], ['satu', 7], ['dua', 16.5], ['tiga', 25], ['empat', 32], ['privasi', 39], ['simpan', 46], ['follow', 48.5]].map(([id, t0], i, A) => ({ id, t0, t1: A[i + 1] ? A[i + 1][1] : TAMAT }));
// sari kata, satu baris satu frasa. * = kata kunci. Bilangan perkataan mesti sama dengan suara. '!' = ayat kad suara babak 1, bukan sari kata
const FRASA = ['*Quick *Write dalam Claude boleh menaip di hampir semua aplikasi.', 'Ini *empat *trik yang ramai tak tahu.', 'Satu. Tersilap cakap? *Betulkan *terus.', '!Jumpa pukul 3, eh silap, pukul 4.', 'Claude tulis yang *betul saja.', 'Dua. Segan bercakap *depan *orang?', 'Tahan *Alt *kanan, kemudian taip arahan.', 'Claude siapkan *balasannya.', 'Tiga. Ada ayat *panjang *berjela?', '*Highlight dahulu, kemudian suruh Claude *pendekkan.', 'Empat. Nama selalu *salah *eja?', 'Masukkan dalam *Words *to *recognize, supaya Claude kenal.', 'Pasal privasi, audio *tidak *disimpan.', 'Arahan pula masuk senarai, dan boleh *dipadam.', '*Save dulu video ni.', 'Follow *MamatKilat untuk trik AI lagi.'];
let i = 0; const S = FRASA.map(f => { const W = f.replace('!', '').split(' ').map(w => ({ w, a: KATA[i][0], b: KATA[i++][1] })); return { ucap: f[0] === '!', W, a: W[0].a, b: W.at(-1).b }; }); if (i !== KATA.length) throw new Error(`sari kata ${i} patah, suara ${KATA.length}`);
export const SARI = S.filter(s => !s.ucap).map(s => ({ ...s, off: Math.min(s.b + .55, (S[S.indexOf(s) + 1]?.a ?? 1e9) - .16, BABAK.find(b => s.a >= b.t0 && s.a < b.t1).t1 - .1) }));
export const UCAP = { ...S.find(s => s.ucap), buang: [1, 2, 3, 4] };
