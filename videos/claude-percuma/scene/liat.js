// Enjin tanah liat: bentuk SDF bercantum lembut -> jejaring licin, dan pemapar yang mengumpul banyak cahaya untuk bayang lembut.
import * as THREE from 'three';
export { THREE };
const H = Math.hypot, mn = Math.min, mx = Math.max, ab = Math.abs;
// ---------- bentuk ----------
export const bola = (cx, cy, cz, r) => (x, y, z) => H(x - cx, y - cy, z - cz) - r;
export const elips = (cx, cy, cz, a, b, c) => (x, y, z) => { x -= cx; y -= cy; z -= cz; const k0 = H(x / a, y / b, z / c), k1 = H(x / a / a, y / b / b, z / c / c); return k1 < 1e-9 ? -mn(a, b, c) : k0 * (k0 - 1) / k1; };
export const kotak = (cx, cy, cz, hx, hy, hz, r) => (x, y, z) => { const a = ab(x - cx) - hx + r, b = ab(y - cy) - hy + r, c = ab(z - cz) - hz + r; return H(mx(a, 0), mx(b, 0), mx(c, 0)) + mn(mx(a, b, c), 0) - r; };
export const kapsul = (a, b, ra, rb = ra) => { const d = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], L = d[0] ** 2 + d[1] ** 2 + d[2] ** 2; return (x, y, z) => { const px = x - a[0], py = y - a[1], pz = z - a[2], t = mx(0, mn(1, (px * d[0] + py * d[1] + pz * d[2]) / L)); return H(px - d[0] * t, py - d[1] * t, pz - d[2] * t) - (ra + (rb - ra) * t); }; };
export const donat = (cx, cy, cz, R, r) => (x, y, z) => H(H(x - cx, z - cz) - R, y - cy) - r;
// silinder menegak, jejari berubah dari bawah ke atas, bucu bulat
export const tong = (cx, y0, y1, cz, r0, r1, rd) => (x, y, z) => { const t = mx(0, mn(1, (y - y0) / (y1 - y0))), q = H(x - cx, z - cz) - (r0 + (r1 - r0) * t) + rd, h = ab(y - (y0 + y1) / 2) - (y1 - y0) / 2 + rd; return mn(mx(q, h), 0) + H(mx(q, 0), mx(h, 0)) - rd; };
// poligon 2D ditebalkan, tepi bulat
export const poli = (P, hz, r, cz = 0) => (x, y, z) => { let d = 1e9, s = 1; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const [xi, yi] = P[i], [xj, yj] = P[j], ex = xj - xi, ey = yj - yi, wx = x - xi, wy = y - yi, t = mx(0, mn(1, (wx * ex + wy * ey) / (ex * ex + ey * ey))), bx = wx - ex * t, by = wy - ey * t; d = mn(d, bx * bx + by * by); const c1 = y >= yi, c2 = y < yj, c3 = ex * wy > ey * wx; if ((c1 && c2 && c3) || (!c1 && !c2 && !c3)) s = -s; } const q = s * Math.sqrt(d), w = ab(z - cz) - hz; return mn(mx(q, w), 0) + H(mx(q, 0), mx(w, 0)) - r; };
export const cantum = (k, ...F) => (x, y, z) => { let a = F[0](x, y, z); for (let i = 1; i < F.length; i++) { const b = F[i](x, y, z), h = mx(k - ab(a - b), 0) / k; a = mn(a, b) - h * h * k * .25; } return a; };
export const potong = (f, g, k = .04) => (x, y, z) => { const a = f(x, y, z), b = -g(x, y, z), h = mx(k - ab(a - b), 0) / k; return mx(a, b) + h * h * k * .25; };
// ---------- jejaring (surface nets) ----------
export function jala(f, lo, hi, h) {
  const n = [0, 1, 2].map(i => Math.ceil((hi[i] - lo[i]) / h) + 1), [nx, ny, nz] = n, G = new Float32Array(nx * ny * nz), id = (i, j, k) => i + nx * (j + ny * k);
  for (let k = 0; k < nz; k++) for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) G[id(i, j, k)] = f(lo[0] + i * h, lo[1] + j * h, lo[2] + k * h);
  const M = new Int32Array(nx * ny * nz).fill(-1), P = [], I = [], E = []; for (let a = 0; a < 8; a++) for (let b = 1; b < 8; b <<= 1) if (!(a & b)) E.push([a, a | b]);
  for (let k = 0; k < nz - 1; k++) for (let j = 0; j < ny - 1; j++) for (let i = 0; i < nx - 1; i++) {
    const g = []; let m = 0; for (let a = 0; a < 8; a++) { g[a] = G[id(i + (a & 1), j + (a >> 1 & 1), k + (a >> 2))]; if (g[a] < 0) m |= 1 << a; } if (m === 0 || m === 255) continue;
    let x = 0, y = 0, z = 0, c = 0; for (const [a, b] of E) if ((g[a] < 0) !== (g[b] < 0)) { const t = g[a] / (g[a] - g[b]); x += (a & 1) + t * ((b & 1) - (a & 1)); y += (a >> 1 & 1) + t * ((b >> 1 & 1) - (a >> 1 & 1)); z += (a >> 2) + t * ((b >> 2) - (a >> 2)); c++; }
    M[id(i, j, k)] = P.length / 3; P.push(lo[0] + (i + x / c) * h, lo[1] + (j + y / c) * h, lo[2] + (k + z / c) * h);
  }
  const quad = (a, b, c, d, s) => s ? I.push(a, b, c, a, c, d) : I.push(a, c, b, a, d, c);
  for (let k = 1; k < nz - 1; k++) for (let j = 1; j < ny - 1; j++) for (let i = 1; i < nx - 1; i++) { const s = G[id(i, j, k)] < 0;
    if (s !== G[id(i + 1, j, k)] < 0) quad(M[id(i, j - 1, k - 1)], M[id(i, j, k - 1)], M[id(i, j, k)], M[id(i, j - 1, k)], s);
    if (s !== G[id(i, j + 1, k)] < 0) quad(M[id(i - 1, j, k - 1)], M[id(i - 1, j, k)], M[id(i, j, k)], M[id(i, j, k - 1)], s);
    if (s !== G[id(i, j, k + 1)] < 0) quad(M[id(i - 1, j - 1, k)], M[id(i, j - 1, k)], M[id(i, j, k)], M[id(i - 1, j, k)], s); }
  const N = new Float32Array(P.length), e = h * .5; for (let q = 0; q < P.length; q += 3) { let [x, y, z] = [P[q], P[q + 1], P[q + 2]]; for (let r = 0; r < 2; r++) { const d = f(x, y, z), a = f(x + e, y, z) - f(x - e, y, z), b = f(x, y + e, z) - f(x, y - e, z), c = f(x, y, z + e) - f(x, y, z - e), l = H(a, b, c) || 1; if (r) { N[q] = a / l; N[q + 1] = b / l; N[q + 2] = c / l; } else { const m = mx(-h, mn(h, d)); x -= a / l * m; y -= b / l * m; z -= c / l * m; P[q] = x; P[q + 1] = y; P[q + 2] = z; } } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(N, 3)); g.setIndex(I); return g;
}
// ---------- bahan ----------
const CHUNK = (() => { const c = THREE.ShaderChunk.lights_fragment_begin, i = c.indexOf('( NUM_DIR_LIGHTS > 0 )'), j = c.indexOf('RE_Direct( directLight', i); return c.slice(0, j) + 'if(directLight.color.b<directLight.color.r*.2) { vec3 lo=uPs-geometryPosition; lo.y=0.; vec3 lv=directLight.direction*3.6+lo; float at=min(12.96/dot(lv,lv),2.), q=clamp(dot(geometryNormal,normalize(lv)),0.,1.); eA+=directLight.color*mix(vec3(1.,.66,.4),vec3(1.),q)*at*(pow(q,2.1)*1.05+q*.03+pow(q,14.)*.9); } ' + c.slice(j); })();
export const PUSAT = { value: new THREE.Vector3() };   // pusat watak dalam ruang kamera, untuk cahaya emas yang beransur
const RIM = { value: new THREE.Color('#ffd9a0') }; export const rim = RIM;
export function liat(warna, o = {}) {
  const m = new THREE.MeshPhysicalMaterial({ color: warna, roughness: .52, metalness: 0, specularIntensity: o.sp ?? 1, ...o.mat }); const kuat = o.rim ?? .16, bin = o.bintik ?? .035;
  m.onBeforeCompile = s => { s.uniforms.uRim = RIM; s.uniforms.uPs = PUSAT; s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vO;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvO=position;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying vec3 vO; uniform vec3 uRim, uPs; float hs(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));} float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hs(i),hs(i+vec3(1,0,0)),f.x),mix(hs(i+vec3(0,1,0)),hs(i+vec3(1,1,0)),f.x),f.y),mix(mix(hs(i+vec3(0,0,1)),hs(i+vec3(1,0,1)),f.x),mix(hs(i+vec3(0,1,1)),hs(i+vec3(1,1,1)),f.x),f.y),f.z);}`)
      .replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>\nfloat nz=ns(vO*5.)*.65+ns(vO*17.)*.35-.5; diffuseColor.rgb*=1.+nz*${(bin * 2).toFixed(4)}; roughnessFactor=clamp(roughnessFactor+nz*.16,.05,1.);`)
      .replace('#include <lights_fragment_begin>', 'vec3 eA=vec3(0.);\n' + CHUNK).replace('#include <lights_fragment_end>', `#include <lights_fragment_end>\nreflectedLight.directDiffuse+=eA*${(o.emas ?? .22).toFixed(3)}*vec3(${(o.warnaEmas ?? [1, 1, 1]).map(v => v.toFixed(2)).join()});`)
      .replace('#include <opaque_fragment>', `float fr=smoothstep(.72,1.,1.-clamp(dot(normalize(vViewPosition),normal),0.,1.)); fr*=smoothstep(.25,.8,abs(normal.x)+max(normal.y,0.)*.6)*(1.-smoothstep(.1,.5,-normal.y)); outgoingLight+=uRim*(diffuseColor.rgb*.9+.1)*fr*${kuat.toFixed(3)};\n#include <opaque_fragment>`); };
  m.customProgramCacheKey = () => 'liat' + kuat + bin + (o.emas ?? .22) + (o.warnaEmas ?? ''); return m;
}
export const nyala = (warna, k = 1) => new THREE.MeshBasicMaterial({ color: new THREE.Color(warna).multiplyScalar(k), toneMapped: false });
export const jasad = (g, m, bayang = true) => { const o = new THREE.Mesh(g, m); o.castShadow = o.receiveShadow = bayang; return o; };
export function kanvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'), t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return { c, x, t, w, h }; }
// tampal gambar rata pada permukaan yang menghadap +z (muka, logo)
export function tampal(geo, [x0, y0, x1, y1], tex, o = {}) {
  const p = geo.attributes.position, n = geo.attributes.normal, I = geo.index.array, zm = o.nz ?? .12, P = [], N = [], U = [], K = [], M = new Map();
  const ok = i => p.getX(i) > x0 && p.getX(i) < x1 && p.getY(i) > y0 && p.getY(i) < y1 && n.getZ(i) > zm;
  const v = i => { if (!M.has(i)) { M.set(i, P.length / 3); const e = o.naik ?? .006; P.push(p.getX(i) + n.getX(i) * e, p.getY(i) + n.getY(i) * e, p.getZ(i) + n.getZ(i) * e); N.push(n.getX(i), n.getY(i), n.getZ(i)); U.push((p.getX(i) - x0) / (x1 - x0), (p.getY(i) - y0) / (y1 - y0)); } return M.get(i); };
  for (let i = 0; i < I.length; i += 3) if (ok(I[i]) && ok(I[i + 1]) && ok(I[i + 2])) K.push(v(I[i]), v(I[i + 1]), v(I[i + 2]));
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); g.setIndex(K);
  const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ map: tex, transparent: true, roughness: o.rough ?? .38, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 })); m.receiveShadow = true; m.renderOrder = 2; return m;
}
// lengan lembut: tiub melengkung yang dibina semula setiap bingkai
export class Lengan extends THREE.Mesh {
  constructor(mat, r0, r1, n = 18, k = 14) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * k * 3), 3)); g.setAttribute('normal', new THREE.BufferAttribute(new Float32Array(n * k * 3), 3)); const I = []; for (let i = 0; i < n - 1; i++) for (let j = 0; j < k; j++) { const a = i * k + j, b = i * k + (j + 1) % k, c = a + k, d = b + k; I.push(a, b, c, b, d, c); } g.setIndex(I); super(g, mat); Object.assign(this, { r0, r1, n, k }); this.castShadow = this.receiveShadow = true; this.frustumCulled = false; }
  set(a, b, siku) { const m = a.clone().add(b).multiplyScalar(.5).add(siku), P = this.geometry.attributes.position, N = this.geometry.attributes.normal, up = new THREE.Vector3(0, 0, 1); let q = 0;
    for (let i = 0; i < this.n; i++) { const t = i / (this.n - 1), s = 1 - t, c = a.clone().multiplyScalar(s * s).addScaledVector(m, 2 * s * t).addScaledVector(b, t * t), d = m.clone().sub(a).multiplyScalar(2 * s).addScaledVector(b.clone().sub(m), 2 * t).normalize(), u = new THREE.Vector3().crossVectors(up, d).normalize(), w = new THREE.Vector3().crossVectors(d, u), r = this.r0 + (this.r1 - this.r0) * t;
      for (let j = 0; j < this.k; j++) { const th = j / this.k * Math.PI * 2, x = Math.cos(th), y = Math.sin(th), nx = u.x * x + w.x * y, ny = u.y * x + w.y * y, nz = u.z * x + w.z * y; P.setXYZ(q, c.x + nx * r, c.y + ny * r, c.z + nz * r); N.setXYZ(q++, nx, ny, nz); } }
    P.needsUpdate = N.needsUpdate = true; const s = .5; this.tengah = a.clone().multiplyScalar(s * s).addScaledVector(m, 2 * s * s).addScaledVector(b, s * s); this.arah = b.clone().sub(a).normalize(); return this; }
}
// ---------- pemapar ----------
const hal = (i, b) => { let f = 1, r = 0; while (i > 0) { f /= b; r += f * (i % b); i = Math.floor(i / b); } return r; };
export class Pemapar {
  constructor(w, h, kanvasGL) {
    const R = this.R = new THREE.WebGLRenderer({ canvas: kanvasGL, antialias: false, preserveDrawingBuffer: true }); R.setPixelRatio(1); R.setSize(w, h, false); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFShadowMap; R.toneMapping = THREE.NoToneMapping; R.outputColorSpace = THREE.LinearSRGBColorSpace; this.w = w; this.h = h;
    const o = { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter }; this.a = new THREE.WebGLRenderTarget(w, h, { ...o, samples: 0 }); this.b = new THREE.WebGLRenderTarget(w, h, { ...o, type: THREE.FloatType, depthBuffer: false });
    this.cam2 = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); const q = new THREE.PlaneGeometry(2, 2), vs = 'varying vec2 v; void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
    this.mT = new THREE.ShaderMaterial({ uniforms: { t: { value: this.a.texture }, k: { value: 1 } }, vertexShader: vs, fragmentShader: 'varying vec2 v; uniform sampler2D t; uniform float k; void main(){gl_FragColor=vec4(min(texture2D(t,v).rgb,vec3(6.))*k,1.);}', blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendEquation: THREE.AddEquation, depthTest: false, depthWrite: false });
    this.mF = new THREE.ShaderMaterial({ uniforms: { t: { value: this.b.texture }, gl: { value: null }, gm: { value: null }, ex: { value: 1 }, vg: { value: .34 }, px: { value: new THREE.Vector2(1 / w, 1 / h) }, kilat: { value: 0 }, gt: { value: new THREE.Color(1, 1, 1) } }, vertexShader: vs, depthTest: false, depthWrite: false, fragmentShader: `varying vec2 v; uniform sampler2D t,gl,gm; uniform float ex,vg,kilat; uniform vec2 px; uniform vec3 gt;
      vec3 S(vec2 u){return texture2D(t,u).rgb;} void main(){ vec3 c=S(v)+(texture2D(gl,v).rgb*.55+texture2D(gm,v).rgb*.5)*gt; c*=ex; vec2 q=v-.5; c*=1.-vg*smoothstep(.18,.62,dot(q*vec2(.95,.8),q*vec2(.95,.8))*2.6); c=mix(c,vec3(3.,2.9,2.2),kilat);
      float m=max(c.r,max(c.g,c.b)); vec3 s=c*((1.-exp(-1.35*m))/max(m,1e-4)); c=mix(1.-exp(-1.35*c),s,.72); c=mix(c*12.92,1.055*pow(max(c,0.),vec3(1./2.4))-.055,step(.0031308,c)); float n=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453); gl_FragColor=vec4(c+(n-.5)/255.,1.);}` });
    this.g = [0, 1, 2, 3].map(i => new THREE.WebGLRenderTarget(Math.round(w / (i < 2 ? 6 : 18)), Math.round(h / (i < 2 ? 6 : 18)), { ...o, depthBuffer: false })); this.mB = new THREE.ShaderMaterial({ uniforms: { t: { value: null }, d: { value: new THREE.Vector2() }, am: { value: 0 } }, vertexShader: vs, depthTest: false, depthWrite: false, fragmentShader: 'varying vec2 v; uniform sampler2D t; uniform vec2 d; uniform float am; void main(){vec3 s=vec3(0.);float W=0.;for(int i=-7;i<=7;i++){float k=exp(-float(i*i)/18.);vec3 q=min(texture2D(t,v+d*float(i)).rgb,vec3(4.));float L=dot(q,vec3(.3,.59,.11));s+=q*(am>0.?smoothstep(am,am+.7,L):1.)*k;W+=k;}gl_FragColor=vec4(s/W,1.);}' });
    const mk = m => { const s = new THREE.Scene(), o = new THREE.Mesh(q, m); o.frustumCulled = false; s.add(o); return s; }; this.sT = mk(this.mT); this.sF = mk(this.mF); this.sB = mk(this.mB);
    const L = (S, d) => { const l = new THREE.DirectionalLight(0xffffff, 1); l.castShadow = true; l.shadow.mapSize.set(S, S); Object.assign(l.shadow.camera, { left: -d, right: d, top: d, bottom: -d, near: 1, far: 44 }); l.shadow.bias = -.0006; l.shadow.normalBias = .02; return l; };
    this.kunci = L(1536, 7); this.kubah = L(768, 9); this.emas = L(1024, 7); this.belakang = new THREE.DirectionalLight(0xffffff, 1); this.hemi = new THREE.HemisphereLight(0xffffff, 0xffffff, .2);
  }
  pasang(scene) { for (const l of [this.kunci, this.kubah, this.emas, this.belakang]) scene.add(l, l.target); scene.add(this.hemi); }
  // C: {arah,warna,kuat,lebar, langit:[atas,kiri,kanan], ambien, belakang:{arah,warna,kuat}, dedah}
  papar(scene, cam, C, n = 16, fokus = 10, bukaan = .02) {
    const R = this.R, p0 = cam.position.clone(), T = cam.userData.sasar, q0 = cam.quaternion.clone(); R.setRenderTarget(this.b); R.setClearColor(0, 1); R.clear(); const pusat = new THREE.Vector3(...(C.pusat || [T.x, 0, T.z])), r = new THREE.Vector3(1, 0, 0).applyQuaternion(q0), u = new THREE.Vector3(0, 1, 0).applyQuaternion(q0), f = new THREE.Vector3(0, 0, -1).applyQuaternion(q0), F = p0.clone().addScaledVector(f, fokus);
    const ar = new THREE.Vector3(...C.arah).normalize(), s1 = new THREE.Vector3(0, 1, 0).cross(ar).normalize(), s2 = ar.clone().cross(s1), col = new THREE.Color(), A = C.langit.map(c => new THREE.Color(c)); this.mT.uniforms.k.value = 1 / n; this.belakang.position.set(...C.belakang.arah); this.belakang.color.set(C.belakang.warna); this.belakang.intensity = C.belakang.kuat; this.hemi.color.set(C.langit[0]); this.hemi.groundColor.set(C.lantun || '#806040'); this.hemi.intensity = C.hemi ?? .35;
    const SL = globalThis.SELANG; for (const l of [this.kubah, this.emas]) l.shadow.autoUpdate = !SL;
    for (let i = 0; i < n; i++) { const j = i + 1, gk = !SL || i % 2 === 0, ge = !SL || i % 2 === 1 || i === 0; if (SL) { this.kubah.shadow.needsUpdate = gk; this.emas.shadow.needsUpdate = ge; } const a = 2 * Math.PI * hal(j, 2), d = Math.sqrt(hal(j, 3)) * C.lebar; this.kunci.position.copy(ar).addScaledVector(s1, Math.cos(a) * d).addScaledVector(s2, Math.sin(a) * d).normalize().multiplyScalar(20).add(pusat); this.kunci.target.position.copy(pusat); this.kunci.color.set(C.warna); this.kunci.intensity = C.kuat;
      const th = 2 * Math.PI * ((i + .5) / n * 5 % 1 + hal(j, 5) * .2), y = .12 + .88 * ((i + .5) / n), rr = Math.sqrt(1 - y * y), D = new THREE.Vector3(Math.cos(th) * rr, y, Math.abs(Math.sin(th)) * rr * 1.1 - .25 * rr).normalize(); if (gk) this.kubah.position.copy(D).multiplyScalar(20).add(pusat); this.kubah.target.position.copy(pusat); if (gk) { col.copy(A[0]).lerp(D.x < 0 ? A[1] : A[2], Math.min(1, Math.abs(D.x) * 1.2)); this.kubah.color.copy(col); } this.kubah.intensity = C.ambien;
      if (C.emas) { const E = C.emas, q = (SL ? (i + 1 >> 1) % 2 : i % 2) ? 1 : -1, z = hal(j, 3) - .5, y2 = hal(j, 5) - .5; if (ge) this.emas.position.set(E.arah[0] * q, E.arah[1] + y2 * E.lebar, E.arah[2] + z * E.lebar).normalize().multiplyScalar(20).add(pusat); this.emas.target.position.copy(pusat); this.emas.color.set(E.warna); this.emas.intensity = 2 * E.kuat * (q < 0 ? E.kiri ?? 1 : 1); } else this.emas.intensity = 0;
      const la = 2 * Math.PI * hal(j, 7), lr = Math.sqrt(hal(j, 2)) * bukaan; cam.position.copy(p0).addScaledVector(r, Math.cos(la) * lr).addScaledVector(u, Math.sin(la) * lr); cam.lookAt(F); if (cam.userData.guling) cam.rotateZ(cam.userData.guling); cam.setViewOffset(this.w, this.h, hal(j, 2) - .5, hal(j, 3) - .5, this.w, this.h); cam.updateMatrixWorld(); PUSAT.value.copy(pusat).applyMatrix4(cam.matrixWorldInverse);
      R.setRenderTarget(this.a); R.setClearColor(0, 1); R.clear(); R.render(scene, cam); R.setRenderTarget(this.b); R.autoClear = false; R.render(this.sT, this.cam2); R.autoClear = true; }
    cam.position.copy(p0); cam.quaternion.copy(q0); cam.clearViewOffset(); this.mF.uniforms.ex.value = C.dedah ?? 1; this.mF.uniforms.kilat.value = C.kilat ?? 0; if (C.silau) this.mF.uniforms.gt.value.setRGB(...C.silau); const U = this.mB.uniforms, G = this.g, bl = (a, b, x, y, am) => { U.t.value = a.texture; U.d.value.set(x, y); U.am.value = am; R.setRenderTarget(b); R.render(this.sB, this.cam2); }; bl(this.b, G[0], 5 / this.w, 0, 1.15); bl(G[0], G[1], 0, 1 / G[0].height, 0); bl(G[1], G[2], 1 / G[2].width, 0, 0); bl(G[2], G[3], 0, 1 / G[2].height, 0); this.mF.uniforms.gl.value = G[1].texture; this.mF.uniforms.gm.value = G[3].texture; R.setRenderTarget(null); R.render(this.sF, this.cam2);
  }
}
