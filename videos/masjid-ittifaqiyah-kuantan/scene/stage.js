import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { build, U, MIN, glass, lamp } from './world.js';
const Q = new URLSearchParams(location.search), W = +(Q.get('w') || 720), H = +(Q.get('h') || Math.round(W * 16 / 9));
const R = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true }); R.setSize(W, H); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFShadowMap; R.toneMapping = THREE.ACESFilmicToneMapping; document.body.append(R.domElement);
const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(50, W / H, 1, 6000);
// matahari Disember di Kuantan terbenam sekitar azimut 246 darjah
const sunAt = (az, el) => { const a = az * Math.PI / 180, e = el * Math.PI / 180; return new THREE.Vector3(Math.sin(a) * Math.cos(e), Math.sin(e), -Math.cos(a) * Math.cos(e)); };
const skyU = { top: { value: new THREE.Color() }, hor: { value: new THREE.Color() }, cl: { value: new THREE.Color() }, cd: { value: new THREE.Color() }, sunC: { value: new THREE.Color() }, sun: { value: new THREE.Vector3(0, 1, 0) }, cover: { value: .5 }, t: { value: 0 }, amt: { value: 1 } };
const skyM = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: skyU, vertexShader: 'varying vec3 d;void main(){d=position;vec4 p=projectionMatrix*mat4(mat3(modelViewMatrix))*vec4(position,1.);gl_Position=p.xyww;}',
  fragmentShader: `varying vec3 d;uniform vec3 top,hor,cl,cd,sunC,sun;uniform float cover,t,amt;
  float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
  float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
  float fb(vec2 p){float a=.5,s=0.;mat2 m=mat2(1.6,1.2,-1.2,1.6);for(int i=0;i<6;i++){s+=a*n(p);p=m*p;a*=.5;}return s;}
  void main(){vec3 v=normalize(d);float y=max(v.y,0.);vec3 c=mix(hor,top,pow(y,.55));float s=max(dot(v,sun),0.);
   c+=sunC*(pow(s,6.)*.28+pow(s,60.)*.7+smoothstep(.99955,.9998,s)*9.);
   if(v.y>0.){vec2 p=v.xz/(v.y+.13)*1.15+t;float w=fb(p*1.1+3.);float f=fb(p*1.5+w*1.3);float f2=fb((p+sun.xz*.16)*1.5+w*1.3);
    float k=smoothstep(1.-cover,1.-cover+.32,f);float li=clamp((f-f2)*3.2+.45,0.,1.);
    vec3 q=mix(cd,cl,li)+sunC*pow(s,5.)*.45*(1.-k*.55);c=mix(c,q,k*smoothstep(0.,.1,v.y)*.95);}
   gl_FragColor=vec4(c*amt,1.);}` });
const sky = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 32), skyM); sky.frustumCulled = false; sky.renderOrder = -1; scene.add(sky);
const sunL = new THREE.DirectionalLight('#fff', 3); sunL.castShadow = true; sunL.shadow.mapSize.set(4096, 4096); Object.assign(sunL.shadow.camera, { left: -130, right: 130, top: 130, bottom: -130, near: 1, far: 900 }); sunL.shadow.bias = -.0004; sunL.shadow.normalBias = .08; scene.add(sunL, sunL.target);
const hemi = new THREE.HemisphereLight('#fff', '#444', 1); scene.add(hemi);
const flash = new THREE.PointLight('#bcd0ff', 0, 900, 1.2); scene.add(flash);
const warm = [[-31, -27, 5], [-20, -14, 3], [4, -12, 3.5], [-44, -24, 4], [-24, 6, 4]].map(p => { const l = new THREE.PointLight('#ffb35c', 0, 60, 1.6); l.position.set(p[0], p[2], -p[1]); scene.add(l); return l; });
const upl = [0, 1, 2, 3].map(i => { const l = new THREE.SpotLight('#cfe0ff', 0, 45, .5, .8, 1); const a = i * Math.PI / 2 - .38; l.position.set(MIN.x + Math.sin(a) * 8, .4, -MIN.n + Math.cos(a) * 8); l.target.position.set(MIN.x, 11, -MIN.n); scene.add(l, l.target); return l; });
const J = async f => (await fetch(f)).json(), world = build(scene, await J('/data/osm-roads.json'), await J('/data/ukur.json'));
const pm = new THREE.PMREMGenerator(R);
const comp = new EffectComposer(R, new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 })); comp.addPass(new RenderPass(scene, cam));
const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), .4, .7, .9); comp.addPass(bloom); comp.addPass(new OutputPass());
const film = new ShaderPass({ uniforms: { tDiffuse: { value: null }, tint: { value: new THREE.Vector3(1, 1, 1) }, vig: { value: .55 }, drops: { value: 0 }, rain: { value: 0 }, t: { value: 0 } }, vertexShader: 'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec2 u;uniform sampler2D tDiffuse;uniform vec3 tint;uniform float vig,drops,rain,t;
  float h(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*45758.5);}
  void main(){vec2 p=u;if(drops>0.){for(int k=0;k<2;k++){float s=k==0?11.:23.;vec2 g=vec2(u.x*s,u.y*s*1.7778);vec2 id=floor(g);float r=h(id+float(k)*7.);if(r>.86){vec2 c=vec2(.3+.4*h(id+3.),.3+.4*h(id+9.));vec2 q=fract(g)-c;float l=length(q),R=.1+.16*h(id+5.);if(l<R)p=u-q*(1.-l/R)*.16*drops-vec2(0.,q.y*.12);}}}
   vec3 c=texture2D(tDiffuse,p).rgb;
   if(rain>0.){for(int k=0;k<3;k++){float s=70.+50.*float(k);vec2 g=vec2(u.x*s+u.y*s*.16,u.y*(5.+2.*float(k))+t*3.);g.y+=h(vec2(floor(g.x),2.+float(k)))*9.;vec2 id=floor(g);float r=h(id+float(k)*13.);float f=fract(g.y);c+=vec3(.55,.62,.72)*step(.8,r)*smoothstep(.0,.1,f)*smoothstep(.45,.1,f)*smoothstep(.5,.1,abs(fract(g.x)-.5))*.3*rain;}}
   c*=tint;float v=length((u-.5)*vec2(.95,1.15));c*=1.-vig*smoothstep(.32,.85,v);c+=(h(u*vec2(913.,1677.)+t)-.5)*.018;gl_FragColor=vec4(c,1.);}` }); comp.addPass(film);
const MOOD = {
  imbas: { top: '#00020a', hor: '#01061a', cl: '#000', cd: '#000', sun: '#000', cover: 0, az: 230, el: 40, sl: 0, hm: .02, fog: ['#00030c', .0012], ex: 1.1, env: .02, bl: [.5, .3] },
  cerah: { top: '#3f78c4', hor: '#bcd6ea', cl: '#ffffff', cd: '#b9c6d4', sun: '#443a28', cover: .5, az: 330, el: 66, sl: 3, slc: '#fff6e6', hm: 1.3, hs: '#cfe0f5', hg: '#5d6350', fog: ['#c3d6e2', .0006], ex: .8, env: .6, bl: [.08, .98] },
  mendung: { top: '#7d8b99', hor: '#c9d0d4', cl: '#dfe3e6', cd: '#77828d', sun: '#39332a', cover: .85, az: 200, el: 55, sl: 1.5, slc: '#fff5e6', hm: 1.5, hs: '#d4dde6', hg: '#5d6350', fog: ['#b9c3c9', .0011], ex: .82, env: .75, bl: [.12, .95] },
  ribut: { top: '#1d2733', hor: '#64727f', cl: '#66747f', cd: '#161e28', sun: '#000', cover: .97, az: 200, el: 60, sl: .35, slc: '#b8c8dc', hm: .95, hs: '#8fa4ba', hg: '#2c332d', fog: ['#56636f', .0024], ex: .78, env: .7, bl: [.25, .85] },
  reda: { top: '#4a5f8c', hor: '#ffc48a', cl: '#ffd9b0', cd: '#59566e', sun: '#ff9a45', cover: .74, az: 246, el: 15, sl: 2.3, slc: '#ffc58a', hm: 1, hs: '#b4bfe0', hg: '#5d4f3c', fog: ['#dcae8c', .0009], ex: .84, env: .8, bl: [.2, .97] },
  senja: { top: '#2f3b78', hor: '#ff9f55', cl: '#ff9a62', cd: '#58436a', sun: '#ff7f2a', cover: .74, az: 246, el: 7, sl: 3.4, slc: '#ffa868', hm: 1.25, hs: '#9d9ad6', hg: '#5a4232', fog: ['#dc8c62', .00105], ex: .84, env: .8, bl: [.3, .92] },
  maghrib: { top: '#0c1740', hor: '#d9705a', cl: '#8a4f6e', cd: '#1b1d42', sun: '#7a2a12', cover: .7, az: 246, el: -2, sl: .25, slc: '#8fa0ff', hm: .62, hs: '#6a7bd0', hg: '#2a2436', fog: ['#5d4766', .0016], ex: 1, env: .6, bl: [.34, .85], lit: 1 },
};
let bolt; const rs = (s => () => ((s = s * 16807 % 2147483647) - 1) / 2147483646)(99);
function mkBolt(x, n, h) { const g = new THREE.Group(), m = new THREE.MeshBasicMaterial({ color: new THREE.Color(9, 10, 14), fog: false }); const seg = (a, b, r) => { const d = b.clone().sub(a), q = new THREE.Mesh(new THREE.CylinderGeometry(r, r, d.length(), 5), m); q.position.copy(a).add(b).multiplyScalar(.5); q.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); g.add(q); }; const run = (p, k, r, dx) => { let a = p.clone(); for (let i = 0; i < k; i++) { const b = a.clone().add(new THREE.Vector3((rs() - .5) * 22 + dx, -h / 17 * (.7 + rs() * .6), (rs() - .5) * 14)); seg(a, b, r); if (r > .5 && rs() > .72) run(b, 4 + rs() * 4 | 0, r * .4, (rs() - .5) * 22); a = b; if (a.y < 0) break; } }; run(new THREE.Vector3(x, h, -n), 22, .75, 0); return g; }
window.shot = s => {
  if (s.p) { const [e, n, z, y, t, r] = s.p; s = { ...s, cam: [e, n, z], look: [e + Math.sin(y) * Math.cos(t) * 50, n + Math.cos(y) * Math.cos(t) * 50, z + Math.sin(t) * 50], roll: -r * 57.29578, fov: 2 * Math.atan(360 / s.f) * 57.29578 }; }
  const m = { ...MOOD[s.mood], ...(s.set || {}) }, C = (u, c) => u.value.set(c); C(skyU.top, m.top); C(skyU.hor, m.hor); C(skyU.cl, m.cl); C(skyU.cd, m.cd); C(skyU.sunC, m.sun); skyU.cover.value = m.cover; skyU.t.value = s.seed || 0; skyU.sun.value.copy(sunAt(m.az, m.el));
  scene.fog = new THREE.FogExp2(m.fog[0], m.fog[1]); R.toneMappingExposure = m.ex * (s.ex || 1);
  U.wave.value = s.wave ?? 1e5; U.scanH.value = s.scanH ?? 1e4;
  const c = s.at || [-20, -5]; sunL.target.position.set(c[0], 0, -c[1]); sunL.position.copy(sunL.target.position).addScaledVector(sunAt(m.az, Math.max(m.el, 5)), 420); sunL.intensity = m.sl; sunL.color.set(m.slc || '#000'); hemi.intensity = m.hm; hemi.color.set(m.hs || '#123'); hemi.groundColor.set(m.hg || '#000');
  const rt = pm.fromScene(new THREE.Scene().add(sky.clone())); scene.environment = rt.texture; scene.environmentIntensity = m.env;
  const lit = m.lit || 0; glass.emissiveIntensity = lit * 2.2; lamp.emissiveIntensity = lit * 3; warm.forEach(l => l.intensity = lit * 34); upl.forEach(l => l.intensity = lit * 34);
  if (bolt) scene.remove(bolt); flash.intensity = 0; if (s.bolt) { bolt = mkBolt(...s.bolt); scene.add(bolt); flash.position.set(s.bolt[0] * .6, 90, -s.bolt[1] * .6); flash.intensity = 420; hemi.intensity *= 2.1; }
  world.umbG.visible = !!s.rain; const wet = s.wet ?? (s.rain ? 1 : 0); world.gravel.roughness = 1 - .72 * wet; world.asphalt.roughness = .93 - .72 * wet; world.gravel.color.setScalar(1 - .42 * wet); world.asphalt.color.setScalar(1 - .4 * wet);
  cam.position.set(s.cam[0], s.cam[2], -s.cam[1]); cam.fov = s.fov || 58; cam.updateProjectionMatrix(); cam.up.set(0, 1, 0); cam.lookAt(s.look[0], s.look[2], -s.look[1]); cam.rotateZ((s.roll || 0) * Math.PI / 180); sky.position.copy(cam.position);
  bloom.strength = m.bl[0]; bloom.threshold = m.bl[1]; film.uniforms.drops.value = s.drops || 0; film.uniforms.rain.value = s.rain || 0; film.uniforms.t.value = s.seed || 0;
  const t0 = performance.now(); comp.render(); R.getContext().finish(); const px = new Uint8Array(4); R.getContext().readPixels(0, 0, 1, 1, R.getContext().RGBA, R.getContext().UNSIGNED_BYTE, px); return Math.round(performance.now() - t0);
};
window.info = () => ({ tri: R.info.render.triangles, calls: R.info.render.calls }); window.ready = true;
