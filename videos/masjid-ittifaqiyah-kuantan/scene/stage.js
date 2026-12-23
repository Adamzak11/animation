import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { HDRLoader } from 'three/addons/loaders/HDRLoader.js';
import { build, U, MIN } from './world.js';
import { prep, atlas } from './mats.js';
const Q = new URLSearchParams(location.search), W = +(Q.get('w') || 720), H = +(Q.get('h') || Math.round(W * 16 / 9));
const R = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true }); R.setSize(W, H); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFShadowMap; R.toneMapping = THREE.ACESFilmicToneMapping; document.body.append(R.domElement);
const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(50, W / H, .4, 6000);
// azimut dari utara ikut jam; matahari Disember di Kuantan terbenam sekitar 246 darjah
const sunAt = (az, el) => { const a = az * Math.PI / 180, e = el * Math.PI / 180; return new THREE.Vector3(Math.sin(a) * Math.cos(e), Math.sin(e), -Math.cos(a) * Math.cos(e)); };

// --- langit foto (Poly Haven, CC0): JPG 8K untuk dilihat, HDR untuk menerangi
const skyU = { t: { value: null }, h: { value: null }, rot: { value: 0 }, g: { value: 1 }, hdr: { value: 0 }, clampV: { value: 12 }, gnd: { value: new THREE.Color() }, tint: { value: new THREE.Color(1, 1, 1) }, bd: { value: new THREE.Vector3(0, 1, 0) }, bi: { value: 0 }, lift: { value: 0 }, scan: { value: 0 }, t2: { value: null }, h2: { value: null }, rot2: { value: 0 }, g2: { value: 1 }, tint2: { value: new THREE.Color(1, 1, 1) }, mk: { value: 0 } };
const skyM = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: skyU, vertexShader: 'varying vec3 d;void main(){d=position;vec4 p=projectionMatrix*mat4(mat3(modelViewMatrix))*vec4(position,1.);gl_Position=p.xyww;}', fragmentShader: `varying vec3 d;uniform sampler2D t,h,t2,h2;uniform float rot,g,hdr,clampV,bi,lift,scan,rot2,g2,mk;uniform vec3 gnd,tint,bd,tint2;
  void main(){vec3 v=normalize(d);float y=max(v.y,.022)+lift;vec2 q=vec2(fract((atan(v.z,v.x)-rot)/6.2831853+.5),asin(min(y,1.))/3.14159265+.5);vec3 c=hdr>.5?min(textureLod(h,q,0.).rgb,vec3(clampV)):textureLod(t,q,0.).rgb;c*=g*tint;if(mk>0.){vec2 r=vec2(fract((atan(v.z,v.x)-rot2)/6.2831853+.5),q.y);c=mix(c,(hdr>.5?min(textureLod(h2,r,0.).rgb,vec3(clampV)):textureLod(t2,r,0.).rgb)*g2*tint2,mk);}if(scan>0.)c=mix(vec3(.001,.005,.02),c,clamp(smoothstep(.0,.3,v.y)*min(scan,1.)+max(scan-1.,0.),0.,1.));if(scan<0.)c=vec3(.001,.005,.02);if(hdr>.5&&v.y<0.)c=mix(c*.5,gnd,smoothstep(0.,-.12,v.y));
   float a=acos(clamp(dot(v,bd),-1.,1.));c+=vec3(.62,.72,1.)*bi*(exp(-a*5.)*.9+exp(-a*1.6)*.18);gl_FragColor=vec4(c,1.);}` });
const sky = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 32), skyM); sky.frustumCulled = false; sky.renderOrder = -1; scene.add(sky);
const SKY = {}; async function loadSky(n) {
  if (SKY[n]) return SKY[n]; const [t, h] = await Promise.all([new THREE.TextureLoader().loadAsync(`/assets/sky/${n}.jpg`), new HDRLoader().setDataType(THREE.FloatType).loadAsync(`/assets/sky/${n}.hdr`)]);
  t.colorSpace = THREE.SRGBColorSpace; for (const q of [t, h]) { q.generateMipmaps = false; q.minFilter = q.magFilter = THREE.LinearFilter; q.wrapS = THREE.RepeatWrapping; }
  const { width: w, height: hh, data: d } = h.image; let m = -1, mi = 0; for (let i = 0; i < w * hh; i++) { const l = d[i * 4] + d[i * 4 + 1] + d[i * 4 + 2]; if (l > m) { m = l; mi = i; } }
  const mx = mi % w, my = Math.floor(mi / w), el = (.5 - (my + .5) / hh) * 180, ang = ((mx + .5) / w - .5) * 2 * Math.PI, N = 256, H0 = new Float32Array(N * 4); // jalur ufuk untuk kabus
  for (let i = 0; i < N; i++) { const c = [0, 0, 0]; let k = 0; for (let y = Math.floor(hh * .455); y < hh * .497; y += 2) for (let j = -10; j <= 10; j++) { const x = (Math.floor((i + j) / N * w) + w) % w, p = (y * w + x) * 4; for (let q = 0; q < 3; q++) c[q] += Math.min(d[p + q], 3); k++; } for (let q = 0; q < 3; q++) H0[i * 4 + q] = c[q] / k; H0[i * 4 + 3] = 1; }
  const hor = new THREE.DataTexture(H0, N, 1, THREE.RGBAFormat, THREE.FloatType); hor.minFilter = hor.magFilter = THREE.LinearFilter; hor.wrapS = THREE.RepeatWrapping; hor.needsUpdate = true; console.log('langit', n, 'matahari', el.toFixed(1), 'maks', m.toFixed(0)); 
  // jalur ufuk daripada gambar langit yang benar-benar dilihat, supaya hutan jauh larut tanpa garis
  const cv = document.createElement('canvas'); cv.width = 256; cv.height = 1; const c2 = cv.getContext('2d'); c2.imageSmoothingQuality = 'high'; const iw = t.image.width, ih = t.image.height; c2.drawImage(t.image, 0, (.5 - .03 / Math.PI) * ih, iw, ih * .007, 0, 0, 256, 1); const cd = c2.getImageData(0, 0, 256, 1).data, hj = new Float32Array(1024); for (let i = 0; i < 1024; i++) { const z = cd[i] / 255; hj[i] = z <= .04045 ? z / 12.92 : Math.pow((z + .055) / 1.055, 2.4); }
  return SKY[n] = { t, h, el, ang, hor, hj };
}
const sunL = new THREE.DirectionalLight('#fff', 3); sunL.castShadow = true; sunL.shadow.mapSize.set(4096, 4096); Object.assign(sunL.shadow.camera, { left: -85, right: 85, top: 85, bottom: -85, near: 325, far: 700 }); sunL.shadow.bias = -.00025; sunL.shadow.normalBias = .05; sunL.shadow.radius = 1.6; scene.add(sunL, sunL.target);
const flash = new THREE.DirectionalLight('#c4d4ff', 0); scene.add(flash, flash.target);
await prep(); const J = async f => (await fetch(f)).json(), AN = ['jacaranda_tree', 'island_tree_02', 'searsia_lucida'], AT = Object.fromEntries(await Promise.all(AN.map(async n => [n, await atlas(n)])));
const world = build(scene, await J('/data/osm-roads.json'), await J('/data/ukur.json'), AT);
const pm = new THREE.PMREMGenerator(R), rfl = new THREE.WebGLRenderTarget(W / 2, H / 2, { type: THREE.HalfFloatType }), dummy = new THREE.DataTexture(new Uint8Array(4), 1, 1); dummy.needsUpdate = true; U.refl.value = dummy;
const comp = new EffectComposer(R, new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 })); comp.addPass(new RenderPass(scene, cam));
const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), .4, .7, .9); comp.addPass(bloom); comp.addPass(new OutputPass());
const film = new ShaderPass({ uniforms: { tDiffuse: { value: null }, vig: { value: .3 }, drops: { value: 0 }, rain: { value: 0 }, t: { value: 0 }, sat: { value: 1 }, con: { value: .25 }, asp: { value: H / W } }, vertexShader: 'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec2 u;uniform sampler2D tDiffuse;uniform float vig,drops,rain,t,sat,con,asp;
  float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
  void main(){vec2 p=u;float ed=0.;if(drops>0.){for(int k=0;k<3;k++){float s=k==0?7.:(k==1?15.:31.);vec2 g=vec2(u.x*s,u.y*s*asp);vec2 id=floor(g);float r=h(id+float(k)*17.);if(r>.86-.06*float(k)){vec2 c=vec2(.3+.4*h(id+3.),.3+.4*h(id+9.));vec2 q=fract(g)-c;q.x*=1.+.3*h(id+1.);float l=length(q),R=.07+.15*h(id+5.);float m=smoothstep(R,R*.82,l);p=mix(p,u-q*vec2(1.,1./asp)*(1.4-l/R)*.55,m*drops);ed+=m*(smoothstep(R*.55,R,l)*-.16+smoothstep(.05,.0,length(q-vec2(-.35,.4)*R))*.16)*drops;}}}
   vec2 ca=(p-.5)*dot(p-.5,p-.5)*.0035;vec3 c=vec3(texture2D(tDiffuse,p+ca).r,texture2D(tDiffuse,p).g,texture2D(tDiffuse,p-ca).b)*(1.+ed);
   if(rain>0.){for(int k=0;k<4;k++){float fk=float(k),s=95.+75.*fk;vec2 g=vec2(u.x*s+u.y*s*.1,u.y*(5.5+3.6*fk)+t*3.);float col=floor(g.x);g.y+=h(vec2(col,2.+fk))*9.;float r=h(vec2(col,floor(g.y))+fk*13.);float f=fract(g.y);float a=step(.74,r)*smoothstep(0.,.25,f)*smoothstep(.75,.3,f)*smoothstep(.5,.0,abs(fract(g.x)-.5));c+=vec3(.62,.68,.76)*a*(.2-.035*fk)*rain;}}
   float L=dot(c,vec3(.3,.59,.11));c=mix(vec3(L),c,sat);c=mix(c,c*c*(3.-2.*c),con);float v=length((u-.5)*vec2(.95,1.15));c*=1.-vig*smoothstep(.35,.9,v);c+=(h(gl_FragCoord.xy+t*91.)-.5)*.022*(1.-.5*L);gl_FragColor=vec4(c,1.);}` }); comp.addPass(film);
const MOOD = {
  imbas: { sky: 'kloofendal_48d_partly_cloudy_puresky', az: 215, g: 0, sl: 0, env: 0, fog: ['#00030c', .0014], ex: 1.1, bl: [.5, .3], black: 1 },
  cerah: { sky: 'kloofendal_48d_partly_cloudy_puresky', az: 330, g: .85, sl: 4.2, slc: '#fff3e0', env: 1.0, gnd: '#6b6a55', fog: ['#fff', .0004], ex: .78, bl: [.06, 1.1] },
  petang: { sky: 'kloofendal_48d_partly_cloudy_puresky', az: 200, g: .85, sl: 4.2, slc: '#fff0d8', env: 1.0, gnd: '#6b6a55', fog: ['#fff', .00045], ex: .78, bl: [.06, 1.1] },
  ribut: { sky: 'overcast_soil_puresky', az: 200, g: .34, tint: '#c9d8ec', sl: .12, slc: '#c4d2e6', env: 1.25, gnd: '#3c4038', fog: ['#fff', .0028], ex: 1.2, bl: [.18, .9], sat: .86 },
  reda: { sky: 'evening_road_01_puresky', az: 246, g: .8, sl: 4.4, slc: '#ffc68c', env: 1.0, gnd: '#5d5342', fog: ['#fff', .0007], ex: .82, bl: [.14, 1] },
  senja: { sky: 'belfast_sunset_puresky', az: 246, g: 1.05, tint: '#ffe0b8', sl: 5, slc: '#ff9a52', env: 1.0, gnd: '#54422f', hg: .42, fog: ['#fff', .00055], ex: .92, bl: [.22, .95] },
};
MOOD.mendung = MOOD.petang;
for (const m of Object.values(MOOD)) m.fd = m.fog[1];
let bolt; const rs = () => ((rs.s = rs.s * 16807 % 2147483647) - 1) / 2147483646; rs.s = 99;
function mkBolt(x, n, h) { const g = new THREE.Group(), m = new THREE.MeshBasicMaterial({ color: new THREE.Color(30, 34, 46), fog: false }); const seg = (a, b, r) => { const d = b.clone().sub(a), q = new THREE.Mesh(new THREE.CylinderGeometry(r, r, d.length(), 5), m); q.position.copy(a).add(b).multiplyScalar(.5); q.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); g.add(q); }; const run = (p, k, r, dx) => { let a = p.clone(); for (let i = 0; i < k; i++) { const b = a.clone().add(new THREE.Vector3((rs() - .5) * 22 + dx, -h / 17 * (.7 + rs() * .6), (rs() - .5) * 14)); seg(a, b, r); if (r > .3 && rs() > .72) run(b, 4 + rs() * 4 | 0, r * .4, (rs() - .5) * 22); a = b; if (a.y < 0) break; } }; run(new THREE.Vector3(x, h, -n), 22, .34, 0); return g; }

const xy = d => Math.atan2(d.z, d.x);
window.shot = async s => {
  imbas((s.scanH ?? 1e4) < 1e3);
  if (s.p) { const [e, n, z, y, t, r] = s.p; s = { ...s, cam: [e, n, z], look: [e + Math.sin(y) * Math.cos(t) * 50, n + Math.cos(y) * Math.cos(t) * 50, z + Math.sin(t) * 50], roll: -r * 57.29578, fov: 2 * Math.atan(360 / s.f) * 57.29578 }; }
  const m = { ...MOOD[s.mood], ...(s.set || {}) }, K = await loadSky(m.sky), el = m.el ?? Math.max(K.el, 3), sd = sunAt(m.az, el); U.sun.value.copy(sd); U.sunC.value.set(m.slc || '#000').multiplyScalar(m.sl);
  skyU.t.value = K.t; skyU.h.value = K.h; skyU.rot.value = xy(sd) - K.ang; skyU.g.value = m.g; skyU.gnd.value.set(m.gnd || '#000').multiplyScalar(m.g * .55); skyU.tint.value.set(m.tint || '#fff'); U.hor.value = K.hor; U.horG.value = m.g * (m.hg || .9); U.horR.value = skyU.rot.value;
  scene.fog = new THREE.FogExp2(m.fog[0], m.fog[1]); if (m.fog[0] === '#fff') scene.fog.color.set('#01040c'); R.toneMappingExposure = m.ex * (s.ex || 1);
  U.wave.value = s.wave ?? 1e5; U.scanH.value = s.scanH ?? 1e4; skyU.scan.value = s.wave != null && s.wave < 600 ? .75 : 0;
  const c = s.at || [-14, -10]; sunL.target.position.set(c[0], 0, -c[1]); sunL.position.copy(sunL.target.position).addScaledVector(sunAt(m.az, Math.max(el, 6)), 420); sunL.intensity = m.sl; sunL.color.set(m.slc || '#000');
  if (bolt) scene.remove(bolt); flash.intensity = 0; skyU.bi.value = 0; if (s.bolt) { bolt = mkBolt(...s.bolt); scene.add(bolt); const f = new THREE.Vector3(s.bolt[0], 110, -s.bolt[1]); flash.position.copy(f); flash.target.position.set(-20, 0, 5); flash.intensity = .55; skyU.bd.value.copy(f).sub(new THREE.Vector3(s.cam[0], s.cam[2], -s.cam[1])).normalize(); skyU.bi.value = .34; }
  skyU.hdr.value = 1; const e2 = new THREE.Scene(); e2.add(sky.clone()); const rt = pm.fromScene(e2, 0, .1, 100); if (scene.userData.rt) scene.userData.rt.dispose(); scene.userData.rt = rt; scene.environment = rt.texture; scene.environmentIntensity = m.black ? .02 : m.env; skyU.hdr.value = 0;
  const wet = s.wet ?? (s.rain ? 1 : 0); U.wet.value = wet;
  cam.position.set(s.cam[0], s.cam[2], -s.cam[1]); cam.fov = s.fov || 58; cam.updateProjectionMatrix(); cam.up.set(0, 1, 0); cam.lookAt(s.look[0], s.look[2], -s.look[1]); cam.rotateZ((s.roll || 0) * Math.PI / 180); cam.updateMatrixWorld(); sky.position.copy(cam.position);
  bloom.strength = m.bl[0]; bloom.threshold = m.bl[1]; Object.entries({ drops: s.drops || 0, rain: s.rain || 0, t: s.seed || 0, sat: m.sat ?? 1.02 }).forEach(([k, v]) => film.uniforms[k].value = v);
  return draw(wet, m.black);
};
function draw(wet, black) {
  const t0 = performance.now(); U.reflOn.value = 0;
  if (wet > .05 && !black) { // pantulan sebenar pada tanah basah
    const d = new THREE.Vector3(), u = new THREE.Vector3(0, 1, 0).applyQuaternion(cam.quaternion), v = new THREE.PerspectiveCamera(); cam.getWorldDirection(d); v.position.set(cam.position.x, -cam.position.y, cam.position.z); v.up.set(u.x, -u.y, u.z).negate(); v.up.set(-u.x, u.y, -u.z); v.up.set(u.x, -u.y, u.z);
    v.lookAt(cam.position.x + d.x, -cam.position.y - d.y, cam.position.z + d.z); v.projectionMatrix.copy(cam.projectionMatrix); v.updateMatrixWorld(); v.matrixWorldInverse.copy(v.matrixWorld).invert(); U.reflM.value.set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1).multiply(v.projectionMatrix).multiply(v.matrixWorldInverse);
    R.clippingPlanes = [new THREE.Plane(new THREE.Vector3(0, 1, 0), -.13)]; sky.position.copy(v.position); R.setRenderTarget(rfl); R.clear(); R.render(scene, v); R.setRenderTarget(null); R.clippingPlanes = []; sky.position.copy(cam.position); U.refl.value = rfl.texture; U.reflOn.value = Math.min(1, wet); }
  comp.render(); R.getContext().finish(); const px = new Uint8Array(4); R.getContext().readPixels(0, 0, 1, 1, R.getContext().RGBA, R.getContext().UNSIGNED_BYTE, px); U.refl.value = dummy; return Math.round(performance.now() - t0);
}
// ---------- FILEM: satu baris data/laluan.json setiap bingkai; semuanya dikira daripada nombor bingkai
const LL = await J('/data/laluan.json'), ix = Object.fromEntries(LL.kunci.map((k, i) => [k, i])), C1 = new THREE.Color(), lp = (a, b, k) => a + (b - a) * k, lc = (a, b, k) => new THREE.Color(a || '#000').lerp(C1.set(b || '#000'), k);
const horT = new THREE.DataTexture(new Float32Array(256 * 4), 256, 1, THREE.RGBAFormat, THREE.FloatType); horT.minFilter = horT.magFilter = THREE.LinearFilter; horT.wrapS = THREE.RepeatWrapping;
const kil = [[181, 53, 250, 7], [98, 172, 260, 4242]].map(([x, n, h, sd]) => { const keep = rs.s; rs.s = sd; const g = mkBolt(x, n, h); rs.s = keep; g.visible = false; scene.add(g); return { g, m: g.children[0].material, c: g.children[0].material.color.clone(), v: new THREE.Vector3(x, 110, -n) }; });
const VEG = []; world.G.traverse(o => { if (o.userData.k === 'veg' && o.count > 400) VEG.push({ o, M: o.instanceMatrix.array.slice(), C: o.instanceColor.array.slice(), n: o.count }); });
// pokok disusun dari dekat ke jauh dan yang di luar pandangan dibuang: gambar sama, lebih laju
let imb = null; function imbas(on) { if (on === imb) return; imb = on; const S = new Set(); scene.traverse(o => { if (o.material && !Array.isArray(o.material) && o !== sky) S.add(o.material); }); for (const m of S) { m.defines ??= {}; if (on) m.defines.IMBAS = ''; else delete m.defines.IMBAS; m.needsUpdate = true; } }
function susun(all) { const d = new THREE.Vector3(); cam.getWorldDirection(d); const hx = Math.hypot(d.x, d.z) || 1, dx = d.x / hx, dz = d.z / hx, up = Math.abs(d.y), lim = Math.tan(Math.min(1.45, Math.atan(Math.tan(cam.fov * Math.PI / 360) * 1.15) * (.62 + up * 1.1) + .12)); for (const v of VEG) { const id = [], key = []; for (let i = 0; i < v.n; i++) { const x = v.M[i * 16 + 12] - cam.position.x, z = v.M[i * 16 + 14] - cam.position.z, a = x * dx + z * dz, b = Math.abs(x * dz - z * dx); if (!all && (a < -12 - up * 60 || b > (a + 25 + up * 60) * lim + 12)) continue; id.push(i); key[i] = x * x + z * z; } id.sort((p, q) => key[p] - key[q]); const A = v.o.instanceMatrix.array, B = v.o.instanceColor.array; id.forEach((s, i) => { for (let k = 0; k < 16; k++) A[i * 16 + k] = v.M[s * 16 + k]; for (let k = 0; k < 3; k++) B[i * 3 + k] = v.C[s * 3 + k]; }); v.o.count = v.o.userData.pr.count = id.length; v.o.instanceMatrix.needsUpdate = v.o.instanceColor.needsUpdate = true; } }
const E2 = new THREE.Scene(); E2.add(sky.clone()); let envKey = '', sunKey = '';
window.film = async (i, ganti) => {
  const i0 = Math.floor(i), fr0 = i - i0, r1 = LL.data[i0], r = fr0 ? r1.map((v, q) => v + (LL.data[i0 + 1][q] - v) * fr0) : r1, g = k => ganti?.[k] ?? r[ix[k]], t = i / LL.fps, mx = g('mx'), a = Math.min(3, Math.floor(mx)), k = mx - a, NM = LL.mood, A = MOOD[NM[a]], B = MOOD[NM[Math.min(3, a + 1)]], [KA, KB] = await Promise.all([loadSky(A.sky), loadSky(B.sky)]), n = (q, d = 0) => lp(A[q] ?? d, B[q] ?? d, k);
  const t0 = performance.now(), EL = 8.5, az = mx < 1 ? 200 : 246, el = mx < 1 ? Math.max(KA.el, 3) : EL, sd = sunAt(az, el), rotOf = (M, K) => xy(sunAt(M.az, 10)) - K.ang, black = t < 8, bk = Math.max(0, Math.min(1, (t - 8) / 1.6)), ka = kil.map((q, j) => g(j ? 'b2' : 'b1')), kb = Math.max(...ka), fr = g('far');
  U.time.value = t; U.wind.value = g('wind'); U.rainA.value = g('rain'); U.wave.value = g('wave'); U.scanH.value = g('scanH'); U.wet.value = g('wet'); U.sun.value.copy(sd); const sl = n('sl'), slc = lc(A.slc, B.slc, k); U.sunC.value.copy(slc).multiplyScalar(sl);
  skyU.t.value = KA.t; skyU.h.value = KA.h; skyU.rot.value = rotOf(A, KA); skyU.g.value = A.g; skyU.tint.value.set(A.tint || '#fff'); skyU.t2.value = KB.t; skyU.h2.value = KB.h; skyU.rot2.value = rotOf(B, KB); skyU.g2.value = B.g; skyU.tint2.value.set(B.tint || '#fff'); skyU.mk.value = k; skyU.gnd.value.copy(lc(A.gnd, B.gnd, k)).multiplyScalar(n('g') * .55); skyU.scan.value = 0; skyU.bi.value = 0;
  { const TA = skyU.tint.value.toArray(), TB = skyU.tint2.value.toArray(), H = horT.image.data, RA = skyU.rot.value, RB = skyU.rot2.value, get = (K, rot, x, q) => { const f = ((((x + .5) / 256 * 6.2831853 - rot) / 6.2831853 % 1) + 1) % 1 * 256 - .5, j = Math.floor(f), w = f - j, h = K.hj; return h[((j + 256) % 256) * 4 + q] * (1 - w) + h[((j + 1) % 256) * 4 + q] * w; }; for (let x = 0; x < 256; x++) { for (let q = 0; q < 3; q++) H[x * 4 + q] = lp(get(KA, RA, x, q) * A.g * TA[q], k ? get(KB, RB, x, q) * B.g * TB[q] : 0, k) * .97 * (1 + kb * .35 + fr * .25); H[x * 4 + 3] = 1; } horT.needsUpdate = true; U.hor.value = horT; U.horG.value = 1; U.horR.value = 0; }
  scene.fog = new THREE.FogExp2('#01040c', black ? .0014 : lp(.0014, n('fd'), bk)); bloom.strength = lp(.5, lp(A.bl[0], B.bl[0], k), bk) + kb * .1; bloom.threshold = lp(.3, lp(A.bl[1], B.bl[1], k), bk); R.toneMappingExposure = lp(1.1, n('ex'), bk) * lp(.02, 1, g('naik')) * g('cerah') * (1 + kb * .12 + fr * .2);
  const key = a + '|' + k.toFixed(3); if (key !== envKey) { skyU.hdr.value = 1; const rt = pm.fromScene(E2, 0, .1, 100, { size: k ? 128 : 256 }); if (scene.userData.rt) scene.userData.rt.dispose(); scene.userData.rt = rt; scene.environment = rt.texture; skyU.hdr.value = 0; envKey = key; } scene.environmentIntensity = n('env');
  skyU.scan.value = black ? -1 : g('langit') < 1.999 ? Math.max(g('langit'), 1e-3) : 0; skyU.bi.value = Math.max(.17 * kb, .1 * fr); const L = kil[ka[1] > ka[0] ? 1 : 0]; kil.forEach((q, j) => { const o = Math.min(1, Math.max(0, (ka[j] - .1) / .4)), pudar = o < 1; q.g.visible = o > 0; q.m.color.copy(q.c).multiplyScalar(ka[j] * o * o); q.m.opacity = o; if (q.m.transparent !== pudar) { q.m.transparent = pudar; q.m.needsUpdate = true; } }); flash.position.copy(L.v); flash.target.position.set(-20, 0, 5); flash.intensity = .6 * kb + .22 * fr;
  sunL.target.position.set(-8, 0, 16); sunL.position.copy(sunL.target.position).addScaledVector(sunAt(az, Math.max(el, 6)), 420); sunL.intensity = sl; sunL.color.copy(slc);
  const y = g('yaw'), p = g('pitch'); cam.position.set(g('e'), g('z'), -g('n')); cam.fov = g('fov'); cam.updateProjectionMatrix(); cam.up.set(0, 1, 0); cam.lookAt(cam.position.x + Math.sin(y) * Math.cos(p), cam.position.y + Math.sin(p), cam.position.z - Math.cos(y) * Math.cos(p)); cam.rotateZ(g('roll') * Math.PI / 180); cam.updateMatrixWorld(); sky.position.copy(cam.position); skyU.bd.value.copy(L.v).sub(cam.position).normalize();
  imbas(t < 7.1); world.drive(t); Object.entries({ drops: g('drops'), rain: g('rain'), t: t * 3.1, sat: n('sat', 1.02) + (g('cerah') - 1) * .35 }).forEach(([q, v]) => film.uniforms[q].value = v);
  R.shadowMap.autoUpdate = false; if (sunKey !== az + '|' + el) { sunKey = az + '|' + el; susun(true); R.shadowMap.needsUpdate = true; R.setRenderTarget(rfl); R.render(scene, cam); R.setRenderTarget(null); } susun(false); draw(U.wet.value, black); return Math.round(performance.now() - t0);
};
window.jpg = async q => { const b = await new Promise(r => R.domElement.toBlob(r, 'image/jpeg', q)), u = new Uint8Array(await b.arrayBuffer()); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return btoa(s); };
// peta dari atas: ketinggian dan nombor objek, untuk menampal rakaman dron dan mengira teduhan (tools/orto.py)
window.topo = (x0, x1, n0, n1, res, cars) => {
  const w = Math.round((x1 - x0) / res), h = Math.round((n1 - n0) / res), oc = new THREE.OrthographicCamera(x0, x1, n1, n0, 1, 400); oc.position.set(0, 200, 0); oc.up.set(0, 0, -1); oc.lookAt(0, 0, 0); oc.updateMatrixWorld();
  const rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.FloatType }), keep = [], names = []; sky.visible = false; const fg = scene.fog; scene.fog = null; let id = 0;
  world.G.traverse(o => { if (o.userData.k && !(cars && o.userData.k === 'car')) { keep.push([o, 'visible', o.visible]); o.visible = false; } });
  world.G.traverse(o => { if (!o.isMesh) return; id++; keep.push([o, 'material', o.material]); o.material = new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { id: { value: o.userData.k === 'car' ? 9999 : id } }, vertexShader: 'varying float y;void main(){vec4 p=vec4(position,1.);\n#ifdef USE_INSTANCING\np=instanceMatrix*p;\n#endif\np=modelMatrix*p;y=p.y;gl_Position=projectionMatrix*viewMatrix*p;}', fragmentShader: 'varying float y;uniform float id;void main(){gl_FragColor=vec4(y,id,0.,1.);}' }); });
  R.setRenderTarget(rt); R.setClearColor(0, 1); R.clear(); const tm = R.toneMapping; R.toneMapping = THREE.NoToneMapping; R.render(scene, oc); const b = new Float32Array(w * h * 4); R.readRenderTargetPixels(rt, 0, 0, w, h, b); R.setRenderTarget(null); R.toneMapping = tm;
  for (const [o, k, v] of keep) o[k] = v; sky.visible = true; scene.fog = fg; const out = new Float32Array(w * h * 2); for (let i = 0; i < w * h; i++) { out[i * 2] = b[i * 4]; out[i * 2 + 1] = b[i * 4 + 1]; }
  const u = new Uint8Array(out.buffer); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return { w, h, d: btoa(s) };
};
window.info = () => ({ tri: R.info.render.triangles, calls: R.info.render.calls }); window.ready = true;
