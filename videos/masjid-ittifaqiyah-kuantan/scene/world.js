// Dunia 3D Masjid Ittifaqiyah, Taman Seri Inderapura, Kuantan.
// Unit = meter. x = timur, y = atas, z = -utara. Asal = 3.75345 N, 103.26255 E.
import * as THREE from 'three';
import { mosque } from './mosque.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { MIN, U, std, dual, bbDepth, bbPre } from './mats.js';
import { cars, motor, palm } from './props.js';
export { MIN, U };
const px = (a, b) => [(a - 790) * 0.148, (650 - b) * 0.148]; // piksel satelit -> meter
let seed = 7; export const rnd = () => ((seed = (seed * 16807) % 2147483647) - 1) / 2147483646;
function tex(w, h, f, rx = 1, ry = 1) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
const rib = g => { g.computeBoundingBox(); const b = g.boundingBox, u = g.attributes.uv, p = g.attributes.position; for (let i = 0; i < u.count; i++) u.setXY(i, p.getX(i), p.getZ(i)); return g; };
const noise = (g, w, h, n, a) => { for (let i = 0; i < n; i++) { g.fillStyle = `rgba(${rnd() > .5 ? '255,255,255' : '0,0,0'},${rnd() * a})`; g.fillRect(rnd() * w, rnd() * h, 1 + rnd() * 3, 1 + rnd() * 3); } };

export function build(scene, osm, ukur, AT) {
  const G = new THREE.Group(); scene.add(G);
  const add = (geo, mat, x, y, n, r = 0, parent = G) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, -n); m.rotation.y = r; m.castShadow = m.receiveShadow = true; parent.add(m); return m; };
  const box = (w, h, d, mat, x, y, n, r = 0, p = G) => add(new THREE.BoxGeometry(w, h, d), mat, x, y + h / 2, n, r, p);

  // --- bahan
  const PL_ = { pbr: 'plastered_wall_04', s: 1.6, dirt: .55, ns: .7 };
  const white = std('#e9e6de', { roughness: .72 }, PL_), grey = std('#8f8881', {}, PL_), gold = std('#d9962a', { metalness: 1, roughness: .2 }, { clean: 1, noao: 1 }), dark = std('#141a1e', { roughness: .4 });
  const tile = std('#ffffff', { roughness: .2, metalness: 0, map: tex(512, 1024, (g, w, h) => { g.fillStyle = '#c3cede'; g.fillRect(0, 0, w, h); for (let y = 0; y < 64; y++) for (let x = 0; x < 32; x++) { const v = rnd(), q = rnd() > .9 ? 1.25 : 1; g.fillStyle = `rgb(${(34 + v * 30) * q},${(88 + v * 34) * q},${(172 + v * 44) * q})`; g.fillRect(x * 16 + 1, y * 16 + 1, 14, 14); } }, 1 / 3.6, 1 / 7.2) }, { dirt: .25 });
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
  const gnd = new THREE.PlaneGeometry(9000, 9000); gnd.rotateX(-Math.PI / 2); const ua = gnd.attributes.uv; for (let i = 0; i < ua.count; i++) ua.setXY(i, ua.getX(i) * 9000, ua.getY(i) * 9000);
  const gm = add(gnd, grass, 0, -.3, 0); gm.castShadow = false;

  // --- kawasan masjid (dijejak daripada satelit)
  flat([px(440, 395), px(560, 440), px(1205, 520), px(1075, 1070), px(455, 912), px(395, 800)], gravel, .0);
  const road = (a, b, w, y = .05) => ribbon([a, b], w, asphalt, y);
  road(px(520, 385), px(395, 1000), 13.5); road(px(395, 1000), px(330, 1300), 6);
  road(px(420, 935), px(1090, 1085), 6, .06);
  for (let i = 0; i < 24; i++) { const t = i / 24, a = px(478 - 66 * t, 420 + 370 * t), b = px(556 - 66 * t, 430 + 370 * t); ribbon([a, [a[0] + 4.4, a[1] - 3]], .13, paint, .09); ribbon([b, [b[0] - 4.2, b[1] - 3.6]], .13, paint, .09); }
  const wallTan = std('#b9a47c', {}, PL_), pil = std('#a34a28', {}, PL_), fence = std('#aeb4b8', { metalness: .6, roughness: .45 }), granite = std('#0e0e12', { roughness: .12 }, { clean: 1 });
  function fenceLine(a, b, skipPil) {
    const [x1, y1] = a, [x2, y2] = b, L = Math.hypot(x2 - x1, y2 - y1), r = Math.atan2(y2 - y1, x2 - x1), mx = (x1 + x2) / 2, my = (y1 + y2) / 2;
    box(L, .75, .18, wallTan, mx, 0, my, r); box(L, .06, .06, fence, mx, 1.75, my, r); box(L, .06, .06, fence, mx, .95, my, r);
    const n = Math.floor(L / .32), im = new THREE.InstancedMesh(new THREE.BoxGeometry(.035, 1, .035), fence, n), M = new THREE.Matrix4(); for (let i = 0; i < n; i++) { const t = i / n; im.setMatrixAt(i, M.makeTranslation(x1 + (x2 - x1) * t, 1.3, -(y1 + (y2 - y1) * t))); } G.add(im);
    if (!skipPil) for (let i = 0; i <= L / 3.2; i++) { const t = i * 3.2 / L; box(.38, 1.95, .38, pil, x1 + (x2 - x1) * t, 0, y1 + (y2 - y1) * t, r); }
  }
  fenceLine(px(568, 445), px(498, 772)); fenceLine(px(477.5, 845), px(457, 912), 1); fenceLine(px(457, 912), px(1072, 1068)); fenceLine(px(1072, 1068), px(1200, 530));
  // bebendul hitam putih
  const kb = std('#d8d6ce', {}, PL_), kk = std('#1b1b1d', {}, PL_); for (let i = 0; i < 52; i++) { const t = i / 52, p = px(560 - 66 * t, 445 + 310 * t); box(.25, .22, .92, i % 2 ? kb : kk, p[0] - .9, 0, p[1], -.21); }
  for (let i = 0; i < 14; i++) { const t = i / 14, p = px(474 - 23 * t, 820 + 90 * t); box(.25, .22, .92, i % 2 ? kb : kk, p[0], 0, p[1], -.255); }
  // papan tanda granit di pintu masuk
  { const g = new THREE.Group(); const [sx, sn] = px(480.7, 833.5); g.position.set(sx, 0, -sn); g.rotation.y = -1.829; G.add(g);
    const sign = std('#fff', { roughness: .25, map: tex(1024, 512, (c, w, h) => { c.fillStyle = '#131317'; c.fillRect(0, 0, w, h); noise(c, w, h, 900, .12); c.fillStyle = '#d8a93c'; c.textAlign = 'center'; c.font = '700 150px "Noto Naskh Arabic","DejaVu Sans",serif'; c.direction = 'rtl'; c.fillText('مسجد اتفاقية', w / 2, 190); c.direction = 'ltr'; c.font = '700 66px "DejaVu Sans"'; c.fillText('TAMAN SERI INDERAPURA', w / 2, 330); c.fillText('25150 KUANTAN PAHANG', w / 2, 420); }) });
    const m = new THREE.Mesh(new THREE.BoxGeometry(2.9, 1.6, .24), [granite, granite, granite, granite, sign, granite]); m.position.y = .95; m.castShadow = true; g.add(m);
    const post = (g, s) => { const p = new THREE.Mesh(new THREE.BoxGeometry(.46, 1.95, .46), granite); p.castShadow = true; p.position.set(s, .975, 0); g.add(p); const l = new THREE.Mesh(new THREE.BoxGeometry(.34, .26, .34), lamp); l.position.set(s, 2.08, 0); g.add(l); }; post(g, -1.65); post(g, 1.65);
    const q = new THREE.Group(), [qx, qn] = px(497, 777); q.position.set(qx, 0, -qn); q.rotation.y = -1.829; G.add(q); post(q, 0); }

  // --- masjid dan bangunan sekeliling: diukur daripada rakaman dron
  mosque({ G, T: ukur.titik, MIN, m: { white, grey, gold, dark, tile }, box, std, corr, tex, noise, glass, lamp, px });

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
  ribbon(R1, 62, std('#5d4d34', {}, { ground: 1, pbr: 'leafy_grass', s: 3 }), .0); ribbon(R1, 46, water, .06);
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
    const wi = new THREE.InstancedMesh(wg, std('#fff', {}, PL_), H1.length), tileR = std('#fff', { roughness: .85 }, { pbr: 'roof_tiles_14', s: 2.4, ns: 1.2 }), ri = new THREE.InstancedMesh(rg, tileR, H1.length), cg = new THREE.BoxGeometry(7.2, .2, .4), pg = new THREE.BoxGeometry(6.6, .12, 4.4), dg = new THREE.BoxGeometry(4.6, 1.9, .1); cg.translate(0, 5.58, 0); pg.rotateX(.1); pg.translate(0, 2.75, 8.4); dg.translate(0, 1.2, 6.52); const ci = new THREE.InstancedMesh(cg, std('#fff'), H1.length), pi = new THREE.InstancedMesh(pg, std('#fff'), H1.length), di = new THREE.InstancedMesh(dg, dark, H1.length); const rc = ['#5b443c', '#644b40', '#51413c', '#6b4d41', '#7d2f2b', '#5e4c44', '#57453e', '#8f3f2b'], wc = ['#e9e2d2', '#dcd3bd', '#e8d3b0', '#cfd8d2'];
    H1.forEach((h, i) => { M.compose(new THREE.Vector3(h[0], h[3] * .25, -h[1]), q.setFromAxisAngle(up, h[2] + (h[4] > 0 ? 0 : Math.PI)), one); for (const z of [ci, pi, di]) z.setMatrixAt(i, M); ci.setColorAt(i, C.set(h[3] > .4 ? '#7d2f28' : '#5f4840')); pi.setColorAt(i, C.set(['#a3303a', '#8a8d92', '#6b4f47', '#4d6579', '#8e4034', '#75757a'][Math.floor(h[3] * 613) % 6])); wi.setMatrixAt(i, M); ri.setMatrixAt(i, M); wi.setColorAt(i, C.set(wc[Math.floor(h[3] * 4)])); ri.setColorAt(i, C.set(rc[Math.floor(h[3] * 977) % 8])); });
    for (const m of [wi, ri, ci, pi, di]) { m.castShadow = m.receiveShadow = true; m.frustumCulled = false; G.add(m); } }
  // stesen minyak & kedai di simpang
  box(16, .6, 12, std('#e8c62e'), 5, 5, 95, -.25); box(24, 4, 9, white, 24, 0, 100, 1.32); for (const [x, n] of [[-1, 92], [11, 98]]) box(.5, 5, .5, white, x, 0, n);

  // --- pokok
  const bark = std('#7a6a58', {}, { pbr: 'palm_tree_bark', s: 1.4 }), pal = std('#4c6a26', { roughness: .5, side: THREE.DoubleSide }, { leaf: 1, clean: 1, noao: 1 }), quad = new THREE.PlaneGeometry(2, 2);
  const inst = (list, parts, cols) => { const M = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), C = new THREE.Color(); for (const [g, m, tint, dep] of parts) { const im = new THREE.InstancedMesh(g, m, list.length); list.forEach((t, i) => { M.compose(new THREE.Vector3(t[0], t[4] || 0, -t[1]), q.setFromAxisAngle(up, dep ? 0 : t[3] * 6.28), new THREE.Vector3(t[2], t[2] * (dep ? 1 : .85 + t[3] * .35), t[2])); im.setMatrixAt(i, M); if (tint) { C.set(cols[Math.floor(t[3] * 991) % cols.length]); im.setColorAt(i, C.multiplyScalar(tint)); } }); im.castShadow = true; im.receiveShadow = !dep; if (dep) im.customDepthMaterial = dep; im.frustumCulled = false; im.userData.k = 'veg'; G.add(im); } };
  const BB = Object.fromEntries(Object.entries({ jacaranda_tree: [19.47, 15.517, 9.734], island_tree_02: [3.407, 2.927, 1.703], searsia_lucida: [2.339, 1.335, 1.169] }).map(([k, [h, r, cy]]) => { const b = { ...AT[k], r, cy, h }; return [k, { h, m: std('#fff', { roughness: .62, side: THREE.DoubleSide, depthFunc: THREE.EqualDepth, depthWrite: false }, { bb: b }), d: bbDepth(b), p: bbPre(b) }]; }));
  const LEAF = ['#a9cf8c', '#93bf80', '#b9d68c', '#86b478', '#9ec680', '#c6d48e'];
  // list: [x, utara, tinggi pokok m, rawak]
  const trees = (kind, list, k) => { const b = BB[kind]; inst(list.map(t => [t[0], t[1], t[2] / b.h, t[3], -.15]), [[quad, b.m, k, b.d]], LEAF); const im = G.children[G.children.length - 1], pr = new THREE.InstancedMesh(quad, b.p, list.length); pr.instanceMatrix = im.instanceMatrix; pr.frustumCulled = false; pr.userData.k = 'vegp'; im.renderOrder = 3; pr.renderOrder = 1; im.userData.pr = pr; G.add(pr); };
  const vn2 = (x, y) => { const h = (i, j) => { const q = Math.sin(i * 127.1 + j * 311.7) * 43758.5453; return q - Math.floor(q); }, i = Math.floor(x), j = Math.floor(y), u = x - i, v = y - j; return (h(i, j) * (1 - u) + h(i + 1, j) * u) * (1 - v) + (h(i, j + 1) * (1 - u) + h(i + 1, j + 1) * u) * v; }, TR = [];
  for (let i = 0; i < 90000 && TR.length < 21000; i++) { const r = 60 + Math.pow(rnd(), 1.15) * 1500, a = rnd() * 6.283, x = Math.cos(a) * r, y = Math.sin(a) * r; if (inPoly(x, y, EST) || inPoly(x, y, EST2) || inPoly(x, y, COMP) || dRiver(x, y) < 33) continue; const near = r < 420; if (dRoad(x, y) < 13 || (x > -105 && x < -50 && y > -110 && y < -28)) continue; if (x > -20 && x < 60 && y > 78 && y < 120) continue; if (x > -30 && x < 150 && y > 40 && y < 105 && rnd() > .22) continue; if (x < -48 && x > -72 && y > -130 && y < 130) continue; TR.push([x, y, (near ? 10 : 13) * (.8 + rnd() * .75), rnd()]); }
  trees('jacaranda_tree', TR.filter(t => t[3] < .62), 2.5); trees('island_tree_02', TR.filter(t => t[3] >= .62), 2.6);
  // semak samun: tebing lebuh raya, belakang masjid dan bawah hutan
  const SH = []; for (let i = 0; i < 60000 && SH.length < 5200; i++) { const r = 45 + Math.pow(rnd(), 1.3) * 330, a = rnd() * 6.283, x = Math.cos(a) * r, y = Math.sin(a) * r; if (inPoly(x, y, EST) || inPoly(x, y, EST2) || inPoly(x, y, COMP) || dRoad(x, y) < 7.5 || (x > -20 && x < 60 && y > 82 && y < 116)) continue; if (vn2(x * .05, y * .05) < .47) continue; SH.push([x, y, 1.1 + rnd() * 2.6, rnd()]); }
  for (let i = 0; i < 260; i++) { const t = rnd(), a = px(470 - 60 * t, 420 + 370 * t); SH.push([a[0] - 2 - rnd() * 7, a[1], .5 + rnd() * 1.3, rnd()]); }
  for (let i = 0; i < 150; i++) { const x = 8 + rnd() * 60, y = 49 - x * .28 + rnd() * 9; SH.push([x, y + 4, 1 + rnd() * 2.4, rnd()]); }
  trees('searsia_lucida', SH, 1.35);
  const PL = [px(560, 960), px(625, 935), px(745, 965), px(980, 1040), px(1110, 800), px(480, 250), px(520, 220), px(670, 225), px(1160, 330), px(1230, 340), px(505, 775), px(350, 980), px(310, 1060), px(1040, 1110), px(800, 1050)].map(p => [...p, .75 + rnd() * .45, rnd()]); PL[10][2] = .5;
  for (let i = 0; i < 2600 && PL.length < 150; i++) { const [x, y] = [-60 + rnd() * 560, -330 + rnd() * 330], d = dRoad(x, y); if (inPoly(x, y, EST) && !inPoly(x, y, COMP) && d > 4.6 && d < 6.4) PL.push([x, y, .5 + rnd() * .5, rnd()]); }
  { const P = palm(rnd); inst(PL, [[P.leaf, pal, 1.5], [P.trunk, bark], [P.nuts, std('#8a7a35', { roughness: .5 }, { noao: 1 })]], ['#ffffff', '#e6f0c8', '#fff3c0']); }
  trees('jacaranda_tree', [[...px(1070, 680), 9.5, .3], [...px(570, 465), 4.6, .5]], 3.6); trees('island_tree_02', [[...px(1190, 500), 7, .4]], 3.4);

  // --- kereta, tiang, orang
  const CR = [], CH = [[trunks[0]], [trunks[2], trunks[3], trunks[1]]].map(ws => { const p = [], at = new Map(); let L = 0; for (const w of ws) { at.set(w, L); for (let i = 0; i < w.p.length; i++) { if (i) L += Math.hypot(w.p[i][0] - w.p[i - 1][0], w.p[i][1] - w.p[i - 1][1]); if (i || !p.length) p.push([...w.p[i], L]); } } return { p, L, at }; }), MOV = []; // kereta di lebuh raya bergerak
  trunks.forEach((w, wi) => { const ch = CH.find(c => c.at.has(w)); let s0 = ch.at.get(w); for (let i = 1; i < w.p.length; i++) { const [a, b] = [w.p[i - 1], w.p[i]], L = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = (b[0] - a[0]) / L, uy = (b[1] - a[1]) / L; for (let s = 8 + rnd() * 30; s < L; s += 24 + rnd() * 60) { const o = rnd() > .5 ? 2 : -2; CR.push([a[0] + ux * s - uy * o, a[1] + uy * s + ux * o, Math.atan2(uy, ux), , , , { ch, s: s0 + s, o }]); } s0 += L; } });
  for (let i = 0; i < 90; i++) { const w = osm.ways.filter(z => z.k === 'residential' && z.p.length > 1)[Math.floor(rnd() * 60)]; if (!w) continue; const a = w.p[0], b = w.p[1], L = Math.hypot(b[0] - a[0], b[1] - a[1]), t = rnd(), ux = (b[0] - a[0]) / L, uy = (b[1] - a[1]) / L; if (L > 25) CR.push([a[0] + ux * L * t - uy * 2.3, a[1] + uy * L * t + ux * 2.3, Math.atan2(uy, ux)]); } for (const k of ukur.kereta) if (k[0] > -46 || k[1] > -19) CR.push([k[0], k[1], k[2], k[3], k[0] === 17.05 && 4, .025]); // kereta yang sedang lalu di pintu masuk dibuang
  const instK = (list, geo, mat, cols, k) => { const M = new THREE.Matrix4(), C = new THREE.Color(), im = new THREE.InstancedMesh(geo, mat, list.length); list.forEach((c, i) => { M.makeRotationY(c[2]); M.setPosition(c[0], c[5] ?? .07, -c[1]); im.setMatrixAt(i, M); if (cols) im.setColorAt(i, C.set(c[3] || cols[i % cols.length])); }); im.castShadow = im.receiveShadow = true; im.frustumCulled = false; im.userData.k = k; if (list[0] && list[0][6]) { im.castShadow = false; MOV.push([im, list]); } G.add(im); };
  { const cols = ['#dcdcdc', '#a9adb1', '#1d1f22', '#7a1518', '#24406f', '#e2e2e2', '#54575b'], A = { noao: 1, clean: 1 }, mt = { paint: std('#fff', { roughness: .36, metalness: .05, envMapIntensity: 1 }, A), glass: std('#0b1013', { roughness: .06, metalness: .1, envMapIntensity: 1.5 }, A), dark: std('#17181a', { roughness: .75 }, A), red: std('#7d0d0d', { roughness: .2 }, A), lampu: std('#c9ccd0', { roughness: .22, metalness: .7 }, A) };
    { const bt = tex(128, 64, (c, w, h) => { const f = c.createImageData(w, h); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const u = Math.abs(x / (w - 1) * 2 - 1), v = Math.abs(y / (h - 1) * 2 - 1), q = (a, k) => { const z = Math.min(1, Math.max(0, (1 - a) / k)); return z * z * (3 - 2 * z); }, i = (y * w + x) * 4; f.data[i] = f.data[i + 1] = f.data[i + 2] = 255 * q(u, .28) * q(v, .45); f.data[i + 3] = 255; } c.putImageData(f, 0, 0); }); // bayang sentuh di bawah kereta
      const pg = new THREE.PlaneGeometry(5.2, 2.5).rotateX(-Math.PI / 2), sm = new THREE.MeshBasicMaterial({ color: '#000', alphaMap: bt, transparent: true, opacity: .72, depthWrite: false, fog: false, polygonOffset: true, polygonOffsetFactor: -5, polygonOffsetUnits: -5 }); for (const f of [c => !c[6], c => c[6]]) instK(CR.filter(f), pg, sm, 0, 'car'); }
    cars().forEach((g, t) => { const list = CR.map((c, i) => [c[0], c[1], c[2] + (i * 7 % 3 === 0 && !c[6] ? Math.PI : 0), c[3] || cols[i % 7], c[4] || (i * 5 + (i >> 1)) % 5, c[5], c[6]]).filter(c => (c[4] < 2 ? 0 : c[4] < 4 ? 1 : 2) === t); if (!list.length) return; for (const k in g) for (const f of [c => !c[6], c => c[6]]) { const l2 = list.filter(f); if (l2.length) instK(l2, g[k], mt[k], k === 'paint' ? cols : 0, 'car'); } }); }
  // motosikal di bangsal dan tepi dewan (dilihat dalam rakaman, bilangan dan jarak dianggar)
  { const g = motor(), Ls = [], T = ukur.titik, row = (a, b, n, r) => { for (let i = 0; i < n; i++) if (rnd() > .12) { const t = (i + .5) / n; Ls.push([a[0] + (b[0] - a[0]) * t + (rnd() - .5) * .15, a[1] + (b[1] - a[1]) * t + (rnd() - .5) * .3, r + (rnd() - .5) * .25]); } }, th = Math.atan2(T.ms3[1] - T.ms2[1], T.ms3[0] - T.ms2[0]) + Math.PI / 2;
    const off = (p, dx, dy) => [p[0] + dx, p[1] + dy]; row(off(T.ms6, 1.2, .9), off(T.ms4, -.5, 1.1), 24, th); row(off(T.pd1, .8, 1.5), off(T.pd4, 0, 3), 20, th + .1); row(off(T.pd1, .6, -.2), off(T.pd4, -.6, .8), 18, th + Math.PI); row(off(T.crSW, 3, -1.4), off(T.crSE, -14, -1.4), 34, th + Math.PI);
    instK(Ls, g.dark, std('#16171a', { roughness: .6, metalness: .2 }, { noao: 1, clean: 1 }), 0, 'car2'); instK(Ls.map(l => [...l, ['#20242a', '#8a1a1c', '#23406e', '#c9cbce', '#30343a', '#1f5a4a'][Math.floor(rnd() * 6)]]), g.paint, std('#fff', { roughness: .3 }, { noao: 1, clean: 1 }), ['#fff'], 'car2'); }
  const pole = std('#5a4c42', {}, { pbr: 'palm_tree_bark', s: 2 }); for (const p of [[430, 560], [405, 760], [350, 960]]) { const [x, n] = px(...p); box(.24, 8.5, .24, pole, x, 0, n); }
  for (let i = -6; i < 9; i++) { const n = -200 + (i + 6) * 34, x = -83 + (n) * .2577; box(.16, 9, .16, fence, x, 0, n); box(3.4, .1, .16, fence, x, 9, n); }
  const drive = t => { const M = new THREE.Matrix4(); for (const [im, list] of MOV) { list.forEach((c, i) => { const { ch, s, o } = c[6], q = (((s + t * (o > 0 ? 19 : 24)) % ch.L) + ch.L) % ch.L; let a = 0, b = ch.p.length - 1; while (b - a > 1) { const m = (a + b) >> 1; ch.p[m][2] <= q ? a = m : b = m; } const A = ch.p[a], B = ch.p[b], l = B[2] - A[2], ux = (B[0] - A[0]) / l, uy = (B[1] - A[1]) / l, d = q - A[2]; M.makeRotationY(Math.atan2(uy, ux)); M.setPosition(A[0] + ux * d - uy * o, .07, -(A[1] + uy * d + ux * o)); im.setMatrixAt(i, M); }); im.instanceMatrix.needsUpdate = true; } };
  G.traverse(o => { if (o.isMesh && o.material.customProgramCacheKey && /"ground":1/.test(o.material.customProgramCacheKey())) o.renderOrder = 2; });
  return { G, glass, lamp, drive };
}
export const glass = dual(new THREE.MeshStandardMaterial({ color: '#10181c', roughness: .08, metalness: 0, envMapIntensity: 1.3, side: THREE.DoubleSide }), { clean: 1 });
export const lamp = dual(new THREE.MeshStandardMaterial({ color: '#d9d2bd', roughness: .4 }), { clean: 1 });
