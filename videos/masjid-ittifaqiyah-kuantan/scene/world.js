// Dunia 3D Masjid Ittifaqiyah, Taman Seri Inderapura, Kuantan.
// Unit = meter. x = timur, y = atas, z = -utara. Asal = 3.75345 N, 103.26255 E.
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';

export const MIN = { x: -38.5, n: -9.6 };            // kedudukan menara
const px = (a, b) => [(a - 790) * 0.148, (650 - b) * 0.148]; // piksel satelit -> meter
let seed = 7; export const rnd = () => ((seed = (seed * 16807) % 2147483647) - 1) / 2147483646;
export const U = { wave: { value: 1e5 }, scanH: { value: 1e4 }, wet: { value: 0 }, lit: { value: 0 } };

// Setiap bahan tahu dua rupa: imbasan biru dan warna sebenar.
function dual(m, o = {}) {
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, { uWave: U.wave, uScanH: U.scanH });
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vW;')
      .replace('#include <project_vertex>', `#include <project_vertex>
      vec4 wq=vec4(transformed,1.);
      #ifdef USE_INSTANCING
      wq=instanceMatrix*wq;
      #endif
      vW=(modelMatrix*wq).xyz;`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
      varying vec3 vW; uniform float uWave,uScanH;
      float ln(float v,float w){float f=abs(fract(v-.5)-.5)/max(fwidth(v),1e-4);return 1.-min(f/w,1.);}`)
      .replace('#include <opaque_fragment>', `#include <opaque_fragment>
      float dd=distance(vW.xz,vec2(${MIN.x.toFixed(1)},${(-MIN.n).toFixed(1)}));
      if(vW.y>uScanH && dd<400.) discard;
      float k=smoothstep(uWave-3.,uWave+1.,dd);
      if(k>0.){
        float far=exp(-length(vViewPosition)/260.);
        float g=${o.ground ? '(ln(vW.x/10.,1.2)+ln(vW.z/10.,1.2))*.32*far' : '(ln(vW.y/.9,1.)*.55+ln((vW.x+vW.z)/1.3,1.)*.35)*far'};
        float fr=pow(1.-abs(dot(normalize(vViewPosition),normal)),2.);
        float sp=step(.86,fract(sin(dot(floor(vW*5.),vec3(12.9,78.2,37.7)))*43758.5))*far;
        vec3 sc=vec3(.05,.32,1.)*(${o.ground ? '.018' : '.07+fr*.55+sp*.5'}+g);
        sc+=vec3(.3,.75,1.)*smoothstep(.7,0.,abs(vW.y-uScanH))*1.1;
        gl_FragColor.rgb=mix(gl_FragColor.rgb,sc,k);
      }
      gl_FragColor.rgb+=vec3(.25,.7,1.)*exp(-abs(dd-uWave)*.55)*(uWave>1.&&uWave<9e3?1.3:0.);`);
  };
  m.customProgramCacheKey = () => 'dual' + (o.ground ? 'g' : 'o');
  return m;
}
const std = (c, o = {}, d) => dual(new THREE.MeshStandardMaterial({ color: c, roughness: .8, ...o }), d);
function tex(w, h, f, rx = 1, ry = 1) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
const rib = g => { g.computeBoundingBox(); const b = g.boundingBox, u = g.attributes.uv, p = g.attributes.position; for (let i = 0; i < u.count; i++) u.setXY(i, p.getX(i), p.getZ(i)); return g; };
const noise = (g, w, h, n, a) => { for (let i = 0; i < n; i++) { g.fillStyle = `rgba(${rnd() > .5 ? '255,255,255' : '0,0,0'},${rnd() * a})`; g.fillRect(rnd() * w, rnd() * h, 1 + rnd() * 3, 1 + rnd() * 3); } };

export function build(scene, osm) {
  const G = new THREE.Group(); scene.add(G);
  const add = (geo, mat, x, y, n, r = 0, parent = G) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, -n); m.rotation.y = r; m.castShadow = m.receiveShadow = true; parent.add(m); return m; };
  const box = (w, h, d, mat, x, y, n, r = 0, p = G) => add(new THREE.BoxGeometry(w, h, d), mat, x, y + h / 2, n, r, p);

  // --- bahan
  const white = std('#f3f1ec'), grey = std('#8d8580'), gold = std('#e2a21c', { metalness: .95, roughness: .22 }), dark = std('#17222b', { roughness: .35 });
  const tile = std('#ffffff', { roughness: .22, metalness: .05, map: tex(256, 512, (g, w, h) => { for (let y = 0; y < 32; y++) for (let x = 0; x < 16; x++) { const v = rnd() * 16; g.fillStyle = `rgb(${72 + v},${128 + v},${214 + v})`; g.fillRect(x * 16, y * 16, 16, 16); g.strokeStyle = 'rgba(190,212,245,.45)'; g.strokeRect(x * 16, y * 16, 16, 16); } }, 1 / 3.6, 1 / 7.2) });
  const corr = (c) => std('#fff', { roughness: .74, metalness: .04, map: tex(128, 128, (g, w, h) => { g.fillStyle = c; g.fillRect(0, 0, w, h); for (let i = 0; i < 8; i++) { g.fillStyle = 'rgba(0,0,0,.2)'; g.fillRect(i * 16, 0, 3, h); g.fillStyle = 'rgba(255,255,255,.16)'; g.fillRect(i * 16 + 4, 0, 4, h); } noise(g, w, h, 300, .1); }, .5, .5), side: THREE.DoubleSide });
  const teal = corr('#3f8468'), tealD = corr('#117d66'), lime = corr('#b49b2c'), cream = corr('#d9dade'), red = corr('#a3243a'), blueR = corr('#2c66bd'), tent = std('#f7f7f5', { roughness: .6, side: THREE.DoubleSide });
  const wallG = std('#75753f'), asphalt = std('#fff', { roughness: .93, map: tex(256, 256, (g, w, h) => { g.fillStyle = '#5b5c5e'; g.fillRect(0, 0, w, h); noise(g, w, h, 5000, .14); }, .1, .1), polygonOffset: true, polygonOffsetFactor: -1 }, { ground: 1 });
  const gravel = std('#fff', { roughness: 1, map: tex(256, 256, (g, w, h) => { g.fillStyle = '#a39c90'; g.fillRect(0, 0, w, h); noise(g, w, h, 7000, .2); for (let i = 0; i < 26; i++) { const x = rnd() * w, y = rnd() * h, q = 12 + rnd() * 34, k = g.createRadialGradient(x, y, 0, x, y, q); k.addColorStop(0, rnd() > .6 ? 'rgba(178,128,82,.4)' : 'rgba(70,70,72,.3)'); k.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = k; g.fillRect(0, 0, w, h); } }, .022, .022) }, { ground: 1 });
  const grass = std('#fff', { roughness: 1, map: tex(512, 512, (g, w, h) => { g.fillStyle = '#4f7136'; g.fillRect(0, 0, w, h); for (let i = 0; i < 9000; i++) { g.fillStyle = `rgba(${50 + rnd() * 60},${85 + rnd() * 60},${30 + rnd() * 30},.5)`; g.fillRect(rnd() * w, rnd() * h, 2, 5); } }, .03, .03) }, { ground: 1 });
  const paint = std('#ece9df', { polygonOffset: true, polygonOffsetFactor: -3 }, { ground: 1 });
  const water = std('#5b4a35', { roughness: .1, metalness: .35, normalMap: (() => { const t = tex(256, 256, (g, w, h) => { const im = g.createImageData(w, h), Wv = []; for (let i = 0; i < 26; i++) { const f = 2 + rnd() * 15, a = -.5 + rnd() * 1.6; Wv.push([Math.round(Math.cos(a) * f), Math.round(Math.sin(a) * f), rnd() * 6.28, 1 / (1 + f * .12)]); } for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { let nx = 0, ny = 0; for (const q of Wv) { const c = Math.cos(6.28318 * (q[0] * x / w + q[1] * y / h) + q[2]) * q[3], l = Math.hypot(q[0], q[1]) || 1; nx += c * q[0] / l; ny += c * q[1] / l; } const i = (y * w + x) * 4; im.data[i] = 128 + nx * 13; im.data[i + 1] = 128 + ny * 13; im.data[i + 2] = 235; im.data[i + 3] = 255; } g.putImageData(im, 0, 0); }, .021, .021); t.colorSpace = THREE.NoColorSpace; return t; })(), normalScale: new THREE.Vector2(.4, .4), polygonOffset: true, polygonOffsetFactor: -2 }, { ground: 1 });

  const flat = (pts, mat, y) => { const s = new THREE.Shape(pts.map(p => new THREE.Vector2(p[0], p[1]))); const g = new THREE.ShapeGeometry(s); g.rotateX(-Math.PI / 2); return add(g, mat, 0, y, 0); };
  function ribbon(pts, w, mat, y) {
    const v = [], uv = [], ix = []; let L = 0;
    for (let i = 0; i < pts.length; i++) {
      const a = pts[Math.max(0, i - 1)], b = pts[Math.min(pts.length - 1, i + 1)], dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1;
      const nx = -dy / l * w / 2, ny = dx / l * w / 2, p = pts[i]; if (i) L += Math.hypot(p[0] - pts[i - 1][0], p[1] - pts[i - 1][1]);
      v.push(p[0] + nx, y, -(p[1] + ny), p[0] - nx, y, -(p[1] - ny)); uv.push(0, L, w, L); if (i) { const k = i * 2; ix.push(k - 2, k - 1, k, k - 1, k + 1, k); }
    }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); g.computeVertexNormals();
    const m = new THREE.Mesh(g, mat); m.receiveShadow = true; mat.side = THREE.DoubleSide; G.add(m); return m;
  }
  const smooth = (p, n) => new THREE.CatmullRomCurve3(p.map(q => new THREE.Vector3(q[0], q[1], 0))).getPoints(n).map(q => [q.x, q.y]);

  // --- tanah
  const gnd = new THREE.PlaneGeometry(9000, 9000); gnd.rotateX(-Math.PI / 2); const ua = gnd.attributes.uv; for (let i = 0; i < ua.count; i++) ua.setXY(i, ua.getX(i) * 9000, ua.getY(i) * 9000);
  const gm = add(gnd, grass, 0, -.3, 0); gm.castShadow = false;

  // --- kawasan masjid (dijejak daripada satelit)
  flat([px(440, 395), px(560, 440), px(1205, 520), px(1075, 1070), px(455, 912), px(395, 800)], gravel, .0);
  const road = (a, b, w, y = .05) => ribbon([a, b], w, asphalt, y);
  road(px(520, 385), px(395, 1000), 13.5); road(px(395, 1000), px(330, 1300), 6);
  road(px(420, 935), px(1090, 1085), 6, .06);
  for (let i = 0; i < 24; i++) { const t = i / 24, a = px(478 - 66 * t, 420 + 370 * t), b = px(556 - 66 * t, 430 + 370 * t); ribbon([a, [a[0] + 4.4, a[1] - 3]], .13, paint, .09); ribbon([b, [b[0] - 4.2, b[1] - 3.6]], .13, paint, .09); }
  const wallTan = std('#c9b48a'), pil = std('#b5562e'), fence = std('#c9ced2', { metalness: .5, roughness: .4 }), granite = std('#15151a', { roughness: .15, metalness: .2 });
  function fenceLine(a, b, skipPil) {
    const [x1, y1] = a, [x2, y2] = b, L = Math.hypot(x2 - x1, y2 - y1), r = Math.atan2(y2 - y1, x2 - x1), mx = (x1 + x2) / 2, my = (y1 + y2) / 2;
    box(L, .75, .18, wallTan, mx, 0, my, r); box(L, .06, .06, fence, mx, 1.75, my, r); box(L, .06, .06, fence, mx, .95, my, r);
    const n = Math.floor(L / .32), im = new THREE.InstancedMesh(new THREE.BoxGeometry(.035, 1, .035), fence, n), M = new THREE.Matrix4(); for (let i = 0; i < n; i++) { const t = i / n; im.setMatrixAt(i, M.makeTranslation(x1 + (x2 - x1) * t, 1.3, -(y1 + (y2 - y1) * t))); } G.add(im);
    if (!skipPil) for (let i = 0; i <= L / 3.2; i++) { const t = i * 3.2 / L; box(.38, 1.95, .38, pil, x1 + (x2 - x1) * t, 0, y1 + (y2 - y1) * t, r); }
  }
  fenceLine(px(568, 445), px(503, 752)); fenceLine(px(464, 868), px(457, 912), 1); fenceLine(px(457, 912), px(1072, 1068)); fenceLine(px(1072, 1068), px(1200, 530));
  // bebendul hitam putih
  const kb = std('#f4f4f0'), kk = std('#1b1b1d'); for (let i = 0; i < 52; i++) { const t = i / 52, p = px(560 - 66 * t, 445 + 310 * t); box(.25, .22, .92, i % 2 ? kb : kk, p[0] - .9, 0, p[1], -.21); }
  for (let i = 0; i < 14; i++) { const t = i / 14, p = px(466 - 22 * t, 835 + 85 * t); box(.25, .22, .92, i % 2 ? kb : kk, p[0] - .9, 0, p[1], -.21); }
  // papan tanda granit di pintu masuk
  { const g = new THREE.Group(); const [sx, sn] = px(472, 832); g.position.set(sx, 0, -sn); g.rotation.y = -1.05; G.add(g);
    const sign = std('#fff', { roughness: .25, map: tex(1024, 512, (c, w, h) => { c.fillStyle = '#131317'; c.fillRect(0, 0, w, h); noise(c, w, h, 900, .12); c.fillStyle = '#d8a93c'; c.textAlign = 'center'; c.font = '700 150px "Noto Naskh Arabic","DejaVu Sans",serif'; c.direction = 'rtl'; c.fillText('مسجد اتفاقية', w / 2, 190); c.direction = 'ltr'; c.font = '700 66px "DejaVu Sans"'; c.fillText('TAMAN SERI INDERAPURA', w / 2, 330); c.fillText('25150 KUANTAN PAHANG', w / 2, 420); }) });
    const m = new THREE.Mesh(new THREE.BoxGeometry(4.6, 2.1, .3), [granite, granite, granite, granite, sign, granite]); m.position.y = 1.15; m.castShadow = true; g.add(m);
    for (const s of [-2.6, 2.6]) { const p = new THREE.Mesh(new THREE.BoxGeometry(.6, 2.7, .6), granite); p.position.set(s, 1.35, 0); g.add(p); const l = new THREE.Mesh(new THREE.BoxGeometry(.42, .36, .42), lamp); l.position.set(s, 2.88, 0); g.add(l); } }

  // --- MENARA
  const T = new THREE.Group(); T.position.set(MIN.x, 0, -MIN.n); T.rotation.y = -.38; G.add(T); const S = 4.9, H = 16.2;
  const tb = (w, h, d, m, x, y, z) => { const q = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); q.position.set(x, y + h / 2, z); q.castShadow = q.receiveShadow = true; T.add(q); return q; };
  const horn = std('#c9c6bd', { side: THREE.DoubleSide, roughness: .5 });
  tb(S - .5, H, S - .5, grey, 0, 0, 0);
  for (const a of [-1, 1]) for (const b of [-1, 1]) tb(.82, H + .55, .82, white, a * (S / 2 - .41), 0, b * (S / 2 - .41));
  const arch = (w, h, tip) => { const s = new THREE.Shape(); s.moveTo(-w / 2, 0); s.lineTo(w / 2, 0); s.lineTo(w / 2, h - tip); s.quadraticCurveTo(w / 2 - .06 * w, h - tip * .42, 0, h); s.quadraticCurveTo(-w / 2 + .06 * w, h - tip * .42, -w / 2, h - tip); return s; };
  for (let i = 0; i < 4; i++) { const g = new THREE.ExtrudeGeometry(arch(S - 1.64, H - .35, 3.3), { depth: .12, bevelEnabled: false }); const q = new THREE.Mesh(g, tile); q.rotation.y = i * Math.PI / 2; const d = S / 2 - .26; q.position.set(Math.sin(q.rotation.y) * d, .1, Math.cos(q.rotation.y) * d); q.receiveShadow = true; T.add(q); }
  tb(S + .15, .4, S + .15, white, 0, H + .1, 0);
  const oct = (r1, r2, h, m, y) => { const q = new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, 8), m); q.position.y = y + h / 2; q.rotation.y = Math.PI / 8; q.castShadow = true; T.add(q); return q; };
  oct(1.62, 1.68, 2.5, white, H + .5); oct(1.85, 1.75, .28, white, H + 2.95);
  for (let i = 0; i < 8; i++) { const g = new THREE.ShapeGeometry(arch(.78, 1.75, .6)); const q = new THREE.Mesh(g, i % 1 ? dark : glass); const a = i * Math.PI / 4; q.rotation.y = a; q.position.set(Math.sin(a) * 1.57, H + .75, Math.cos(a) * 1.57); T.add(q); }
  const prof = [[0, 0], [1.42, 0], [1.72, .35], [1.8, .85], [1.66, 1.35], [1.25, 1.85], [.7, 2.2], [.3, 2.42], [.1, 2.75], [0, 2.8]].map(p => new THREE.Vector2(p[0], p[1]));
  const dome = new THREE.Mesh(new THREE.LatheGeometry(new THREE.SplineCurve(prof).getPoints(50), 48), gold); dome.position.y = H + 3.2; dome.castShadow = true; T.add(dome);
  { const r = new THREE.Mesh(new THREE.CylinderGeometry(.05, .07, 1.5, 8), gold); r.position.y = H + 6.6; T.add(r); const b = new THREE.Mesh(new THREE.SphereGeometry(.17, 16, 12), gold); b.position.y = H + 6.4; T.add(b); const c = new THREE.Mesh(new THREE.TorusGeometry(.25, .055, 8, 24, 4.6), gold); c.position.y = H + 7.55; c.rotation.z = 2.4; T.add(c); }
  for (const [a, b] of [[-1, -1], [1, 1], [-1, 1], [1, -1]]) { const h = new THREE.Mesh(new THREE.CylinderGeometry(.34, .09, .6, 20, 1, true), horn); h.position.set(a * (S / 2 - .12), H + .82, b * (S / 2 - .12)); h.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(a, .12, b).normalize()); T.add(h); }
  tb(.95, 2.1, .1, dark, 0, 0, S / 2 - .1);

  // --- DEWAN SOLAT (bumbung ikut satelit, dimensi ikut keratan Wakaf Pahang)
  const Q = new THREE.Group(); const qo = px(735, 635); Q.position.set(qo[0], 0, -qo[1]); Q.rotation.y = -.38; G.add(Q);
  const qb = (a1, a2, b1, b2, h, m) => { const q = new THREE.Mesh(new THREE.BoxGeometry(a2 - a1, h, b2 - b1), m); q.position.set((a1 + a2) / 2, h / 2, -(b1 + b2) / 2); q.castShadow = q.receiveShadow = true; Q.add(q); };
  function hip(a1, a2, b1, b2, y, h, m, inset) { // bumbung limas, rabung ikut sisi panjang
    const w = a2 - a1, d = b2 - b1, al = w > d, s = inset ?? Math.min(w, d) / 2; const cx = (a1 + a2) / 2, cz = -(b1 + b2) / 2;
    const A = [a1, y, -b1], B = [a2, y, -b1], C = [a2, y, -b2], D = [a1, y, -b2], R1 = al ? [a1 + s, y + h, cz] : [cx, y + h, -b1 - s], R2 = al ? [a2 - s, y + h, cz] : [cx, y + h, -b2 + s];
    const tri = al ? [[A, B, R2], [A, R2, R1], [C, D, R1], [C, R1, R2], [B, C, R2], [D, A, R1]] : [[B, C, R2], [B, R2, R1], [D, A, R1], [D, R1, R2], [A, B, R1], [C, D, R2]];
    const v = [], uv = []; for (const t of tri) { const horX = Math.abs(t[1][0] - t[0][0]) > Math.abs(t[1][2] - t[0][2]); for (const p of t) { v.push(...p); uv.push(horX ? p[0] : p[2], p[1]); } }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.computeVertexNormals(); const q = new THREE.Mesh(g, m); q.castShadow = q.receiveShadow = true; Q.add(q);
  }
  qb(-15, 0, -1, 19, 3.6, wallG); qb(-16, -1, -14, -3, 3.6, wallG); qb(-1, 17.5, -9, 19, 3.6, wallG); qb(4, 12, -17.5, -9, 2.9, wallG);
  { // bumbung utama: perabung ikut arah kiblat, hujung segi tiga menghadap parkir
    const a1 = -9, a2 = 20, b1 = -11, b2 = 22, y = 3.5, h = 4.4, m = (b1 + b2) / 2, v = [], uv = [];
    for (const q of [[[a1, b1, y], [a2, b1, y], [a2, m, y + h]], [[a1, b1, y], [a2, m, y + h], [a1, m, y + h]], [[a2, b2, y], [a1, b2, y], [a1, m, y + h]], [[a2, b2, y], [a1, m, y + h], [a2, m, y + h]]]) for (const p of q) { v.push(p[0], p[2], -p[1]); uv.push(p[0], p[1]); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.computeVertexNormals(); const q = new THREE.Mesh(g, teal); q.castShadow = q.receiveShadow = true; Q.add(q);
    const t = new THREE.BufferGeometry(); t.setAttribute('position', new THREE.Float32BufferAttribute([19, y, -b1 - 1, 19, y, -b2 + 1, 19, y + h - .2, -m], 3)); t.computeVertexNormals(); wallG.side = THREE.DoubleSide; Q.add(new THREE.Mesh(t, wallG));
    for (const sg of [-1, 1]) { const L = Math.hypot((b2 - b1) / 2, h), f = new THREE.Mesh(new THREE.BoxGeometry(.18, .32, L), sg > 0 ? std('#c9a62c') : tealD); f.position.set(a2, y + h / 2, -(m + sg * (b2 - b1) / 4)); f.rotation.x = -sg * Math.atan2(h, (b2 - b1) / 2); Q.add(f); }
    const lt = new THREE.Mesh(rib(new THREE.BoxGeometry(8.6, .12, 21)), tealD); lt.position.set(22.6, 3.15, -10); lt.rotation.z = -.13; lt.castShadow = true; Q.add(lt); for (const b of [0, 5, 10, 15, 20]) { const c = new THREE.Mesh(new THREE.CylinderGeometry(.09, .09, 2.6, 8), white); c.position.set(26.4, 1.3, -b); Q.add(c); }
    const mk = (a, b, w) => { const c = new THREE.Mesh(new THREE.ConeGeometry(w / 1.42, 1.7, 4, 1, true), tent); c.rotation.y = Math.PI / 4; c.position.set(a, 3.25, -b); c.castShadow = true; Q.add(c); for (const i of [-1, 1]) for (const j of [-1, 1]) { const l = new THREE.Mesh(new THREE.CylinderGeometry(.04, .04, 2.4, 6), fence); l.position.set(a + i * w * .47, 1.2, -b + j * w * .47); Q.add(l); } };
    mk(-12.5, -20.5, 6); mk(-6.5, -20.5, 6); const ct = new THREE.Mesh(new THREE.BoxGeometry(3.4, 2.6, 8), cream); ct.position.set(.6, 1.3, 20.5); ct.castShadow = true; Q.add(ct);
    const tk = new THREE.Mesh(new THREE.CylinderGeometry(.7, .7, 1.5, 16), fence); tk.position.set(8, 6, 14); Q.add(tk);
  }
  hip(-17, 0, -3, 21, 3.5, 3.6, lime); hip(-18, 1, -16, -2.5, 3.4, 3, tealD); { const e = new THREE.Mesh(rib(new THREE.BoxGeometry(11.5, .12, 9)), teal); e.position.set(8, 3.05, 14.6); e.rotation.x = .13; e.castShadow = true; Q.add(e); const e2 = new THREE.Mesh(rib(new THREE.BoxGeometry(11.5, .12, 7)), tealD); e2.position.set(8.4, 2.6, 22.6); e2.rotation.x = .06; e2.castShadow = true; Q.add(e2); } hip(27, 48, 13, 18, 2.4, .6, teal);
  for (const [a, b] of [[-17, -15], [-17, -9], [-17, -3], [-11, -15.4], [-5, -15.4], [0, -15.4], [3, -25], [13, -25], [3, -17], [20, 6.5], [33, 6.5], [33, 14]]) { const q = new THREE.Mesh(new THREE.CylinderGeometry(.11, .11, 3.4, 8), white); q.position.set(a, 1.7, -b); Q.add(q); }
  const win = (a, b, ry, w = 1.5, h = 1.7) => { const q = new THREE.Mesh(new THREE.PlaneGeometry(w, h), glass); q.position.set(a, 1.85, -b); q.rotation.y = ry; Q.add(q); const f = new THREE.Mesh(new THREE.PlaneGeometry(w + .22, h + .22), white); f.position.copy(q.position); f.rotation.y = ry; f.translateZ(-.015); Q.add(f); };
  for (let i = 0; i < 6; i++) win(-15.03, 1 + i * 3, -Math.PI / 2); for (let i = 0; i < 4; i++) win(-14 + i * 3.3, -14.03, 0); for (let i = 0; i < 4; i++) win(-16.03, -12.5 + i * 2.8, -Math.PI / 2, 1.4); for (let i = 0; i < 6; i++) win(17.54, -7 + i * 4, Math.PI / 2); for (let i = 0; i < 2; i++) win(5.5 + i * 4, -17.53, 0); win(1.5, -9.03, 0); win(14.5, -9.03, 0);
  const people = [];
  // bangunan utara
  const brick = std('#8d5a48');
  const shed = (p, w, d, m, h = 3.3) => { const [x, n] = px(...p); box(w - .8, h, d - .8, brick, x, 0, n, -.36); const sh = new THREE.Shape([new THREE.Vector2(-d / 2, 0), new THREE.Vector2(d / 2, 0), new THREE.Vector2(0, 1.7)]), g = new THREE.ExtrudeGeometry(sh, { depth: w, bevelEnabled: false }); g.translate(0, 0, -w / 2); g.rotateY(Math.PI / 2); add(g, m, x, h, n, -.36); };
  shed([1000, 520], 47, 9, red); shed([1010, 455], 47, 8.5, cream, 3.6); shed([1010, 385], 50, 7, cream, 3.2); shed([680, 380], 17, 9, blueR); shed([675, 300], 18, 9, cream); shed([775, 370], 8, 18, cream);
  // gelanggang futsal
  { const [x, n] = px(985, 905); const c = new THREE.Group(); c.position.set(x, 0, -n); c.rotation.y = -.25; G.add(c); const pl = (w, d, m, y) => { const q = new THREE.Mesh(new THREE.PlaneGeometry(w, d), m); q.rotation.x = -Math.PI / 2; q.position.y = y; q.receiveShadow = true; c.add(q); }; pl(17.5, 28, std('#f0b51a', {}, { ground: 1 }), .08); pl(14.5, 25, std('#47a35e', {}, { ground: 1 }), .12); pl(14.5, .14, paint, .16); for (const z of [-12.4, 12.4]) { for (const xx of [-1.5, 1.5]) { const q = new THREE.Mesh(new THREE.CylinderGeometry(.05, .05, 2, 6), white); q.position.set(xx, 1, z); c.add(q); } const q = new THREE.Mesh(new THREE.BoxGeometry(3.1, .1, .1), white); q.position.set(0, 2, z); c.add(q); } }

  // --- jalan sebenar daripada OSM
  const segs = []; for (const w of osm.ways) { if (w.k === 'canal') continue; for (let i = 1; i < w.p.length; i++) segs.push([...w.p[i - 1], ...w.p[i], w.k]); }
  const dSeg = (x, y, s) => { const dx = s[2] - s[0], dy = s[3] - s[1], t = Math.max(0, Math.min(1, ((x - s[0]) * dx + (y - s[1]) * dy) / (dx * dx + dy * dy || 1))); return Math.hypot(x - s[0] - t * dx, y - s[1] - t * dy); };
  const dRoad = (x, y) => { let m = 1e9; for (const s of segs) m = Math.min(m, dSeg(x, y, s) - (s[4] === 'trunk' ? 6 : 0)); return m; };
  for (const w of osm.ways) if (w.k !== 'canal') ribbon(w.p, w.k === 'trunk' ? 9.6 : w.k === 'residential' ? 6 : 7.5, asphalt, w.k === 'trunk' ? .07 : .045);
  const trunks = osm.ways.filter(w => w.k === 'trunk');
  for (const w of trunks) for (let i = 1; i < w.p.length; i++) { const [a, b] = [w.p[i - 1], w.p[i]], L = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = (b[0] - a[0]) / L, uy = (b[1] - a[1]) / L; for (let s = 0; s < L; s += 9) ribbon([[a[0] + ux * s, a[1] + uy * s], [a[0] + ux * (s + 3.5), a[1] + uy * (s + 3.5)]], .16, paint, .11); for (const o of [-4.2, 4.2]) ribbon([[a[0] - uy * o, a[1] + ux * o], [b[0] - uy * o, b[1] + ux * o]], .16, paint, .11); }

  // --- Sungai Belat (dijejak daripada satelit) dan parit
  const rp = (a, b) => [(a - 745) * 2, (640 - b) * 2];
  const R1 = smooth([[885, 40], [905, 150], [910, 220], [895, 290], [850, 350], [812, 400], [812, 450], [835, 505], [880, 530], [915, 510], [940, 440], [960, 370], [1000, 320], [1060, 370], [1110, 430], [1160, 400], [1180, 330], [1150, 260], [1160, 210], [1250, 185], [1380, 140], [1430, 190], [1420, 260], [1280, 370], [1260, 420], [1310, 460], [1430, 460], [1560, 380]].map(p => rp(...p)), 260);
  ribbon(R1, 62, std('#6d5a3c', {}, { ground: 1 }), .0); ribbon(R1, 46, water, .06);
  for (const w of osm.ways) if (w.k === 'canal') ribbon(w.p, 9, water, .0);
  ribbon([px(1060, 160), px(1200, 180), px(1330, 240), px(1500, 280)], 14, water, .02); ribbon([px(70, 480), px(110, 270), px(180, 40)], 5, water, .02);
  const dRiver = (x, y) => { let m = 1e9; for (let i = 0; i < R1.length; i += 2) m = Math.min(m, Math.hypot(x - R1[i][0], y - R1[i][1])); return m; };

  // --- rumah teres
  const inPoly = (x, y, P) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) if ((P[i][1] > y) !== (P[j][1] > y) && x < (P[j][0] - P[i][0]) * (y - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) c = !c; return c; };
  const EST = [[728, 648], [770, 630], [1000, 665], [1150, 700], [1120, 850], [1100, 900], [1015, 985], [830, 920], [700, 895], [690, 780], [705, 720]].map(p => rp(...p)), EST2 = [[355, 805], [515, 805], [515, 960], [735, 985], [560, 1080], [350, 1160], [235, 1080], [355, 1040]].map(p => rp(...p));
  const COMP = [px(400, 330), px(1235, 440), px(1090, 1095), px(330, 960)], occ = new Set(), H1 = [];
  for (const w of osm.ways) { if (w.k !== 'residential' && w.k !== 'unclassified') continue; for (let i = 1; i < w.p.length; i++) { const [a, b] = [w.p[i - 1], w.p[i]], L = Math.hypot(b[0] - a[0], b[1] - a[1]); if (L < 14) continue; const ux = (b[0] - a[0]) / L, uy = (b[1] - a[1]) / L, r = Math.atan2(uy, ux); let c = 0; for (let s = 5; s < L - 4; s += (++c % 2 ? 7.2 : 10.4)) for (const o of [-13, 13]) { const x = a[0] + ux * s - uy * o, y = a[1] + uy * s + ux * o; if (!(inPoly(x, y, EST) || inPoly(x, y, EST2)) || inPoly(x, y, COMP) || dRoad(x, y) < 9.5) continue; const k = Math.round(x / 6.4) + ',' + Math.round(y / 6.4); if (occ.has(k)) continue; occ.add(k); H1.push([x, y, r, rnd(), o > 0 ? 1 : -1]); } } }
  { const M = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), C = new THREE.Color(), one = new THREE.Vector3(1, 1, 1);
    const wg = new THREE.BoxGeometry(7, 3.1, 13); wg.translate(0, 1.55, 0); const rs = new THREE.Shape([new THREE.Vector2(-7.4, 0), new THREE.Vector2(7.4, 0), new THREE.Vector2(0, 2.5)]); const rg = new THREE.ExtrudeGeometry(rs, { depth: 7.2, bevelEnabled: false }); rg.translate(0, 3.05, -3.6); rg.rotateY(Math.PI / 2);
    const wi = new THREE.InstancedMesh(wg, std('#fff'), H1.length), tileR = std('#fff', { roughness: .85, map: tex(64, 64, (g, w, h) => { g.fillStyle = '#fff'; g.fillRect(0, 0, w, h); for (let i = 0; i < 4; i++) { g.fillStyle = 'rgba(0,0,0,.3)'; g.fillRect(0, i * 16, w, 4); g.fillStyle = 'rgba(0,0,0,.14)'; g.fillRect(i * 16, 0, 3, h); } noise(g, w, h, 160, .25); }, .7, .7) }), ri = new THREE.InstancedMesh(rg, tileR, H1.length), cg = new THREE.BoxGeometry(7.2, .2, .4), pg = new THREE.BoxGeometry(6.6, .12, 4.4), dg = new THREE.BoxGeometry(4.6, 1.9, .1); cg.translate(0, 5.58, 0); pg.rotateX(.1); pg.translate(0, 2.75, 8.4); dg.translate(0, 1.2, 6.52); const ci = new THREE.InstancedMesh(cg, std('#fff'), H1.length), pi = new THREE.InstancedMesh(pg, std('#fff'), H1.length), di = new THREE.InstancedMesh(dg, dark, H1.length); const rc = ['#6b4f47', '#74574b', '#5f4b45', '#7d5a4c', '#8f3a36', '#6d5850', '#665049', '#a04a34'], wc = ['#e9e2d2', '#dcd3bd', '#e8d3b0', '#cfd8d2'];
    H1.forEach((h, i) => { M.compose(new THREE.Vector3(h[0], h[3] * .25, -h[1]), q.setFromAxisAngle(up, h[2] + (h[4] > 0 ? 0 : Math.PI)), one); for (const z of [ci, pi, di]) z.setMatrixAt(i, M); ci.setColorAt(i, C.set(h[3] > .4 ? '#a8443a' : '#7a5a50')); pi.setColorAt(i, C.set(['#a3303a', '#8a8d92', '#6b4f47', '#3d6c9e', '#b0483a', '#75757a'][Math.floor(h[3] * 613) % 6])); wi.setMatrixAt(i, M); ri.setMatrixAt(i, M); wi.setColorAt(i, C.set(wc[Math.floor(h[3] * 4)])); ri.setColorAt(i, C.set(rc[Math.floor(h[3] * 977) % 8])); });
    for (const m of [wi, ri, ci, pi, di]) { m.castShadow = m.receiveShadow = true; m.frustumCulled = false; G.add(m); } }
  // stesen minyak & kedai di simpang
  box(16, .6, 12, std('#e8c62e'), 5, 5, 95, -.25); box(24, 4, 9, white, 24, 0, 100, 1.32); for (const [x, n] of [[-1, 92], [11, 98]]) box(.5, 5, .5, white, x, 0, n);

  // --- pokok
  const blob = (r, y, x, z, s) => { const g = new THREE.IcosahedronGeometry(r, 1), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const f = .82 + .34 * Math.abs(Math.sin(p.getX(i) * 7.1 + p.getY(i) * 5.3 + p.getZ(i) * 9.7 + s)); p.setXYZ(i, p.getX(i) * f + x, p.getY(i) * f * .82 + y, p.getZ(i) * f + z); } g.computeVertexNormals(); return g; };
  const crown = mergeGeometries([blob(2.6, 6.4, 0, 0, 1), blob(1.9, 5.4, 1.7, .6, 2), blob(1.8, 5.7, -1.5, -1, 3), blob(1.6, 7.6, .4, -.8, 4)]), trunk = new THREE.CylinderGeometry(.16, .3, 5, 6); trunk.translate(0, 2.5, 0);
  const frond = (() => { const P = [], n = 13; for (let i = 0; i < n; i++) { const a = i / n * 6.283 + (i % 2) * .2, el = .25 + (i % 3) * .28, v = [], ix = []; for (let j = 0; j <= 7; j++) { const t = j / 7, r = t * 3.5, y = 7 + Math.sin(el) * r * 1.1 - t * t * 2.9, w = .42 * Math.sin(Math.PI * Math.min(1, t * .9 + .12)); v.push(Math.cos(a) * r - Math.sin(a) * w, y - .18, Math.sin(a) * r + Math.cos(a) * w, Math.cos(a) * r, y, Math.sin(a) * r, Math.cos(a) * r + Math.sin(a) * w, y - .18, Math.sin(a) * r - Math.cos(a) * w); if (j) { const k = j * 3; ix.push(k - 3, k, k - 2, k, k + 1, k - 2, k - 2, k + 1, k - 1, k + 1, k + 2, k - 1); } } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setIndex(ix); g.computeVertexNormals(); P.push(g); } return mergeGeometries(P); })(), ptr = new THREE.CylinderGeometry(.14, .24, 7, 7); ptr.translate(0, 3.5, 0);
  const leaf = std('#fff', { roughness: .9 }), bark = std('#6b5a48'), pal = std('#5f8c34', { roughness: .6, side: THREE.DoubleSide });
  const inst = (list, parts, cols) => { const M = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), C = new THREE.Color(); for (const [g, m, tint] of parts) { const im = new THREE.InstancedMesh(g, m, list.length); list.forEach((t, i) => { M.compose(new THREE.Vector3(t[0], 0, -t[1]), q.setFromAxisAngle(up, t[3] * 6.28), new THREE.Vector3(t[2], t[2] * (.85 + t[3] * .35), t[2])); im.setMatrixAt(i, M); if (tint) im.setColorAt(i, C.set(cols[Math.floor(t[3] * 991) % cols.length])); }); im.castShadow = im.receiveShadow = true; im.frustumCulled = false; G.add(im); } };
  const TR = [], far = [];
  for (let i = 0; i < 90000 && TR.length < 17000; i++) { const r = 60 + Math.pow(rnd(), 1.15) * 1500, a = rnd() * 6.283, x = Math.cos(a) * r, y = Math.sin(a) * r; if (inPoly(x, y, EST) || inPoly(x, y, EST2) || inPoly(x, y, COMP) || dRiver(x, y) < 33) continue; const near = r < 420; if (dRoad(x, y) < 13 || (x > -105 && x < -50 && y > -110 && y < -28)) continue; if (x > -20 && x < 60 && y > 78 && y < 120) continue; TR.push([x, y, (near ? 1.15 : 1.6) * (.8 + rnd() * .75), rnd()]); }
  inst(TR, [[crown, leaf, 1], [trunk, bark]], ['#3f6a2c', '#4d7a33', '#355c28', '#587f38', '#2f5427']);
  const PL = [px(560, 960), px(625, 935), px(745, 965), px(980, 1040), px(1110, 800), px(480, 250), px(520, 220), px(670, 225), px(1160, 330), px(1230, 340), px(505, 775), px(350, 980), px(310, 1060), px(1040, 1110), px(800, 1050), px(600, 745)].map(p => [...p, .75 + rnd() * .45, rnd()]); PL[10][2] = .5; PL[15][2] = .45;
  for (let i = 0; i < 2600 && PL.length < 150; i++) { const [x, y] = [-60 + rnd() * 560, -330 + rnd() * 330], d = dRoad(x, y); if (inPoly(x, y, EST) && !inPoly(x, y, COMP) && d > 4.6 && d < 6.4) PL.push([x, y, .5 + rnd() * .5, rnd()]); }
  inst(PL, [[frond, pal], [ptr, bark]], ['#fff']);
  inst([[...px(1070, 680), 1.25, .3], [...px(570, 465), .6, .6], [...px(745, 968), .7, .5]], [[crown, leaf, 1], [trunk, bark]], ['#4d7a33', '#587f38']);

  // --- kereta, tiang, orang
  const ex = (pts, w) => { const g = new THREE.ExtrudeGeometry(new THREE.Shape(pts.map(p => new THREE.Vector2(...p))), { depth: w, bevelEnabled: true, bevelSize: .05, bevelThickness: .06, bevelSegments: 2 }); g.translate(0, 0, -w / 2); return g; };
  const carB = ex([[-2.05, .32], [2.05, .32], [2.12, .72], [1.95, .92], [1.05, 1.02], [.45, 1.5], [-1.15, 1.52], [-1.75, 1.08], [-2.08, .98]], 1.56), wh = [[-1.3, .8], [1.3, .8], [-1.3, -.8], [1.3, -.8]].map(([x, z]) => { const g = new THREE.CylinderGeometry(.33, .33, .2, 16); g.rotateX(Math.PI / 2); g.translate(x, .33, z); return g.toNonIndexed(); });
  const carT = mergeGeometries([ex([[.92, 1.03], [.42, 1.43], [-1.08, 1.45], [-1.55, 1.06]], 1.62), (() => { const g = new THREE.PlaneGeometry(1.35, .62); g.rotateY(Math.PI / 2); g.rotateZ(.9); g.translate(.83, 1.31, 0); return g.toNonIndexed(); })(), ...wh]); const CR = [];
  trunks.forEach((w, wi) => { for (let i = 1; i < w.p.length; i++) { const [a, b] = [w.p[i - 1], w.p[i]], L = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = (b[0] - a[0]) / L, uy = (b[1] - a[1]) / L; for (let s = 8 + rnd() * 30; s < L; s += 24 + rnd() * 60) { const o = rnd() > .5 ? 2 : -2; CR.push([a[0] + ux * s - uy * o, a[1] + uy * s + ux * o, Math.atan2(uy, ux)]); } } });
  for (const i of [2, 3, 5, 6, 9, 12, 13, 17]) { const t = i / 24, a = px(490 - 66 * t, 432 + 370 * t); CR.push([a[0] + 1.6, a[1] - 1.2, -.6]); } for (let i = 0; i < 90; i++) { const w = osm.ways.filter(z => z.k === 'residential' && z.p.length > 1)[Math.floor(rnd() * 60)]; if (!w) continue; const a = w.p[0], b = w.p[1], L = Math.hypot(b[0] - a[0], b[1] - a[1]), t = rnd(), ux = (b[0] - a[0]) / L, uy = (b[1] - a[1]) / L; if (L > 25) CR.push([a[0] + ux * L * t - uy * 2.3, a[1] + uy * L * t + ux * 2.3, Math.atan2(uy, ux)]); } for (let i = 0; i < 8; i++) CR.push([...px(840 + i * 13, 775 + i * 17 - 30), .75]); for (let i = 0; i < 5; i++) CR.push([...px(640 + i * 6, 800 + i * 21), -.15]); for (let i = 0; i < 9; i++) CR.push([...px(1088 - i * 11, 790 + i * 0 - 45 - i * 4), 1.3]); for (let i = 0; i < 4; i++) CR.push([...px(930 - i * 9, 830 + i * 36), .1]);
  for (const p of [[505, 895], [680, 940], [825, 975], [1070, 805]]) { const [x, n] = px(...p); const c = new THREE.Mesh(new THREE.ConeGeometry(2.3, 1.2, 4), std('#b9532d')); c.rotation.y = .5; c.position.set(x, 2.9, -n); c.castShadow = true; G.add(c); for (const i of [-1, 1]) for (const j of [-1, 1]) box(.12, 2.4, .12, white, x + i * 1.2, 0, n + j * 1.2); }
  { const M = new THREE.Matrix4(), C = new THREE.Color(), cols = ['#e8e8ea', '#c9ccd0', '#26282c', '#8c1f22', '#2f4f86', '#e8e8ea', '#6b6e73']; const a = new THREE.InstancedMesh(carB, std('#fff', { roughness: .25, metalness: .4 }), CR.length), b = new THREE.InstancedMesh(carT, dark, CR.length); CR.forEach((c, i) => { M.makeRotationY(c[2]); M.setPosition(c[0], .05, -c[1]); a.setMatrixAt(i, M); b.setMatrixAt(i, M); a.setColorAt(i, C.set(cols[i % 7])); }); for (const m of [a, b]) { m.castShadow = true; m.frustumCulled = false; G.add(m); } G.userData.cars = CR; }
  const pole = std('#4b4038'); for (const p of [[430, 560], [405, 760], [350, 960]]) { const [x, n] = px(...p); box(.24, 8.5, .24, pole, x, 0, n); }
  for (let i = -6; i < 9; i++) { const n = -200 + (i + 6) * 34, x = -83 + (n) * .2577; box(.16, 9, .16, fence, x, 0, n); box(3.4, .1, .16, fence, x, 9, n); }
  const shirt = ['#e9e4d8', '#3a5a7a', '#6d8b57', '#7a3b3b', '#dfe6ea', '#4a4a55'].map(c => std(c)), skin = std('#a9794f'), umb = ['#b23a34', '#2f6d6a', '#d59a2a', '#35507e'].map(c => std(c, { side: THREE.DoubleSide }));
  const PP = [[508, 800], [530, 800], [545, 792], [572, 780], [600, 772], [460, 770], [452, 795], [640, 742], [655, 735], [585, 800]];
  const umbG = new THREE.Group(); G.add(umbG);
  PP.forEach((p, i) => { const [x, n] = px(...p), g = new THREE.Group(); g.position.set(x, 0, -n); g.rotation.y = -1 + i; G.add(g); const body = new THREE.Mesh(new THREE.CapsuleGeometry(.23, .62, 4, 10), shirt[i % 6]); body.position.y = 1.08; const leg = new THREE.Mesh(new THREE.CylinderGeometry(.2, .17, .78, 10), shirt[(i + 3) % 6]); leg.position.y = .4; const hd = new THREE.Mesh(new THREE.SphereGeometry(.14, 14, 10), skin); hd.position.y = 1.72; const cap = new THREE.Mesh(new THREE.CylinderGeometry(.125, .14, .1, 14), white); cap.position.y = 1.83; for (const m of [body, leg, hd, cap]) { m.castShadow = true; g.add(m); } const u = new THREE.Mesh(new THREE.ConeGeometry(.72, .32, 10, 1, true), umb[i % 4]); u.position.set(x + .1, 2.2, -n); u.castShadow = true; umbG.add(u); });
  // gunung/rabung jauh
  return { G, umbG, gravel, asphalt, water, glass, lamp };
}
export const glass = dual(new THREE.MeshStandardMaterial({ color: '#1c2a33', roughness: .15, metalness: .3, emissive: '#ffb45a', emissiveIntensity: 0, side: THREE.DoubleSide }));
export const lamp = dual(new THREE.MeshStandardMaterial({ color: '#fff2d2', emissive: '#ffc46b', emissiveIntensity: 0 }));
