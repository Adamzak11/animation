// Dunia di sekeliling bangunan: tanah, jalan OSM, air, rumah, bangunan jiran, pokok, kereta. Semua ukuran tapak datang daripada tapak.json.
// Unit = meter. x = timur, y = atas, z = -utara. Asal = lat/lon dalam tapak.json. Bangunan utama: bangunan.js.
import * as THREE from 'three';
import { bina, keTempat, diJalan, SMIN, SMAX } from './bangunan.js';
import { sekitar } from './sekitar.js';
import { MIN, U, TP, std, dual, bbDepth, bbPre, nyala } from './mats.js';
import { lampu } from './lampu.js';
import { cars, motor, palm } from './props.js';
export { MIN, U };
let seed = 7; export const rnd = () => ((seed = (seed * 16807) % 2147483647) - 1) / 2147483646;
function tex(w, h, f, rx = 1, ry = 1) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
const noise = (g, w, h, n, a) => { for (let i = 0; i < n; i++) { g.fillStyle = `rgba(${rnd() > .5 ? '255,255,255' : '0,0,0'},${rnd() * a})`; g.fillRect(rnd() * w, rnd() * h, 1 + rnd() * 3, 1 + rnd() * 3); } };

export function build(scene, osm, ukur, AT) {
  const ROOT = new THREE.Group(), G = new THREE.Group(), TANAH = TP.laut.tanah; scene.add(ROOT); ROOT.add(G); G.position.y = TANAH; // G: segala yang duduk di atas tanah (tanah lebih tinggi daripada air)
  const add = (geo, mat, x, y, n, r = 0, parent = G) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, -n); m.rotation.y = r; m.castShadow = m.receiveShadow = true; parent.add(m); return m; };
  const box = (w, h, d, mat, x, y, n, r = 0, p = G) => add(new THREE.BoxGeometry(w, h, d), mat, x, y + h / 2, n, r, p);

  // --- bahan
  const PL_ = { pbr: 'plastered_wall_04', s: 1.6, dirt: .55, ns: .7 };
  const white = std('#e9e6de', { roughness: .72 }, PL_), grey = std('#8f8881', {}, PL_), gold = std('#d9962a', { metalness: 1, roughness: .2 }, { clean: 1, noao: 1 }), dark = std('#141a1e', { roughness: .4 });
  const corr = (c) => std(c, { roughness: .66, metalness: 0, side: THREE.DoubleSide }, { rib: .2, orto: 'r', pbr: 'concrete_floor_worn_001', s: 7, ns: .15, amt: .7 });
  const asphalt = std('#5a5a5c', { roughness: .95, polygonOffset: true, polygonOffsetFactor: -1 }, { ground: 1, pbr: 'asphalt_02', s: 3.4, pud: 1 });
  const gravel = std('#8d8983', { roughness: 1 }, { ground: 1, pbr: 'gravel_floor_02', s: 2.6, ns: .8, amt: .85, orto: 'g', pud: 1 });
  const grass = std('#59652f', { roughness: 1 }, { ground: 1, pbr: 'leafy_grass', pbr2: 'sparse_grass', s: 3.2, ns: 1.3 });
  const paint = std('#cfccc2', { polygonOffset: true, polygonOffsetFactor: -3 }, { ground: 1, pbr: 'asphalt_02', s: 3.4, amt: .8 });
  const water = std('#5b4a35', { roughness: .1, metalness: .35, normalMap: (() => { const t = tex(256, 256, (g, w, h) => { const im = g.createImageData(w, h), Wv = []; for (let i = 0; i < 26; i++) { const f = 2 + rnd() * 15, a = -.5 + rnd() * 1.6; Wv.push([Math.round(Math.cos(a) * f), Math.round(Math.sin(a) * f), rnd() * 6.28, 1 / (1 + f * .12)]); } for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { let nx = 0, ny = 0; for (const q of Wv) { const c = Math.cos(6.28318 * (q[0] * x / w + q[1] * y / h) + q[2]) * q[3], l = Math.hypot(q[0], q[1]) || 1; nx += c * q[0] / l; ny += c * q[1] / l; } const i = (y * w + x) * 4; im.data[i] = 128 + nx * 13; im.data[i + 1] = 128 + ny * 13; im.data[i + 2] = 235; im.data[i + 3] = 255; } g.putImageData(im, 0, 0); }, .021, .021); t.colorSpace = THREE.NoColorSpace; return t; })(), normalScale: new THREE.Vector2(.4, .4), polygonOffset: true, polygonOffsetFactor: -2 }, { ground: 1, air: 1 });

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
  const inPoly = (x, y, P) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) if ((P[i][1] > y) !== (P[j][1] > y) && x < (P[j][0] - P[i][0]) * (y - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) c = !c; return c; };
  const LD = TP.laut, kering = std('#8f9368', { roughness: 1 }, { ground: 1, pbr: 'leafy_grass', pbr2: 'gravel_floor_02', s: 3.2, ns: 1.1 }), tar = std('#8b8a86', { roughness: 1 }, { ground: 1, pbr: 'concrete_floor_worn_001', s: 5, ns: .6 });
  LD.darat.forEach((P, i) => flat(P, i === 0 ? kering : grass, 0)); for (const P of LD.tar) { const m = flat(P, tar, .015); m.material.polygonOffset = true; m.material.polygonOffsetFactor = -1; }
  const atasDarat = (x, y) => LD.darat.some(P => inPoly(x, y, P));
  const kaw = TP.kawasan; 
  if (TP.pagar) { const wallTan = std('#b9a47c', {}, PL_), rel = std('#aeb4b8', { metalness: .6, roughness: .45 }), til = std('#8d8478', {}, PL_); kaw.forEach((a, i) => { const b = kaw[(i + 1) % kaw.length], L = Math.hypot(b[0] - a[0], b[1] - a[1]), r = Math.atan2(b[1] - a[1], b[0] - a[0]), mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, sela = (TP.pintu || [0]).includes(i); const seg = sela ? [[a, .0, .38], [a, .62, 1]] : [[a, 0, 1]]; for (const [, t0, t1] of seg) { const l = L * (t1 - t0), t = (t0 + t1) / 2, x = a[0] + (b[0] - a[0]) * t, y = a[1] + (b[1] - a[1]) * t; box(l, .75, .18, wallTan, x, 0, y, r); box(l, .06, .06, rel, x, 1.75, y, r); box(l, .06, .06, rel, x, .95, y, r); for (let s = 0; s <= l; s += 3.2) box(.36, 1.95, .36, til, a[0] + (b[0] - a[0]) * (t0 + s / L), 0, a[1] + (b[1] - a[1]) * (t0 + s / L), r); } }); }

  // --- bangunan utama
  const JB = bina({ G: ROOT, ukur, std, dual, tex, TP });

  // --- jalan sebenar daripada OSM. Carian jarak guna petak 40 m supaya bandar padat pun laju
  const segs = [], B = 40, PET = new Map(), taruh = (x0, y0, x1, y1, o) => { for (let i = Math.floor((Math.min(x0, x1) - 26) / B); i <= Math.floor((Math.max(x0, x1) + 26) / B); i++) for (let j = Math.floor((Math.min(y0, y1) - 26) / B); j <= Math.floor((Math.max(y0, y1) + 26) / B); j++) { const k = i + ',' + j; PET.has(k) || PET.set(k, { s: [], b: [] }); (o.p ? PET.get(k).b : PET.get(k).s).push(o); } };
  const LEBAR = { trunk: 9.6, primary: 9, secondary: 8.5, tertiary: 7.5, unclassified: 7.5, residential: 6, service: 4.5 }, BESAR = ['trunk', 'primary'], diDek = p => { const [x, y] = keTempat(...p); if (Math.abs(y) < 96) return Math.abs(x) < 30; for (let s = 90; s < 360; s += 10) for (const g of [-1, 1]) { const q = diJalan(g * s); if (Math.hypot(q.x - x, q.y - y) < 14) return true; } return false; }, jln = osm.ways.filter(w => LEBAR[w.k] && !(w.k === 'primary' && w.p.every(diDek)));
  for (const w of jln) for (let i = 1; i < w.p.length; i++) { const s = [...w.p[i - 1], ...w.p[i], w.k]; segs.push(s); if (Math.max(Math.abs(s[0]), Math.abs(s[1])) < 4000) taruh(s[0], s[1], s[2], s[3], s); }
  const dSeg = (x, y, s) => { const dx = s[2] - s[0], dy = s[3] - s[1], t = Math.max(0, Math.min(1, ((x - s[0]) * dx + (y - s[1]) * dy) / (dx * dx + dy * dy || 1))); return Math.hypot(x - s[0] - t * dx, y - s[1] - t * dy); };
  const dRoad = (x, y) => { let m = 1e9; const c = PET.get(Math.floor(x / B) + ',' + Math.floor(y / B)); if (c) for (const s of c.s) m = Math.min(m, dSeg(x, y, s) - (BESAR.includes(s[4]) ? 6 : 0)); return m; };
  for (const w of jln) ribbon(w.p, LEBAR[w.k], asphalt, w.k === 'trunk' ? .07 : w.k === 'residential' ? .045 : .055);
  const trunks = jln.filter(w => BESAR.includes(w.k));
  for (const w of trunks) for (let i = 1; i < w.p.length; i++) { const [a, b] = [w.p[i - 1], w.p[i]], L = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = (b[0] - a[0]) / L, uy = (b[1] - a[1]) / L; for (let s = 0; s < L; s += 9) ribbon([[a[0] + ux * s, a[1] + uy * s], [a[0] + ux * (s + 3.5), a[1] + uy * (s + 3.5)]], .16, paint, .11); for (const o of [-4.2, 4.2]) ribbon([[a[0] - uy * o, a[1] + ux * o], [b[0] - uy * o, b[1] + ux * o]], .16, paint, .11); }

  // --- air: sungai [{p:[[timur,utara],...], w:lebar}] dalam tapak.json, dan terusan OSM
  const SG = TP.sungai.map(s => ({ p: smooth(s.p, 200), w: s.w })), tebing = std('#5d4d34', {}, { ground: 1, pbr: 'leafy_grass', s: 3 });
  if (0) for (const s of SG) { ribbon(s.p, s.w * 1.35, tebing, .0); ribbon(s.p, s.w, water, .06); } if (0) for (const w of osm.ways) if (w.k === 'canal') ribbon(w.p, 9, water, .0); else if (0) { const p = w.p; ribbon(p, 40, tebing, 0); ribbon(p, 30, water, .06); SG.push({ p, w: 30 }); }
  const dekatAir = (x, y) => SG.some(s => { for (let i = 1; i < s.p.length; i++) if (dSeg(x, y, [...s.p[i - 1], ...s.p[i]]) < s.w * .7) return true; return false; });

  // --- bangunan jiran daripada OSM (kotak ringkas; yang di dalam kawasan sendiri dibuang)
  const dalam = (x, y, list) => list.some(P => inPoly(x, y, P)), JR = osm.ways.filter(w => w.k === 'bina' && w.p.length > 3).filter(w => { const c = w.p.reduce((s, q) => [s[0] + q[0] / w.p.length, s[1] + q[1] / w.p.length], [0, 0]); return !inPoly(...c, kaw) && !TP.buangBangunan.some(q => Math.hypot(q[0] - c[0], q[1] - c[1]) < q[2]); });
  { const wc = TP.gayaRumah.dinding.map(c => std(c, {}, PL_)), atap = std('#8d8a84', { roughness: .9 }, { pbr: 'concrete_floor_worn_001', s: 5 }), tk = std('#1a2126', { roughness: .25 }, { clean: 1, jendela: .6 });
    JR.forEach((w, i) => { const s = new THREE.Shape(w.p.map(q => new THREE.Vector2(...q))), h = w.h || 3.6 + (i * 37 % 10) * .3, g = new THREE.ExtrudeGeometry(s, { depth: h, bevelEnabled: false }); g.rotateX(-Math.PI / 2); add(g, [atap, wc[i % wc.length]], 0, 0, 0); const xs = w.p.map(q => q[0]), ys = w.p.map(q => q[1]); taruh(Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys), w);
      if (h > 6) for (let k = 1; k < w.p.length; k++) { const [a, b] = [w.p[k - 1], w.p[k]], L = Math.hypot(b[0] - a[0], b[1] - a[1]); if (L < 5 || Math.hypot(a[0], a[1]) > 500) continue; for (let z = 1.2; z < h - 1.4; z += 3.3) box(L - 1.4, 1.3, .1, tk, (a[0] + b[0]) / 2, z, (a[1] + b[1]) / 2, Math.atan2(b[1] - a[1], b[0] - a[0])); } }); }
  const jiran = (x, y) => { const c = PET.get(Math.floor(x / B) + ',' + Math.floor(y / B)); return !!c && c.b.some(w => inPoly(x, y, w.p) || w.p.some(q => Math.hypot(q[0] - x, q[1] - y) < 4)); };

  // --- rumah teres sepanjang jalan kediaman, hanya dalam poligon "rumah" (tapak.json)
  const occ = new Set(), H1 = [];
  for (const w of osm.ways) { if (w.k !== 'residential' && w.k !== 'unclassified') continue; for (let i = 1; i < w.p.length; i++) { const [a, b] = [w.p[i - 1], w.p[i]], L = Math.hypot(b[0] - a[0], b[1] - a[1]); if (L < 14) continue; const ux = (b[0] - a[0]) / L, uy = (b[1] - a[1]) / L, r = Math.atan2(uy, ux); let c = 0; for (let s = 5; s < L - 4; s += (++c % 2 ? 7.2 : 10.4)) for (const o of [-13, 13]) { const x = a[0] + ux * s - uy * o, y = a[1] + uy * s + ux * o; if (!dalam(x, y, TP.rumah) || inPoly(x, y, kaw) || jiran(x, y) || dRoad(x, y) < 9.5) continue; const k = Math.round(x / 6.4) + ',' + Math.round(y / 6.4); if (occ.has(k)) continue; occ.add(k); H1.push([x, y, r, rnd(), o > 0 ? 1 : -1]); } } }
  if (H1.length) { const M = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), C = new THREE.Color(), one = new THREE.Vector3(1, 1, 1);
    const wg = new THREE.BoxGeometry(7, 3.1, 13); wg.translate(0, 1.55, 0); const rs = new THREE.Shape([new THREE.Vector2(-7.4, 0), new THREE.Vector2(7.4, 0), new THREE.Vector2(0, 2.5)]); const rg = new THREE.ExtrudeGeometry(rs, { depth: 7.2, bevelEnabled: false }); rg.translate(0, 3.05, -3.6); rg.rotateY(Math.PI / 2);
    const wi = new THREE.InstancedMesh(wg, std('#fff', {}, PL_), H1.length), tileR = std('#fff', { roughness: .85 }, { pbr: 'roof_tiles_14', s: 2.4, ns: 1.2 }), ri = new THREE.InstancedMesh(rg, tileR, H1.length), cg = new THREE.BoxGeometry(7.2, .2, .4), pg = new THREE.BoxGeometry(6.6, .12, 4.4), dg = new THREE.BoxGeometry(4.6, 1.9, .1); cg.translate(0, 5.58, 0); pg.rotateX(.1); pg.translate(0, 2.75, 8.4); dg.translate(0, 1.2, 6.52); const ci = new THREE.InstancedMesh(cg, std('#fff'), H1.length), pi = new THREE.InstancedMesh(pg, std('#fff'), H1.length), di = new THREE.InstancedMesh(dg, std('#1c1d1f', { roughness: .6 }, { noao: 1, jendela: .5 }), H1.length); const rc = TP.gayaRumah.bumbung, wc = TP.gayaRumah.dinding;
    H1.forEach((h, i) => { M.compose(new THREE.Vector3(h[0], h[3] * .25, -h[1]), q.setFromAxisAngle(up, h[2] + (h[4] > 0 ? 0 : Math.PI)), one); for (const z of [ci, pi, di]) z.setMatrixAt(i, M); ci.setColorAt(i, C.set(h[3] > .4 ? '#7d2f28' : '#5f4840')); pi.setColorAt(i, C.set(['#a3303a', '#8a8d92', '#6b4f47', '#4d6579', '#8e4034', '#75757a'][Math.floor(h[3] * 613) % 6])); wi.setMatrixAt(i, M); ri.setMatrixAt(i, M); wi.setColorAt(i, C.set(wc[Math.floor(h[3] * wc.length)])); ri.setColorAt(i, C.set(rc[Math.floor(h[3] * 977) % rc.length])); });
    for (const m of [wi, ri, ci, pi, di]) { m.castShadow = m.receiveShadow = true; m.frustumCulled = false; G.add(m); } }

  // --- pokok
  const bark = std('#7a6a58', {}, { pbr: 'palm_tree_bark', s: 1.4 }), pal = std('#4c6a26', { roughness: .5, side: THREE.DoubleSide }, { leaf: 1, clean: 1, noao: 1 }), quad = new THREE.PlaneGeometry(2, 2);
  const inst = (list, parts, cols) => { const M = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), C = new THREE.Color(); for (const [g, m, tint, dep] of parts) { const im = new THREE.InstancedMesh(g, m, list.length); list.forEach((t, i) => { M.compose(new THREE.Vector3(t[0], t[4] || 0, -t[1]), q.setFromAxisAngle(up, dep ? 0 : t[3] * 6.28), new THREE.Vector3(t[2], t[2] * (dep ? 1 : .85 + t[3] * .35), t[2])); im.setMatrixAt(i, M); if (tint) { C.set(cols[Math.floor(t[3] * 991) % cols.length]); im.setColorAt(i, C.multiplyScalar(tint)); } }); im.castShadow = true; im.receiveShadow = !dep; if (dep) im.customDepthMaterial = dep; im.frustumCulled = false; im.userData.k = 'veg'; G.add(im); } };
  const BB = Object.fromEntries(Object.entries({ jacaranda_tree: [19.47, 15.517, 9.734], island_tree_02: [3.407, 2.927, 1.703], searsia_lucida: [2.339, 1.335, 1.169] }).map(([k, [h, r, cy]]) => { const b = { ...AT[k], r, cy, h }; return [k, { h, m: std('#fff', { roughness: .62, side: THREE.DoubleSide, depthFunc: THREE.EqualDepth, depthWrite: false }, { bb: b }), d: bbDepth(b), p: bbPre(b) }]; }));
  const LEAF = ['#a9cf8c', '#93bf80', '#b9d68c', '#86b478', '#9ec680', '#c6d48e'];
  // list: [x, utara, tinggi pokok m, rawak]
  const trees = (kind, list, k) => { const b = BB[kind]; inst(list.map(t => [t[0], t[1], t[2] / b.h, t[3], -.15]), [[quad, b.m, k, b.d]], LEAF); const im = G.children[G.children.length - 1], pr = new THREE.InstancedMesh(quad, b.p, list.length); pr.instanceMatrix = im.instanceMatrix; pr.frustumCulled = false; pr.userData.k = 'vegp'; im.renderOrder = 3; pr.renderOrder = 1; im.userData.pr = pr; G.add(pr); };
  const vn2 = (x, y) => { const h = (i, j) => { const q = Math.sin(i * 127.1 + j * 311.7) * 43758.5453; return q - Math.floor(q); }, i = Math.floor(x), j = Math.floor(y), u = x - i, v = y - j; return (h(i, j) * (1 - u) + h(i + 1, j) * u) * (1 - v) + (h(i, j + 1) * (1 - u) + h(i + 1, j + 1) * u) * v; };
  const PK = TP.pokok, luar = (x, y) => dalam(x, y, TP.rumah) || inPoly(x, y, kaw) || dalam(x, y, TP.tiadaPokok) || jiran(x, y), TR = [], SH = [];
  for (let i = 0; i < PK.bilangan * 5 && TR.length < PK.bilangan; i++) { const r = PK.mula + Math.pow(rnd(), 1.15) * 1500, a = rnd() * 6.283, x = MIN.x + Math.cos(a) * r, y = MIN.n + Math.sin(a) * r; if (!atasDarat(x, y) || dRoad(x, y) < 9 || luar(x, y) || LD.jarang.some(([k, P]) => inPoly(x, y, P) && rnd() > k)) continue; TR.push([x, y, (r < 420 ? 10 : 13) * (.8 + rnd() * .75), rnd()]); }
  const T1 = TR.filter(t => t[3] < .62), T2 = TR.filter(t => t[3] >= .62); if (T1.length) trees('jacaranda_tree', T1, 1.5); if (T2.length) trees('island_tree_02', T2, 1.55);
  for (let i = 0; i < PK.semak * 12 && SH.length < PK.semak; i++) { const r = PK.mula * .75 + Math.pow(rnd(), 1.3) * 330, a = rnd() * 6.283, x = MIN.x + Math.cos(a) * r, y = MIN.n + Math.sin(a) * r; if (!atasDarat(x, y) || dRoad(x, y) < 7.5 || vn2(x * .05, y * .05) < .47 || luar(x, y) || dekatAir(x, y)) continue; SH.push([x, y, 1.1 + rnd() * 2.6, rnd()]); }
  if (SH.length) trees('searsia_lucida', SH, .95);
  const PL = PK.palmaTetap.map(p => [p[0], p[1], p[2] || .75 + rnd() * .45, rnd()]); // [timur, utara, skala]
  for (let i = 0; i < 6000 && PL.length < PK.palma; i++) { const x = MIN.x + (rnd() - .5) * 600, y = MIN.n + (rnd() - .5) * 600, d = dRoad(x, y); if (d > 4.6 && d < 6.4 && atasDarat(x, y) && !inPoly(x, y, kaw) && !jiran(x, y)) PL.push([x, y, .5 + rnd() * .5, rnd()]); }
  if (PL.length) { const P = palm(rnd); inst(PL, [[P.leaf, pal, 1.5], [P.trunk, bark], [P.nuts, std('#8a7a35', { roughness: .5 }, { noao: 1 })]], ['#ffffff', '#e6f0c8', '#fff3c0']); }

  // --- kereta
  const sama = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]) < 1, rantai = ws => { const sisa = new Set(ws), out = []; for (const w of ws) { if (!sisa.delete(w)) continue; const c = [w]; for (let go = true; go;) { go = false; for (const v of sisa) if (sama(v.p[0], c[c.length - 1].p.at(-1))) { c.push(v); sisa.delete(v); go = true; break; } else if (sama(v.p.at(-1), c[0].p[0])) { c.unshift(v); sisa.delete(v); go = true; break; } } out.push(c); } return out; }; // sambung potongan jalan yang sama
  const CR = [], CH = rantai(trunks).map(ws => { const p = [], at = new Map(); let L = 0; for (const w of ws) { at.set(w, L); for (let i = 0; i < w.p.length; i++) { if (i) L += Math.hypot(w.p[i][0] - w.p[i - 1][0], w.p[i][1] - w.p[i - 1][1]); if (i || !p.length) p.push([...w.p[i], L]); } } return { p, L, at }; }), MOV = []; // kereta di lebuh raya bergerak
  trunks.forEach((w, wi) => { const ch = CH.find(c => c.at.has(w)); let s0 = ch.at.get(w); for (let i = 1; i < w.p.length; i++) { const [a, b] = [w.p[i - 1], w.p[i]], L = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = (b[0] - a[0]) / L, uy = (b[1] - a[1]) / L; for (let s = 8 + rnd() * 30; s < L; s += 24 + rnd() * 60) { const o = rnd() > .5 ? 2 : -2; CR.push([a[0] + ux * s - uy * o, a[1] + uy * s + ux * o, Math.atan2(uy, ux), , , , { ch, s: s0 + s, o }]); } s0 += L; } });
  for (let i = 0; i < 90; i++) { const w = osm.ways.filter(z => z.k === 'residential' && z.p.length > 1)[Math.floor(rnd() * 80)]; if (!w) continue; const a = w.p[0], b = w.p[1], L = Math.hypot(b[0] - a[0], b[1] - a[1]), t = rnd(), ux = (b[0] - a[0]) / L, uy = (b[1] - a[1]) / L; if (L > 25) CR.push([a[0] + ux * L * t - uy * 2.3, a[1] + uy * L * t + ux * 2.3, Math.atan2(uy, ux)]); } for (const k of ukur.kereta || []) CR.push([k[0], k[1], k[2], k[3], k[4], .025]); // [timur, utara, arah rad, warna, jenis 0-1 hatch, 2-3 sedan, 4 MPV]
  const instK = (list, geo, mat, cols, k) => { const M = new THREE.Matrix4(), C = new THREE.Color(), im = new THREE.InstancedMesh(geo, mat, list.length); list.forEach((c, i) => { M.makeRotationY(c[2]); M.setPosition(c[0], c[5] ?? .07, -c[1]); im.setMatrixAt(i, M); if (cols) im.setColorAt(i, C.set(c[3] || cols[i % cols.length])); }); im.castShadow = im.receiveShadow = true; im.frustumCulled = false; im.userData.k = k; if (list[0] && list[0][6]) { im.castShadow = false; MOV.push([im, list]); } G.add(im); };
  if (CR.length) { const cols = ['#dcdcdc', '#a9adb1', '#1d1f22', '#7a1518', '#24406f', '#e2e2e2', '#54575b'], A = { noao: 1, clean: 1 }, mt = { paint: std('#fff', { roughness: .36, metalness: .05, envMapIntensity: 1 }, A), glass: std('#0b1013', { roughness: .06, metalness: .1, envMapIntensity: 1.5 }, A), dark: std('#17181a', { roughness: .75 }, A), red: nyala(std('#7d0d0d', { roughness: .2 }, A), '#ff1206', 5, 60), lampu: nyala(std('#c9ccd0', { roughness: .22, metalness: .7 }, A), '#fff0d8', 7, 60) };
    { const bt = tex(128, 64, (c, w, h) => { const f = c.createImageData(w, h); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const u = Math.abs(x / (w - 1) * 2 - 1), v = Math.abs(y / (h - 1) * 2 - 1), q = (a, k) => { const z = Math.min(1, Math.max(0, (1 - a) / k)); return z * z * (3 - 2 * z); }, i = (y * w + x) * 4; f.data[i] = f.data[i + 1] = f.data[i + 2] = 255 * q(u, .28) * q(v, .45); f.data[i + 3] = 255; } c.putImageData(f, 0, 0); }); // bayang sentuh di bawah kereta
      const pg = new THREE.PlaneGeometry(5.2, 2.5).rotateX(-Math.PI / 2), sm = new THREE.MeshBasicMaterial({ color: '#000', alphaMap: bt, transparent: true, opacity: .72, depthWrite: false, fog: false, polygonOffset: true, polygonOffsetFactor: -5, polygonOffsetUnits: -5 }); for (const f of [c => !c[6], c => c[6]]) instK(CR.filter(f), pg, sm, 0, 'car'); }
    cars().forEach((g, t) => { const list = CR.map((c, i) => [c[0], c[1], c[2] + (i * 7 % 3 === 0 && !c[6] ? Math.PI : 0), c[3] || cols[i % 7], c[4] || (i * 5 + (i >> 1)) % 5, c[5], c[6]]).filter(c => (c[4] < 2 ? 0 : c[4] < 4 ? 1 : 2) === t); if (!list.length) return; for (const k in g) for (const f of [c => !c[6], c => c[6]]) { const l2 = list.filter(f); if (l2.length) instK(l2, g[k], mt[k], k === 'paint' ? cols : 0, 'car'); } }); }
  // motosikal: [timur, utara, arah] dalam ukur.json "motosikal"
  if (ukur.motosikal?.length) { const g = motor(), Ls = ukur.motosikal; instK(Ls, g.dark, std('#16171a', { roughness: .6, metalness: .2 }, { noao: 1, clean: 1 }), 0, 'car2'); instK(Ls.map(l => [l[0], l[1], l[2], ['#20242a', '#8a1a1c', '#23406e', '#c9cbce', '#30343a', '#1f5a4a'][Math.floor(rnd() * 6)]]), g.paint, std('#fff', { roughness: .3 }, { noao: 1, clean: 1 }), ['#fff'], 'car2'); }
  const drive = t => { const M = new THREE.Matrix4(); for (const [im, list] of MOV) { list.forEach((c, i) => { const { ch, s, o } = c[6], q = (((s + t * (o > 0 ? 19 : 24)) % ch.L) + ch.L) % ch.L; let a = 0, b = ch.p.length - 1; while (b - a > 1) { const m = (a + b) >> 1; ch.p[m][2] <= q ? a = m : b = m; } const A = ch.p[a], B = ch.p[b], l = B[2] - A[2], ux = (B[0] - A[0]) / l, uy = (B[1] - A[1]) / l, d = q - A[2]; M.makeRotationY(Math.atan2(uy, ux)); M.setPosition(A[0] + ux * d - uy * o, .07, -(A[1] + uy * d + ux * o)); im.setMatrixAt(i, M); }); im.instanceMatrix.needsUpdate = true; } };
  const SK = sekitar({ ROOT, G, TP, U, std, tex, rnd, add, inPoly, TANAH }), drive2 = (t, b = 0) => { drive(t); SK.gerak(t); JB.angkat(b); };
  const LM = lampu({ ROOT, TP, U, std, jalan: jln, TANAH, atasDarat, rumah: H1, bot: SK.bot }); console.log('langit lampu', LM.bilangan.join(' '));
  ROOT.traverse(o => { if (o.isMesh && o.material.customProgramCacheKey && /"ground":1/.test(o.material.customProgramCacheKey())) o.renderOrder = 2; });
  return { G: ROOT, glass, lamp, drive: drive2, JB, SK };
}
export const glass = dual(new THREE.MeshStandardMaterial({ color: '#10181c', roughness: .08, metalness: 0, envMapIntensity: 1.3, side: THREE.DoubleSide }), { clean: 1 });
export const lamp = dual(new THREE.MeshStandardMaterial({ color: '#d9d2bd', roughness: .4 }), { clean: 1 });
