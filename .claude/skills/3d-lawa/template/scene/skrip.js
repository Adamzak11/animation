// Enjin masa: membaca masa.js (dijana oleh tools/suara.py daripada data/naskah.json). Jangan tulis masa di sini.
import { DATA } from './masa.js'; import { cl } from './alat.js';
export const { TAMAT, BABAK, AYAT } = DATA; const bab = id => BABAK.find(b => b.id === id) || (() => { throw new Error(`babak "${id}" tiada`); })(), bersih = w => w.toLowerCase().replace(/^[^\p{L}\p{N}]+|[^\p{L}\p{N}]+$/gu, '');
// sari kata: hilang sebelum ayat seterusnya, dan sebelum babak bertukar
export const SARI = AYAT.map((s, i) => ({ ...s, a: s.W[0].a, b: s.W.at(-1).b, off: Math.min(s.W.at(-1).b + .55, (AYAT[i + 1]?.W[0].a ?? 1e9) - .16, bab(s.babak).t1 - .1) })).filter(s => !s.kad);
// di('satu', 'terus') = saat dalam babak apabila perkataan itu disebut. n = kali ke berapa, hujung = bila habis disebut
export const di = (id, kata, n = 1, hujung = false) => { const W = AYAT.filter(s => s.babak === id).flatMap(s => s.W).filter(w => bersih(w.w) === bersih(kata)); if (!W[n - 1]) throw new Error(`babak "${id}": perkataan "${kata}" (kali ${n}) tiada dalam naskah`); return W[n - 1][hujung ? 'b' : 'a'] - bab(id).t0; };
// ayat bertanda "kad" dalam naskah: diucap, tetapi ditulis dalam kad suara dan bukan sari kata
export const ucap = id => { const s = AYAT.find(s => s.babak === id && s.kad); if (!s) throw new Error(`babak "${id}" tiada ayat "kad"`); return s.W.map(w => ({ w: w.w, a: w.a - bab(id).t0, b: w.b - bab(id).t0 })); };
export const panjang = id => bab(id).t1 - bab(id).t0; export { cl };
