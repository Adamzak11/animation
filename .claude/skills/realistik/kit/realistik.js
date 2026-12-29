// Kit realistik: 11 lapisan rupa untuk mana-mana adegan Three.js. Bentuk model TIDAK disentuh. Setiap lapisan ada pemberat 0-1 (tahap.*); semua 0 = rupa asal
//   const R = new Realistik({ kabus: {...} }); R.poles(objek, 'kayu', {...}); R.lantai(mesh, 'batu', { basah: .6 }); R.lampu(mesh, {...});
//   enjin sedia ada (Pemapar dalam liat.js): R.sambung(pemapar)        tiada enjin: const S = new Studio(w, h, canvas, R); S.papar(scene, cam, C, n)
import * as THREE from 'three';
export const LAPIS = ['hingar', 'timbul', 'kasar', 'celah', 'bayang', 'tembus', 'pantulan', 'tepi', 'kabus', 'lampu', 'filem'];   // 1-11, ikut susunan pasang
// [corak, skala corak seunit, hingar warna, timbul, ubah kasar, tembus cahaya, tepi, kasar asas (null = kekal), logam (null = kekal)]
const JENIS = { batu: [1, 1, .55, .05, .30, 0, .10, .82, 0], kayu: [2, 1, .50, .022, .22, 0, .18, .68, 0], logam: [3, 1, .16, .004, .34, 0, .55, .36, .85], dinding: [4, 1, .42, .018, .20, 0, .10, .9, 0], kain: [5, 1, .22, .012, .14, .10, .35, .92, 0], daun: [6, 1, .32, .014, .22, 1, .28, .5, 0], kulit: [7, 1, .08, .002, .12, .35, .22, null, null], plastik: [8, 1, .08, .002, .22, 0, .35, .38, 0], seramik: [8, 1, .10, .003, .18, 0, .45, .22, 0], tanahliat: [4, 2, .34, .012, .20, 0, .16, .82, 0], asfalt: [9, 1, .45, .02, .25, 0, .08, .9, 0], cat: [10, 1, .30, .007, .28, 0, .25, .48, 0], cecair: [8, 1, .05, 0, .06, .6, .5, .08, 0], watak: [7, 1, .05, .0006, .08, .10, .14, null, null] };
export const jenis = Object.keys(JENIS);
const VS = 'varying vec3 vRp, vRn, vRw, vRo;', NOIS = `
varying vec3 vRp, vRn, vRw, vRo; uniform float rW[11]; uniform vec4 rP, rQ, rK; uniform vec3 rT, rTp, rKc; uniform vec2 rSz; uniform sampler2D rR; uniform mat4 rM;
float rh(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float rn(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(mix(rh(i),rh(i+vec3(1,0,0)),f.x),mix(rh(i+vec3(0,1,0)),rh(i+vec3(1,1,0)),f.x),f.y),mix(mix(rh(i+vec3(0,0,1)),rh(i+vec3(1,0,1)),f.x),mix(rh(i+vec3(0,1,1)),rh(i+vec3(1,1,1)),f.x),f.y),f.z);}
float rf(vec3 p){return rn(p)*.5+rn(p*2.03+7.1)*.27+rn(p*4.1+3.3)*.15+rn(p*8.3+1.7)*.08;}
vec2 rMuka(vec3 p,vec3 n){vec3 a=abs(n);return a.y>max(a.x,a.z)?p.xz:(a.x>a.z?p.zy:p.xy);}
float rLopak(vec3 w){return smoothstep(.0,.09,rf(vec3(w.xz*.62+1.3,3.7))-(.78-rQ.w*.42));}
// x = tinggi 0-1, y = ubah warna -1..1
vec2 rPola(vec3 p,vec3 n){
#if RJ==1
  vec2 q=rMuka(p,n)*vec2(1.6,3.2);float b=floor(q.y);q.x+=.5*mod(b,2.)+.12*rh(vec3(b,2.,5.));vec2 id=vec2(floor(q.x),b),f=fract(q);f=min(f,1.-f)*vec2(1./1.6,1./3.2);float w=.012*(rn(p*9.)-.5),e=min(f.x,f.y)+w,k=smoothstep(.012,.034,e),r=rh(vec3(id,1.7));float g=rf(p*5.+r*9.);
  return vec2(k*(.62+.16*r+.22*g),mix(-.95,(r-.5)*.9+(g-.5)*1.1,k));
#elif RJ==2
  vec3 q=p.RAH;float px=length(fwidth(p)),w=rf(vec3(q.x*.45,q.yz*1.15)),d=rn(vec3(q.x*.8+3.,q.yz*2.2)),t=.5+.5*sin((q.y+q.z*.7)*30.+w*21.+d*5.),k=clamp(1.5-px*42.,0.,1.),h=mix(.5,rn(vec3(q.x*2.2,q.yz*46.)),k),o=smoothstep(.70,.92,rn(vec3(q.x*5.,q.yz*84.+4.)))*clamp(1.4-px*70.,0.,1.);t=t*t*(3.-2.*t);
  return vec2(.7+.13*t+.16*h-.30*o,(t-.5)*.62+(w-.5)*1.15+(h-.5)*.42-o*.45);
#elif RJ==3
  float a=rf(p*2.2),s=rn(vec3(p.x*3.,p.y*110.,p.z*3.));return vec2(.5+.25*s+.3*a,(a-.5)*1.2-.5*smoothstep(.62,.75,rf(p*3.1+4.)));
#elif RJ==4
  float a=rf(p*1.1+2.),b=rf(p*7.),c=abs(rn(p*2.3+9.)-.5)*2.,r=smoothstep(.0,.03,c+.02*b),t=smoothstep(.45,.75,rn(vec3(p.x*1.4,p.y*.35,p.z*1.4)+5.));return vec2(.5*b+.35*a+.12*r,(a-.5)*1.3+(b-.5)*.5-t*.45);
#elif RJ==5
  vec2 q=rMuka(p,n)*62.;float w=sin(q.x)*sin(q.y)*clamp(1.5-length(fwidth(q))*.8,0.,1.);return vec2(.5+.4*w,(rf(p*3.)-.5)*.8+w*.18);
#elif RJ==6
  vec2 q=rMuka(p,n);float a=rf(p*3.),v=abs(fract((q.x+q.y)*4.5)-.5);return vec2(.6+.3*smoothstep(0.,.14,v)+.2*a,(a-.5)*1.2+smoothstep(.1,0.,v)*.35);
#elif RJ==7
  return vec2(rn(p*60.),(rf(p*2.5)-.5)*1.);
#elif RJ==8
  return vec2(rf(p*20.),(rf(p*1.8)-.5)*1.);
#elif RJ==9
  float a=rn(p*42.),b=rf(p*1.2);return vec2(.3+.7*a*a,(a-.5)*.8+(b-.5)*1.1);
#else
  float a=rf(p*2.4),c=smoothstep(.60,.64,rf(p*3.7+11.));return vec2(.6+.12*rn(p*30.)-.35*c,(a-.5)*.9-.9*c);
#endif
}`;
const kos = new THREE.DataTexture(new Uint8Array(4), 1, 1); kos.needsUpdate = true;
export class Realistik {
  constructor(o = {}) {
    const had = this.had = LAPIS.map(l => o.had?.[l] ?? 1), b = Float32Array.from(had), kb = o.kabus || {};   // had: { filem: .5 } = kekuatan paling tinggi lapisan itu
    for (const l in o.had || {}) if (!LAPIS.includes(l)) throw new Error(`lapisan "${l}" tiada. Pilihan: ${LAPIS.join(' ')}`);
    this.berat = b; this.tahap = Object.defineProperties({}, Object.fromEntries(LAPIS.map((n, i) => [n, { enumerable: true, get: () => b[i], set: v => { b[i] = v; } }])));
    this.U = { rW: { value: b }, rK: { value: new THREE.Vector4(kb.dekat ?? 8, kb.jauh ?? 60, kb.kuat ?? .8, 0) }, rKc: { value: new THREE.Color(kb.warna ?? '#c9b7a4') }, rTp: { value: new THREE.Color(o.tepi ?? '#ffe2b8') }, rR: { value: kos }, rM: { value: new THREE.Matrix4() } };
    globalThis.R11 = this; this.siap = new Map(); this.cermin = []; this.mentol = []; this.lama = []; this.sorok = []; this.cahaya = o.cahaya || {};
  }
  set(n) { LAPIS.forEach((l, i) => { this.berat[i] = typeof n === 'number' ? (i < n ? this.had[i] : 0) : n[l] ?? this.berat[i]; }); return this; }   // set(0) asal, set(5) lima lapisan pertama, set(11) semua, set({ kabus: 0 })
  // objek: Mesh, Group (semua di dalamnya) atau Material. o: { skala, warna, timbul, kasar, tembus, warnaTembus, tepi, asas, logam, arah: 'x'|'y'|'z' (urat kayu), acak: true (setiap papan lain sedikit; benda pegun sahaja) }
  poles(ob, j = 'plastik', o = {}) {
    if (!JENIS[j]) throw new Error(`jenis "${j}" tiada. Pilihan: ${jenis.join(' ')}`);
    if (Array.isArray(ob)) { ob.forEach(x => this.poles(x, j, o)); return this; }
    if (ob.isObject3D) { ob.traverse(x => { if (x.isMesh && x.material) for (const m of [x.material].flat()) this.poles(m, j, o); }); return this; }
    const m = ob; if (!m.isMeshStandardMaterial || this.siap.has(m)) return this;
    const [c, sk, wr, tb, ks, sss, tp, asas, lg] = JENIS[j], bertulis = !!m.map,   /* ada gambar atau tulisan: jangan ganggu */
       r0 = m.roughness, u = { rP: { value: new THREE.Vector4((o.skala ?? 1) * sk, (o.warna ?? wr) * (bertulis ? .2 : 1), bertulis ? 0 : o.timbul ?? tb, (o.kasar ?? ks) * (bertulis ? .4 : 1)) }, rQ: { value: new THREE.Vector4(o.tembus ?? sss, o.tepi ?? tp, o.cermin ? 1 : 0, o.basah ?? 0) }, rT: { value: new THREE.Color(o.warnaTembus ?? (j === 'daun' ? '#c8ff5a' : j === 'cecair' ? '#ffb060' : '#ff9a78')) }, rSz: { value: new THREE.Vector2(o.asas ?? asas ?? r0, o.logam ?? lg ?? m.metalness) } };
    this.siap.set(m, { jenis: j, u }); const dulu = m.onBeforeCompile, kunci = m.customProgramCacheKey(), arah = { x: 'xyz', y: 'yxz', z: 'zxy' }[o.arah ?? 'x'], self = this;
    m.onBeforeCompile = function (s, r) { dulu.call(this, s, r); Object.assign(s.uniforms, self.U, u); const tukar = (k, a, b) => { if (!s[k].includes(a)) throw new Error('kit realistik: ' + a + ' tiada dalam shader'); s[k] = s[k].replace(a, () => b); };
      tukar('vertexShader', '#include <common>', '#include <common>\n' + VS); tukar('vertexShader', '#include <begin_vertex>', '#include <begin_vertex>\nvRp=position; vRn=normal;'); tukar('vertexShader', '#include <project_vertex>', '#include <project_vertex>\n{ vec4 rw=vec4(transformed,1.);\n#ifdef USE_INSTANCING\nrw=instanceMatrix*rw;\n#endif\nvRw=(modelMatrix*rw).xyz; vRo=modelMatrix[3].xyz; }');
      tukar('fragmentShader', '#include <common>', `#include <common>\n#define RJ ${c}\n#define RAH ${arah}${o.acak ? '\n#define RACAK' : ''}\n#ifndef USE_NORMALMAP_OBJECTSPACE\nuniform mat3 normalMatrix;\n#endif\n${NOIS}`);
      tukar('fragmentShader', '#include <color_fragment>', '#include <color_fragment>\nvec3 rp=vRp*rP.x;\n#ifdef RACAK\nfloat rAc=rh(floor(vRo*23.+.5)); rp+=rAc*vec3(17.,9.,13.); diffuseColor.rgb*=1.+(rAc-.5)*.34*rW[0];\n#endif\nvec3 rnn=normalize(vRn); float rJ=length(fwidth(rp)), rPd=clamp(1.25-rJ*9.,0.,1.); vec2 rH=rPola(rp,rnn); float rLp=rQ.w>0.?rLopak(vRw)*rW[2]:0.; diffuseColor.rgb*=max(.12,1.+rH.y*rP.y*rW[0]*mix(.55,1.,rPd)); diffuseColor.rgb*=mix(1.,.5,rLp);');
      tukar('fragmentShader', '#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nfloat rG=rf(rp*1.7+20.)-.5; roughnessFactor=mix(roughnessFactor,clamp(rSz.x+rG*rP.w*2.2-(rH.x-.5)*rP.w*.5,.05,1.),rW[2]); roughnessFactor=mix(roughnessFactor,.045,rLp);');
      tukar('fragmentShader', '#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\nmetalnessFactor=mix(metalnessFactor,rSz.y,rW[2]);');
      tukar('fragmentShader', '#include <normal_fragment_maps>', '#include <normal_fragment_maps>\nif(rW[1]*rP.z>0.){ float re=max(.004,rJ*.6); vec3 rg=(vec3(rPola(rp+vec3(re,0,0),rnn).x,rPola(rp+vec3(0,re,0),rnn).x,rPola(rp+vec3(0,0,re),rnn).x)-rH.x)/re; rg-=rnn*dot(rg,rnn); vec3 rb=normalize(normalMatrix*(rnn-rg*rP.z*rPd)); normal=normalize(mix(normal,rb*(gl_FrontFacing||dot(normal,rb)>0.?1.:-1.),rW[1]*(1.-rLp*.96))); }');
      tukar('fragmentShader', '#include <lights_fragment_end>', `#include <lights_fragment_end>\n#if NUM_DIR_LIGHTS > 0\nif(rQ.x*rW[5]>0.){ vec3 rv=normalize(vViewPosition), ra=vec3(0.); for(int i=0;i<NUM_DIR_LIGHTS;i++){ vec3 rl=directionalLights[i].direction; ra+=directionalLights[i].color*(max(dot(-normal,rl),0.)*.55+pow(max(dot(rv,-rl),0.),3.)*.5+max(.35-abs(dot(normal,rl)),0.)*.35); } reflectedLight.directDiffuse+=ra*RECIPROCAL_PI*diffuseColor.rgb*rT*rQ.x*rW[5]*1.9; }\n#endif`);
      tukar('fragmentShader', '#include <opaque_fragment>', `{ vec3 rv=normalize(vViewPosition); float rf0=1.-clamp(dot(rv,normal),0.,1.);
        if(rQ.z*rW[6]>0.){ vec4 rq=rM*vec4(vRw,1.); vec2 ruv=rq.xy/rq.w+normal.xy*vec2(.012,.004)*(1.-rLp); float rs=mix(.010,.0009,rLp); vec3 rc=vec3(0.); for(int i=0;i<5;i++) rc+=texture2D(rR,ruv+vec2(i==1?rs:(i==2?-rs:0.),i==3?rs*2.:(i==4?-rs*2.:0.))).rgb*.2; float rk=mix(.05,mix(.42,.95,pow(rf0,2.2)),rLp); outgoingLight=mix(outgoingLight,rc,rk*rW[6]*smoothstep(.75,.97,inverseTransformDirection(normal,viewMatrix).y)); }
        outgoingLight+=rTp*(diffuseColor.rgb*.8+.2)*pow(rf0,3.4)*(.3+.7*smoothstep(-.25,.7,normal.y))*rQ.y*rW[7]*(1.-rQ.z);
        float rd=smoothstep(rK.x,rK.y,length(vViewPosition)); outgoingLight=mix(outgoingLight,rKc,(1.-exp(-rd*2.6))*rK.z*rW[8]); }\n#include <opaque_fragment>`); };
    m.customProgramCacheKey = () => kunci + '|R' + c + arah + (o.acak ? 'a' : ''); m.needsUpdate = true; return this;
  }
  baki(scene, j = 'plastik', o = {}) { scene.traverse(x => { if (x.isMesh) for (const m of [x.material].flat()) if (m?.isMeshStandardMaterial && !this.siap.has(m)) this.poles(m, j, o); }); return this; }   // semua yang belum dipoles
  lantai(mesh, j = 'batu', o = {}) { this.poles(mesh, j, { basah: .55, ...o, cermin: true }); this.cermin.push(mesh); this.aras = o.aras ?? new THREE.Vector3().setFromMatrixPosition((mesh.updateWorldMatrix(true, false), mesh.matrixWorld)).y; return this; }   // lantai mendatar pada ketinggian `aras`: lopak dan pantulan
  // objek bercahaya. Pada tahap 0 ia mentol mati berwarna `padam`. Lampu titik dipasang sekali jika jarak > 0
  lampu(mesh, { warna = '#ffc070', kuat = 9, padam = '#d8d0c0', cahaya = 14, jarak = 9 } = {}) { const m = new THREE.MeshBasicMaterial({ toneMapped: false }); mesh.material = m; mesh.castShadow = false; let l = null; if (jarak) { l = new THREE.PointLight(warna, 0, jarak, 1.7); mesh.add(l); } this.mentol.push({ m, l, w: new THREE.Color(warna), p: new THREE.Color(padam), kuat, cahaya }); return this; }
  tidakPantul(...ob) { this.sorok.push(...ob); return this; }
  nyalakan() { const w = this.berat[9]; for (const q of this.mentol) { q.m.color.copy(q.p).multiplyScalar(.75).lerp(q.w.clone().multiplyScalar(q.kuat), w); if (q.l) q.l.intensity = q.cahaya * w; } }
  // rakam pantulan: kamera dicermin pada aras lantai
  rakam(GL, scene, cam) {
    if (!this.cermin.length || !this.berat[6]) return; const s = GL.getDrawingBufferSize(new THREE.Vector2()), w = Math.max(64, s.x >> 1), h = Math.max(64, s.y >> 1); if (!this.rt || this.rt.width !== w || this.rt.height !== h) { this.rt?.dispose(); this.rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter }); }
    const v = this.kc ??= new THREE.PerspectiveCamera(), y = this.aras ?? 0, d = new THREE.Vector3(), u = new THREE.Vector3(0, 1, 0).applyQuaternion(cam.quaternion); cam.getWorldDirection(d); v.position.set(cam.position.x, 2 * y - cam.position.y, cam.position.z); v.up.set(u.x, -u.y, u.z); v.lookAt(v.position.x + d.x, v.position.y - d.y, v.position.z + d.z); v.projectionMatrix.copy(cam.projectionMatrix); v.projectionMatrixInverse.copy(cam.projectionMatrixInverse); v.updateMatrixWorld();
    // kamera cermin melihat gambar terbalik kiri-kanan; matriks di bawah memetakan titik dunia terus ke gambar itu
    this.U.rM.value.set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1).multiply(v.projectionMatrix).multiply(v.matrixWorldInverse); const H = [...this.cermin, ...this.sorok].filter(o => o.visible), rt = GL.getRenderTarget(), cp = GL.clippingPlanes, ac = GL.autoClear, au = GL.shadowMap.autoUpdate; H.forEach(o => { o.visible = false; }); GL.clippingPlanes = [new THREE.Plane(new THREE.Vector3(0, 1, 0), -y - .002)]; GL.autoClear = true; GL.shadowMap.autoUpdate = false; GL.setRenderTarget(this.rt); this.U.rR.value = kos; this.dlm = true; GL.render(scene, v); this.dlm = false; GL.setRenderTarget(rt); GL.clippingPlanes = cp; GL.autoClear = ac; GL.shadowMap.autoUpdate = au; H.forEach(o => { o.visible = true; }); this.U.rR.value = this.rt.texture;
  }
  // sambung kepada Pemapar (liat.js) tanpa mengubah failnya. cahaya: { arah, warna, kuat, lebar, ambien, hemi, dedah, silau } = sasaran pada tahap penuh
  sambung(P) {
    if (P.realistik) return this; P.realistik = this; const asal = P.papar.bind(P), GL = P.R, lukis = GL.render.bind(GL); let perlu = null; const f = P.mF, k = 'gl_FragColor=vec4(c+', q = 'c=mix(c*12.92'; if (!f.fragmentShader.includes(q) || !f.fragmentShader.includes(k)) throw new Error('kit realistik: Pemapar ini tidak dikenali'); f.uniforms.rF = { value: 0 };
    f.fragmentShader = f.fragmentShader.replace('void main(){', () => 'uniform float rF; ' + ACES + ' void main(){ vec3 rA;').replace('float m=max(c.r', () => 'rA=rAces(c*1.12); float m=max(c.r').replace(q, () => 'c=mix(c,rA,rF); ' + q); f.needsUpdate = true;
    GL.render = (s, c) => { if (perlu && s === perlu && !this.dlm) { perlu = null; lukis(s, c); this.rakam(GL, s, c); } lukis(s, c); };
    P.papar = (s, c, C, ...r) => { const L = this.cahaya, w = this.berat, mx = (a, b, t) => a + (b - a) * t, D = { ...C }; this.nyalakan(); if (L.arah) D.arah = C.arah.map((v, i) => mx(v, L.arah[i], w[4])); if (L.warna) D.warna = '#' + new THREE.Color(C.warna).lerp(new THREE.Color(L.warna), w[4]).getHexString(); if (L.kuat) D.kuat = mx(C.kuat, L.kuat, w[4]); if (L.lebar) D.lebar = mx(C.lebar, L.lebar, w[4]); D.ambien = C.ambien * mx(1, L.ambien ?? 1.2, w[3]); D.hemi = (C.hemi ?? .35) * mx(1, L.hemi ?? .3, w[3]); D.silau = (C.silau ?? [1, 1, 1]).map(v => v * mx(1, L.silau ?? 1.25, w[9])); D.dedah = (C.dedah ?? 1) * mx(1, L.dedah ?? 1, w[10]); f.uniforms.rF.value = w[10]; perlu = this.cermin.length && w[6] ? s : null; asal(s, c, D, ...r); }; return this;
  }
}
const ACES = 'vec3 rAces(vec3 c){ c=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777)*c; vec3 a=c*(c+.0245786)-.000090537, b=c*(.983729*c+.4329510)+.238081; return clamp(mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602)*(a/b),0.,1.); }';
const hal = (i, b) => { let f = 1, r = 0; while (i > 0) { f /= b; r += f * (i % b); i = Math.floor(i / b); } return r; };
// ---------- pemapar untuk adegan yang belum ada enjin: kumpul n sampel cahaya -> bayang lembut, celah gelap sebenar, tepi licin
export class Studio {
  constructor(w, h, canvas, R) {
    const G = this.GL = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true }); G.setPixelRatio(1); G.setSize(w, h, false); G.shadowMap.enabled = true; G.shadowMap.type = THREE.PCFShadowMap; G.toneMapping = THREE.NoToneMapping; G.outputColorSpace = THREE.LinearSRGBColorSpace; Object.assign(this, { w, h, R });
    const o = { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter }, T = (d, x) => new THREE.WebGLRenderTarget(Math.max(1, Math.round(w / d)), Math.max(1, Math.round(h / d)), { ...o, depthBuffer: false, ...x }); this.a = T(1, { depthBuffer: true }); this.b = T(1, { type: THREE.FloatType }); this.g = [T(4), T(4), T(14), T(14)];
    this.k2 = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); const q = new THREE.PlaneGeometry(2, 2), M = (fs, u, x) => { const m = new THREE.ShaderMaterial({ uniforms: u, vertexShader: 'varying vec2 v; void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: 'varying vec2 v; ' + fs, depthTest: false, depthWrite: false, ...x }), s = new THREE.Scene(), e = new THREE.Mesh(q, m); e.frustumCulled = false; s.add(e); s.u = m.uniforms; return s; };
    this.sT = M('uniform sampler2D t; uniform float k; void main(){gl_FragColor=vec4(min(texture2D(t,v).rgb,vec3(24.))*k,1.);}', { t: { value: this.a.texture }, k: { value: 1 } }, { blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendEquation: THREE.AddEquation });
    this.sB = M('uniform sampler2D t; uniform vec2 d; uniform float am; void main(){vec3 s=vec3(0.);float W=0.;for(int i=-8;i<=8;i++){float k=exp(-float(i*i)/22.);vec3 q=min(texture2D(t,v+d*float(i)).rgb,vec3(12.));float L=max(q.r,max(q.g,q.b));s+=q*(am>0.?smoothstep(am,am*2.2,L):1.)*k;W+=k;}gl_FragColor=vec4(s/W,1.);}', { t: { value: null }, d: { value: new THREE.Vector2() }, am: { value: 0 } });
    this.sF = M(ACES + 'uniform sampler2D t,g1,g2; uniform float ex,bl,fm,vg; void main(){ vec3 c=texture2D(t,v).rgb+(texture2D(g1,v).rgb*.35+texture2D(g2,v).rgb*.3)*bl; c*=ex; vec2 q=v-.5; c*=1.-vg*fm*smoothstep(.16,.6,dot(q,q)*1.7); vec3 r=clamp(c,0.,1.); c=mix(r,rAces(c*1.55),fm); c=mix(c*12.92,1.055*pow(max(c,0.),vec3(1./2.4))-.055,step(.0031308,c)); float n=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453); gl_FragColor=vec4(c+(n-.5)/255.,1.);}', { t: { value: this.b.texture }, g1: { value: this.g[1].texture }, g2: { value: this.g[3].texture }, ex: { value: 1 }, bl: { value: 0 }, fm: { value: 0 }, vg: { value: .3 } });
    this.matahari = new THREE.DirectionalLight(); this.kubah = new THREE.DirectionalLight(); this.hemi = new THREE.HemisphereLight(); for (const [l, z] of [[this.matahari, 2048], [this.kubah, 1024]]) { l.shadow.mapSize.set(z, z); l.shadow.bias = -.0006; l.shadow.normalBias = .04; }
  }
  // C: { matahari: { arah, warna, kuat, lebar }, langit, tanah, ambien, dedah, latar, luas (separuh lebar kawasan berbayang), pusat }
  papar(scene, cam, C = {}, n = 16) {
    const { GL, R } = this, w = R.berat, s = { arah: [.6, .7, .5], warna: '#ffe0b0', kuat: 3.2, lebar: .05, ...C.matahari }, P = new THREE.Vector3(...(C.pusat || [0, 0, 0])), Z = C.luas ?? 10, amb = C.ambien ?? 1; if (!scene.userData.studio) { scene.add(this.matahari, this.matahari.target, this.kubah, this.kubah.target, this.hemi); scene.userData.studio = 1; }
    for (const l of [this.matahari, this.kubah]) { Object.assign(l.shadow.camera, { left: -Z, right: Z, top: Z, bottom: -Z, near: 1, far: Z * 6 }); l.shadow.camera.updateProjectionMatrix(); l.target.position.copy(P); } R.nyalakan(); const ar = new THREE.Vector3(...s.arah).normalize(), s1 = new THREE.Vector3(0, 1, .01).cross(ar).normalize(), s2 = ar.clone().cross(s1);
    this.matahari.color.set(s.warna); this.matahari.castShadow = w[4] > 0; this.kubah.castShadow = w[3] > 0; this.matahari.shadow.intensity = w[4]; this.kubah.shadow.intensity = w[3]; this.matahari.intensity = s.kuat * (.45 + .55 * w[4]); this.kubah.color.set(C.langit ?? '#bcd0ff'); this.kubah.intensity = 1.5 * amb; this.hemi.color.set(C.langit ?? '#bcd0ff'); this.hemi.groundColor.set(C.tanah ?? '#8a7358'); this.hemi.intensity = amb * (1.5 - 1.1 * w[3]);
    GL.setRenderTarget(this.b); GL.setClearColor(0, 1); GL.clear(); this.sT.u.k.value = 1 / n; const bg = new THREE.Color(C.latar ?? '#a9c8e8'), c0 = cam.view ? { ...cam.view } : null;
    for (let i = 0; i < n; i++) { const j = i + 1, a = 2 * Math.PI * hal(j, 2), d = Math.sqrt(hal(j, 3)) * s.lebar; this.matahari.position.copy(ar).addScaledVector(s1, Math.cos(a) * d).addScaledVector(s2, Math.sin(a) * d).normalize().multiplyScalar(Z * 3).add(P); const y = .08 + .92 * (i + .5) / n, r = Math.sqrt(1 - y * y), th = i * 2.399963 + .7; this.kubah.position.set(Math.cos(th) * r, y, Math.sin(th) * r).multiplyScalar(Z * 3).add(P); cam.setViewOffset(this.w, this.h, hal(j, 2) - .5, hal(j, 3) - .5, this.w, this.h); cam.updateMatrixWorld();
      GL.setClearColor(bg, 1); GL.setRenderTarget(this.a); GL.clear(); GL.render(scene, cam); if (i === 0 && R.cermin.length && w[6]) { R.rakam(GL, scene, cam); GL.setRenderTarget(this.a); GL.clear(); GL.render(scene, cam); } GL.setRenderTarget(this.b); GL.autoClear = false; GL.render(this.sT, this.k2); GL.autoClear = true; }
    cam.clearViewOffset(); if (c0) cam.view = c0; const u = this.sB.u, g = this.g, bl = (x, y, dx, dy, am) => { u.t.value = x.texture; u.d.value.set(dx, dy); u.am.value = am; GL.setRenderTarget(y); GL.render(this.sB, this.k2); }; bl(this.b, g[0], 1.6 / g[0].width, 0, 1.3); bl(g[0], g[1], 0, 1.2 / g[1].height, 0); bl(g[1], g[2], 1 / g[2].width, 0, 0); bl(g[2], g[3], 0, 1 / g[3].height, 0); this.sF.u.ex.value = C.dedah ?? 1; this.sF.u.bl.value = w[9]; this.sF.u.fm.value = w[10]; GL.setRenderTarget(null); GL.render(this.sF, this.k2);
  }
}
