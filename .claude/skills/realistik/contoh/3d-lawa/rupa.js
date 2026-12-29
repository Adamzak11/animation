// 3d-lawa: dalam scene/filem.js, `rupa(P, S, { KB });` selepas `S.add(...)` yang terakhir, dan import di atas.
// Enjin ini sudah gelap dan sudah ada tekstur kayu: kesannya memang kecil.
import { Realistik } from './realistik.js';
export function rupa(P, S, { KB }) { const R = new Realistik({ kabus: { kuat: 0 }, had: { filem: .4, celah: .6 }, cahaya: { ambien: 1.15, hemi: .8, silau: 1.1, dedah: 1.2 } }); const meja = S.children.find(o => o.isMesh && o.material.isMeshStandardMaterial && o.geometry.parameters?.width === 70); R.poles(KB, 'plastik'); R.lantai(meja, 'kayu', { skala: .4, basah: .1 }); return R.sambung(P); }
