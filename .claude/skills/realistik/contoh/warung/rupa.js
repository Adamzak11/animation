// Contoh memasang kit pada enjin sedia ada (kartun-kilat). Dalam scene/filem.js, selepas watak dan set dibina:
//   import { rupa } from './rupa.js';  ...  const R = rupa(P, S, { M, K, B, W });
import { Realistik } from './realistik.js';
export function rupa(P, S, { M, K, B, W }) {
  const R = new Realistik({ tepi: '#ffd9a0', kabus: { kuat: 0 }, cahaya: { arah: [-.95, .8, .62], kuat: 5, lebar: .1, ambien: .92, hemi: .34, silau: 1.1, dedah: 1.1 } });   // dalam bilik: tiada kabus
  R.poles([M, K, B], 'watak');                                                  // watak: halus sahaja, muka dan warna kekal
  const [dinding, bawah, meja, depan] = W.children; R.poles(dinding, 'dinding', { skala: .7, warna: .5 }).poles(bawah, 'kayu', { warna: .3 }); R.lantai(meja, 'kayu', { skala: .8, aras: 0, basah: .30, warna: .55 }).poles(depan, 'kayu');
  R.poles(W.tingkap, 'cat').poles(W.menu, 'kayu').poles(W.teh.children[0], 'cecair').poles(W.teh.children[1], 'plastik', { tembus: .5, warnaTembus: '#ffd9a0' }).poles(W.bank, 'dinding', { skala: 2.2 }).poles(W.peti, 'logam', { logam: .7 }); R.baki(S, 'plastik'); R.tidakPantul(dinding); return R.sambung(P);
}
