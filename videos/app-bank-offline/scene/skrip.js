// Garis masa dan dialog. * = kata kunci kuning, | = potong sari kata. Dipakai oleh filem.js dan tools/masa.mjs (celoteh).
export const TAMAT = 43, BPM = 120;
export const BABAK = [['cangkuk', 0], ['masuk', 4], ['satu', 9.5], ['dua', 14.5], ['tiga', 19.5], ['empat', 25], ['siang', 34], ['follow', 37]].map(([id, t0], i, A) => ({ id, t0, t1: A[i + 1] ? A[i + 1][1] : TAMAT }));
const D = [['M', .9, 'Alamak… | tak boleh bayar | *teh *tarik!'],
  ['K', 4.7, 'Takpe, | meh Kilat *cerita!'], ['M', 6.5, 'Bank kena hack *AI ke?'], ['K', 8.1, 'Bank tak *sahkan pun.'],
  ['K', 9.8, 'Satu. | App Bank Islam | *tergendala. | Bank buat semakan | *keselamatan.'],
  ['K', 14.8, 'Dua. | AI *disalah *guna | cari *lubang sistem. | Jauh lebih *laju!'],
  ['M', 19.7, 'Habis, *duit saya?'], ['K', 21.2, 'Tiga. | Menteri kata, | setakat ni *tiada | *simpanan *dicuri.'],
  ['K', 25.3, 'Empat. | Tapi jaga-jaga | *scammer!'], ['K', 28.7, '*JANGAN *TEKAN!'], ['M', 31.0, '…okey.'],
  ['M', 34.3, 'Bayar *tunai je lah!'], ['K', 35.9, 'Haa, *pandai!'], ['K', 37.4, 'Follow *MamatKilat | untuk info *AI lagi!']];
const X = { ai: 2, tiada: 3, siang: 2, mamatkilat: 4, scammer: 2, 'jaga-jaga': 4, haa: 1, okey: 2, app: 1 }, suku = w => { const k = w.toLowerCase().replace(/[^a-z-]/g, ''); return X[k] || (k.match(/[aeiou]+/g) || ['']).length; };
export const BARIS = D.map(([s, t, teks]) => { let c = t; const P = teks.split('|').map(p => { const K = p.trim().split(/\s+/).map(w => { const hi = w[0] === '*', a = hi ? w.slice(1) : w, n = suku(a), o = { w: a, hi, t0: c, n, t1: c + n * .15 }; c = o.t1 + .035 + (/[.,!?…]$/.test(a) ? .16 : 0); return o; }); return { K, t0: K[0].t0 }; }); P.forEach((p, i) => p.t1 = P[i + 1] ? P[i + 1].t0 : c + .45); return { s, t0: t, t1: c, P }; });
BARIS.forEach((b, i) => { const n = BARIS[i + 1]; const L = b.P[b.P.length - 1]; if (n) L.t1 = Math.min(L.t1, n.t0 - .02); const B = BABAK.find(x => b.t0 >= x.t0 && b.t0 < x.t1); L.t1 = Math.min(L.t1, B.t1 - .12); });
// buka mulut 0..1 bagi watak s pada masa t
export const cakap = (s, t) => { for (const b of BARIS) if (b.s === s && t >= b.t0 - .02 && t < b.t1) for (const p of b.P) for (const k of p.K) if (t >= k.t0 && t < k.t1) { const u = (t - k.t0) / .15 % 1; return Math.sin(Math.PI * Math.min(1, u * 1.15)) ** .8; } return 0; };
