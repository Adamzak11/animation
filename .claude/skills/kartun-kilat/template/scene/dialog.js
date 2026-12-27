// Enjin dialog: skrip.js -> garis masa suku kata, sari kata dan gerak mulut. Tidak perlu diubah untuk video baharu.
import { TAMAT, SUSUNAN, DIALOG, SUKU } from './skrip.js';
export const BABAK = SUSUNAN.map(([id, t0], i, A) => ({ id, t0, t1: A[i + 1] ? A[i + 1][1] : TAMAT }));
const X = { ai: 2, app: 1, haa: 1, claude: 1, google: 2, chatgpt: 4, tiktok: 2, online: 2, offline: 2, scammer: 2, password: 2, link: 1, update: 2, share: 1, save: 1, like: 1, free: 1, prompt: 1, youtube: 2, whatsapp: 2, ...SUKU };
// suku kata Melayu: satu bagi setiap vokal, kecuali ai/au/oi di hujung kata (pandai = 2, tiada = 3)
export const suku = w => { const k = w.toLowerCase().replace(/[^a-z-]/g, ''); return X[k] || Math.max(1, (k.match(/[aeiou]/g) || []).length - (/(ai|au|oi)$/.test(k) ? 1 : 0)); };
const S = .15, sela = .035, henti = .16; // saat setiap suku kata, antara kata, selepas tanda baca
export const BARIS = DIALOG.map(([s, t, teks]) => { let c = t; const P = teks.split('|').map(p => { const K = p.trim().split(/\s+/).map(w => { const hi = w[0] === '*', a = hi ? w.slice(1) : w, n = suku(a), o = { w: a, hi, t0: c, n, t1: c + n * S }; c = o.t1 + sela + (/[.,!?…]$/.test(a) ? henti : 0); return o; }); return { K, t0: K[0].t0 }; }); P.forEach((p, i) => p.t1 = P[i + 1] ? P[i + 1].t0 : c + .45);
  const jerit = P.every(p => p.K.every(k => k.w === k.w.toUpperCase() && /[A-Z]{2}/.test(k.w))); return { s, t0: t, t1: c, P, jerit }; }); // semua huruf besar = menjerit
BARIS.forEach((b, i) => { const n = BARIS[i + 1], L = b.P[b.P.length - 1], B = BABAK.find(x => b.t0 >= x.t0 && b.t0 < x.t1) || BABAK[BABAK.length - 1]; if (n) L.t1 = Math.min(L.t1, n.t0 - .02); L.t1 = Math.min(L.t1, B.t1 - .12); b.babak = B.id; });
export const cakap = (s, t) => { for (const b of BARIS) if (b.s === s && t >= b.t0 - .02 && t < b.t1) for (const p of b.P) for (const k of p.K) if (t >= k.t0 && t < k.t1) { const u = (t - k.t0) / S % 1; return Math.sin(Math.PI * Math.min(1, u * 1.15)) ** .8; } return 0; };
