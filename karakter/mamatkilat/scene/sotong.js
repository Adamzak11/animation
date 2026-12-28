// "Sotong" Claude: maskot blok oren Claude Code. Kadar ikut sprite dalam program itu sendiri (U = satu piksel):
//   badan 12x8, mata 1x2 pada x ±3.5, tangan 2x2 di bawah garis mata, empat kaki 1x2 pada x ±4.5 dan ±2.5
import { THREE, liat, jasad } from './liat.js'; import { keping } from './blok.js'; import { RoundedBoxGeometry } from '/node_modules/three/examples/jsm/geometries/RoundedBoxGeometry.js';
export const U = .245, WARNA = '#d77757';
export const CAHAYA = { value: 1 };   // kekuatan nyala badan, dikongsi semua bahan sotong
const badan = liat('#c26143', { rim: 0, emas: .05, warnaEmas: [1, 1.2, 2], bintik: .006, sp: .55, mat: { roughness: .42, clearcoat: .35, clearcoatRoughness: .35 } }), hitam = liat('#020102', { rim: 0, emas: 0, bintik: 0, sp: .05, mat: { roughness: .8 } });
// badan menyala: atas cerah bawah pekat, tepi berpijar (ikut sudut pandang), dan sedikit cahaya dari dalam
const lama = badan.onBeforeCompile; badan.onBeforeCompile = s => { lama(s); s.uniforms.uNy = CAHAYA; s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uNy;').replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\ndiffuseColor.rgb*=mix(vec3(.66,.56,.55),vec3(1.12,1.14,1.12),smoothstep(-1.15,1.05,vO.y));')
  .replace('#include <opaque_fragment>', 'float tp=1.-clamp(dot(normalize(vViewPosition),normal),0.,1.); outgoingLight+=uNy*(vec3(.085,.022,.008)+vec3(1.,.30,.085)*(.55*pow(tp,1.7)+1.1*pow(tp,5.)));\n#include <opaque_fragment>'); }; badan.customProgramCacheKey = () => 'sotong-nyala';
// blok berbucu bulat (jejari r). Normal dilengkungkan sedikit (k) supaya muka rata pun ada peralihan terang ke gelap
const blok = (s, r, k = .3) => { const g = new RoundedBoxGeometry(s[0] * 2, s[1] * 2, s[2] * 2, 10, r), P = g.attributes.position, N = g.attributes.normal, v = new THREE.Vector3(); for (let i = 0; i < P.count; i++) { v.set(N.getX(i) + k * P.getX(i) / s[0], N.getY(i) + k * P.getY(i) / s[1], N.getZ(i) + k * P.getZ(i) / s[2]).normalize(); N.setXYZ(i, v.x, v.y, v.z); } return g; }, V = (x, y) => [x * U, y * U], t = .02;
// bentuk mata, dalam piksel, untuk mata sebelah kiri dia (x positif = keluar). Mata sebelah lagi dicermin
const MATA = { petak: [V(-.5, -1), V(.5, -1), V(.5, 1), V(-.5, 1)], besar: [V(-.75, -1.3), V(.75, -1.3), V(.75, 1.3), V(-.75, 1.3)], senang: [V(-1.35, -.62), V(-.92, -.98), V(0, -.02), V(.92, -.98), V(1.35, -.62), V(0, .82)], pejam: [V(-.95, -.2), V(.95, -.2), V(.95, .2), V(-.95, .2)],
  geram: [V(-.8, -.9), V(.7, -.9), V(.7, .95), V(-.8, .1)], sedih: [V(-.7, -.9), V(.8, -.9), V(.8, .1), V(-.7, .95)], picing: [V(1.05, .62), V(.7, 1), V(-.95, 0), V(.7, -1), V(1.05, -.62), V(.02, 0)] };
export class Sotong extends THREE.Group {
  constructor() {
    super(); const G = (ibu, x = 0, y = 0, z = 0) => { const g = new THREE.Group(); g.position.set(x, y, z); ibu.add(g); return g; };
    this.akar = G(this); this.b = G(this.akar, 0, 2 * U, 0); this.b.add(Object.assign(jasad(blok([6 * U, 4 * U, 3.7 * U], .32), badan))); this.b.children[0].position.y = 4 * U;
    this.mk = G(this.b, 0, 5 * U, 3.7 * U); this.mata = [1, -1].map(s => { const g = G(this.mk, s * 3.5 * U, 0, 0); g.scale.x = s; g.isi = G(g); for (const [n, Q] of Object.entries(MATA)) { const m = jasad(keping(s > 0 ? Q : Q, t, .006), hitam.clone()); m.material.onBeforeCompile = hitam.onBeforeCompile; m.material.customProgramCacheKey = hitam.customProgramCacheKey; m.material.side = THREE.DoubleSide; m.castShadow = false; m.name = n; g.isi.add(m); } return g; });
    this.tangan = [1, -1].map(s => { const g = G(this.b, s * 6 * U, 3 * U, .3 * U); g.s = s; g.isi = G(g); const m = jasad(blok([1.15 * U, U, 1.15 * U], .13), badan); m.position.x = s * .85 * U; g.isi.add(m); return g; });
    this.kaki = [[-4.5, 2.35], [4.5, 2.35], [-2.5, -2.2], [2.5, -2.2]].map(([x, z]) => { const g = G(this.akar, x * U, 2 * U, z * U), m = jasad(blok([.58 * U, 1.15 * U, .58 * U], .085), badan); m.position.y = -.85 * U; g.add(m); return g; });
  }
  // cahaya keluar: halo di belakang badan (menghadap kamera) dan lampu oren yang menerangi benda di sekeliling
  nyalakan() { const h = this.halo = new THREE.Mesh(new THREE.PlaneGeometry(9, 8), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { k: CAHAYA, b: { value: new THREE.Vector2(1.4, .95) } }, vertexShader: 'varying vec2 p; void main(){p=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying vec2 p; uniform float k; uniform vec2 b; void main(){ vec2 q=abs(p)-b+.4; float d=max(length(max(q,0.))+min(max(q.x,q.y),0.)-.4,0.); float f=(.17*exp(-d*3.6)+.036*exp(-d*1.3))*smoothstep(4.5,2.5,abs(p.x))*smoothstep(4.,2.2,abs(p.y)); gl_FragColor=vec4(vec3(1.,.29,.07)*f*k,1.); }' })); h.renderOrder = 5; h.position.y = 4 * U; this.b.add(h);
    const w = new THREE.Quaternion(); h.onBeforeRender = (R, S, cam) => { this.b.getWorldQuaternion(w); h.quaternion.copy(w.invert()).multiply(cam.quaternion); h.updateMatrixWorld(); h.modelViewMatrix.multiplyMatrices(cam.matrixWorldInverse, h.matrixWorld); }; this.lampu = new THREE.PointLight('#ff6a2a', 9, 7, 2); this.lampu.position.y = 4 * U; this.b.add(this.lampu); return this; }
  // di, pusing, lompat, tubuh [x,y,z] condong, picit (+ kemek, - tinggi), mata nama | [N, K], kelip 0-1 (1 pejam), pandang [x,y] -1..1, K/N { a sudut angkat (0 mendatar, 1.57 tegak), d ke depan, p panjang }, kaki [4] ayun, saiz
  set({ di = [0, 0, 0], pusing = 0, lompat = 0, tubuh = [0, 0, 0], picit = 0, mata = 'petak', kelip = 0, pandang = [0, 0], K = {}, N = {}, kaki = [0, 0, 0, 0], saiz = 1, cahaya = 1 }) {
    CAHAYA.value = cahaya; if (this.halo) { this.lampu.intensity = 9 * cahaya; const c = Math.abs(Math.cos(pusing)), s = Math.abs(Math.sin(pusing)); this.halo.material.uniforms.b.value.set((c * 6 + s * 3.7) * U, 4 * U); }
    this.position.set(di[0], di[1] + lompat, di[2]); this.rotation.y = pusing; this.scale.setScalar(saiz); this.akar.scale.set(1 + picit * .55, 1 - picit, 1 + picit * .55); this.b.rotation.set(...tubuh);
    const M = Array.isArray(mata) ? mata : [mata, mata]; this.mk.position.set(pandang[0] * 1.1 * U, 5 * U + pandang[1] * .8 * U, 3.7 * U);
    this.mata.forEach((g, i) => { const n = M[i ? 0 : 1]; g.isi.children.forEach(m => m.visible = m.name === n); g.isi.scale.y = n === 'petak' || n === 'besar' || n === 'geram' || n === 'sedih' ? Math.max(.12, 1 - kelip) : 1; });
    [K, N].forEach((o, i) => { const g = this.tangan[i], { a = 0, d = 0, p = 1 } = o; g.rotation.set(0, -g.s * d, 0); g.isi.rotation.z = g.s * a; g.isi.position.x = g.s * Math.abs(Math.sin(a)) * .75 * U; g.isi.scale.x = p; });
    this.kaki.forEach((g, i) => { const v = kaki[i] || 0; g.rotation.x = v; g.position.y = 2 * U + Math.max(0, Array.isArray(kaki[4]) ? kaki[4][i] : 0); });
  }
}
