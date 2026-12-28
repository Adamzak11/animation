// "Sotong" Claude: maskot blok oren Claude Code. Kadar ikut sprite dalam program itu sendiri (U = satu piksel):
//   badan 12x8, mata 1x2 pada x ±3.5, tangan 2x2 di bawah garis mata, empat kaki 1x2 pada x ±4.5 dan ±2.5
import { THREE, liat, jasad } from './liat.js'; import { kotakP, cembung, keping } from './blok.js';
export const U = .245, WARNA = '#d77757';
const badan = liat('#c4694b', { rim: .4, emas: .06, warnaEmas: [1, 1.2, 2], bintik: .006, sp: .4, mat: { roughness: .56 } }), hitam = liat('#020102', { rim: 0, emas: 0, bintik: 0, sp: .05, mat: { roughness: .8 } });
const lama = badan.onBeforeCompile; badan.onBeforeCompile = s => { lama(s); s.fragmentShader = s.fragmentShader.replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\ndiffuseColor.rgb*=mix(.8,1.08,smoothstep(-1.1,1.1,vO.y));'); }; badan.customProgramCacheKey = () => 'sotong-badan';
const blok = (s, o = {}) => cembung(kotakP({ s, c: .06, ...o }), .06, 4), V = (x, y) => [x * U, y * U], t = .02;
// bentuk mata, dalam piksel, untuk mata sebelah kiri dia (x positif = keluar). Mata sebelah lagi dicermin
const MATA = { petak: [V(-.5, -1), V(.5, -1), V(.5, 1), V(-.5, 1)], besar: [V(-.75, -1.3), V(.75, -1.3), V(.75, 1.3), V(-.75, 1.3)], senang: [V(-1.35, -.62), V(-.92, -.98), V(0, -.02), V(.92, -.98), V(1.35, -.62), V(0, .82)], pejam: [V(-.95, -.2), V(.95, -.2), V(.95, .2), V(-.95, .2)],
  geram: [V(-.8, -.9), V(.7, -.9), V(.7, .95), V(-.8, .1)], sedih: [V(-.7, -.9), V(.8, -.9), V(.8, .1), V(-.7, .95)], picing: [V(1.05, .62), V(.7, 1), V(-.95, 0), V(.7, -1), V(1.05, -.62), V(.02, 0)] };
export class Sotong extends THREE.Group {
  constructor() {
    super(); const G = (ibu, x = 0, y = 0, z = 0) => { const g = new THREE.Group(); g.position.set(x, y, z); ibu.add(g); return g; };
    this.akar = G(this); this.b = G(this.akar, 0, 2 * U, 0); this.b.add(Object.assign(jasad(blok([6 * U, 4 * U, 3.7 * U]), badan))); this.b.children[0].position.y = 4 * U;
    this.mk = G(this.b, 0, 5 * U, 3.7 * U); this.mata = [1, -1].map(s => { const g = G(this.mk, s * 3.5 * U, 0, 0); g.scale.x = s; g.isi = G(g); for (const [n, Q] of Object.entries(MATA)) { const m = jasad(keping(s > 0 ? Q : Q, t, .006), hitam.clone()); m.material.onBeforeCompile = hitam.onBeforeCompile; m.material.customProgramCacheKey = hitam.customProgramCacheKey; m.material.side = THREE.DoubleSide; m.castShadow = false; m.name = n; g.isi.add(m); } return g; });
    this.tangan = [1, -1].map(s => { const g = G(this.b, s * 6 * U, 3 * U, .3 * U); g.s = s; g.isi = G(g); const m = jasad(blok([1.15 * U, U, 1.15 * U]), badan); m.position.x = s * .85 * U; g.isi.add(m); return g; });
    this.kaki = [[-4.5, 2.35], [4.5, 2.35], [-2.5, -2.2], [2.5, -2.2]].map(([x, z]) => { const g = G(this.akar, x * U, 2 * U, z * U), m = jasad(cembung(kotakP({ s: [.55 * U, 1.15 * U, .55 * U] }), .03, 3), badan); m.position.y = -.85 * U; g.add(m); return g; });
  }
  // di, pusing, lompat, tubuh [x,y,z] condong, picit (+ kemek, - tinggi), mata nama | [N, K], kelip 0-1 (1 pejam), pandang [x,y] -1..1, K/N { a sudut angkat (0 mendatar, 1.57 tegak), d ke depan, p panjang }, kaki [4] ayun, saiz
  set({ di = [0, 0, 0], pusing = 0, lompat = 0, tubuh = [0, 0, 0], picit = 0, mata = 'petak', kelip = 0, pandang = [0, 0], K = {}, N = {}, kaki = [0, 0, 0, 0], saiz = 1 }) {
    this.position.set(di[0], di[1] + lompat, di[2]); this.rotation.y = pusing; this.scale.setScalar(saiz); this.akar.scale.set(1 + picit * .55, 1 - picit, 1 + picit * .55); this.b.rotation.set(...tubuh);
    const M = Array.isArray(mata) ? mata : [mata, mata]; this.mk.position.set(pandang[0] * 1.1 * U, 5 * U + pandang[1] * .8 * U, 3.7 * U);
    this.mata.forEach((g, i) => { const n = M[i ? 0 : 1]; g.isi.children.forEach(m => m.visible = m.name === n); g.isi.scale.y = n === 'petak' || n === 'besar' || n === 'geram' || n === 'sedih' ? Math.max(.12, 1 - kelip) : 1; });
    [K, N].forEach((o, i) => { const g = this.tangan[i], { a = 0, d = 0, p = 1 } = o; g.rotation.set(0, -g.s * d, 0); g.isi.rotation.z = g.s * a; g.isi.position.x = g.s * Math.abs(Math.sin(a)) * .75 * U; g.isi.scale.x = p; });
    this.kaki.forEach((g, i) => { const v = kaki[i] || 0; g.rotation.x = v; g.position.y = 2 * U + Math.max(0, Array.isArray(kaki[4]) ? kaki[4][i] : 0); });
  }
}
