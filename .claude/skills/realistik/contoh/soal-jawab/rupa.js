// soal-jawab: pemapar dibina semasa bingkai pertama. Dalam scene/pentas.js, tukar `P.pasang(s); }` kepada
//   `P.pasang(s); rupa(P, s, { M, M2: C2, T, T2, X }); }` dan tambah `import { rupa } from './rupa.js';` di atas.
// Pentas hitam: ACES penuh menelan bahagian gelap, jadi had filem .45. Pantulan lantai enjin ini sudah ada, jadi tiada lantai().
import { Realistik } from './realistik.js';
export function rupa(P, S, { M, M2, T, T2, X }) { const R = globalThis.R11 || new Realistik({ kabus: { kuat: 0 }, had: { filem: .45 }, cahaya: { ambien: 1.1, hemi: .7, silau: 1.05, dedah: 1.05 } }); R.poles([M, M2], 'watak').poles([T, T2], 'watak', { tepi: 0 }).poles(X, 'plastik'); return R.sambung(P); }
