// Masjid dan bangunan dalam kawasan, dibina terus daripada titik ukuran dron (data/ukur.json).
// Titik: [timur, utara, tinggi] dalam meter.
import * as THREE from 'three';
export function mosque({ G, T, MIN, m, box, std, corr, tex, noise, glass, lamp, px }) {
  const { white, grey, gold, dark, tile } = m, P = k => typeof k === 'string' ? T[k] : k;
  const lerp = (a, b, t) => P(a).map((v, i) => v + (P(b)[i] - v) * t), up = (k, d) => { const p = P(k); return [p[0], p[1], p[2] + d]; };
  const mesh = (g, mat, par = G) => { const q = new THREE.Mesh(g, mat); q.castShadow = q.receiveShadow = true; par.add(q); return q; };
  // satu satah daripada titik; alur zink turun ikut cerun
  function poly(ks, mat, lift = 0) {
    const p = ks.map(P), tri = THREE.ShapeUtils.triangulateShape(p.map(q => new THREE.Vector2(q[0], q[1])), []), v = [], uv = [], n = new THREE.Vector3();
    for (let i = 0; i < p.length; i++) { const a = p[i], b = p[(i + 1) % p.length]; n.x += (a[1] - b[1]) * (a[2] + b[2]); n.y += (a[2] - b[2]) * (a[0] + b[0]); n.z += (a[0] - b[0]) * (a[1] + b[1]); }
    if (n.z < 0) n.negate(); n.normalize(); const h = new THREE.Vector2(-n.y, n.x); if (h.length() < .02) h.set(1, 0); h.normalize();
    for (const t of tri) { const [a, b, c] = t.map(i => p[i]), cw = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) < 0; for (const q of cw ? [a, c, b] : [a, b, c]) { v.push(q[0], q[2] + lift, -q[1]); uv.push(q[0] * h.x + q[1] * h.y, q[2]); } }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.computeVertexNormals(); return mesh(g, mat);
  }
  const quad = (a, b, z0, z1a, z1b, mat) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([a[0], z0, -a[1], b[0], z0, -b[1], b[0], z1b, -b[1], a[0], z0, -a[1], b[0], z1b, -b[1], a[0], z1a, -a[1]], 3)); const L = Math.hypot(a[0] - b[0], a[1] - b[1]); g.setAttribute('uv', new THREE.Float32BufferAttribute([0, 0, L, 0, L, z1b, 0, 0, L, z1b, 0, z1a], 2)); g.computeVertexNormals(); return mesh(g, mat); };
  // dinding di bawah bumbung, masuk sedikit dari tepi
  const walls = (ks, mat, inset = .5, drop = .12) => { const p = ks.map(P), cx = p.reduce((s, q) => s + q[0], 0) / p.length, cy = p.reduce((s, q) => s + q[1], 0) / p.length, q = p.map(a => { const d = Math.hypot(a[0] - cx, a[1] - cy), k = 1 - inset / d; return [cx + (a[0] - cx) * k, cy + (a[1] - cy) * k, a[2] - drop]; }); q.forEach((a, i) => { const b = q[(i + 1) % q.length]; quad(a, b, 0, a[2], b[2], mat); }); return q; };
  const bar = (a, b, w, h, mat) => { a = P(a); b = P(b); const A = new THREE.Vector3(a[0], a[2], -a[1]), B = new THREE.Vector3(b[0], b[2], -b[1]), L = A.distanceTo(B), g = new THREE.BoxGeometry(w, h, L), q = mesh(g, mat); q.position.copy(A).add(B).multiplyScalar(.5); q.lookAt(B); return q; };
  const post = (p, h, mat = white, r = .09) => { const q = mesh(new THREE.CylinderGeometry(r, r, h, 10), mat); q.position.set(p[0], h / 2, -p[1]); return q; };
  const wall2 = m => { m.side = THREE.DoubleSide; return m; };

  const dk = (c, k = .8) => corr('#' + new THREE.Color(c).multiplyScalar(k).getHexString());
  const teal = dk('#5a827c'), green = dk('#5c8b6f'), tealD = dk('#11806d'), tealB = dk('#2b9c86'), must = dk('#b39a2a'), olive = dk('#8f8636'), lite = dk('#639a74'), red = dk('#a81d38'), silver = dk('#b9c0cc'), silver2 = dk('#c4d0e2'), cream = dk('#d8d1bf'), blue = dk('#1f62c4'), rust = std('#85786a', { side: THREE.DoubleSide }, { pbr: 'concrete_floor_worn_001', s: 3, orto: 'r' });
  const PL = { pbr: 'plastered_wall_04', s: 1.6, dirt: .6, ns: .7 }, oliveW = wall2(std('#6b643c', {}, PL)), creamW = wall2(std('#c4bba4', {}, PL)), brick = wall2(std('#7c4335', {}, { pbr: 'brick_wall_10', s: 1.5, dirt: .3 })), yellow = std('#c79a24', {}, PL), gut = std('#cfd2d2', { roughness: .45 }), tealP = std('#1b6a72', { roughness: .5 }), steel = std('#b9bec2', { metalness: .9, roughness: .3 });

  // --- MENARA: lebar 3.45 m, badan 14 m, hujung kubah 18.3 m
  const S = 3.45, H = 14, TW = new THREE.Group(); TW.position.set(MIN.x, 0, -MIN.n); TW.rotation.y = Math.PI / 3; G.add(TW);
  const tb = (w, h, d, mt, x, y, z) => { const q = mesh(new THREE.BoxGeometry(w, h, d), mt, TW); q.position.set(x, y + h / 2, z); return q; };
  const arch = (w, h, tip) => { const s = new THREE.Shape(); s.moveTo(-w / 2, 0); s.lineTo(w / 2, 0); s.lineTo(w / 2, h - tip); s.quadraticCurveTo(w / 2 - .05 * w, h - tip * .45, 0, h); s.quadraticCurveTo(-w / 2 + .05 * w, h - tip * .45, -w / 2, h - tip); return s; };
  const pw = .66; tb(S - .4, H - .05, S - .4, grey, 0, 0, 0); for (const a of [-1, 1]) for (const b of [-1, 1]) tb(pw, H + .28, pw, white, a * (S - pw) / 2, 0, b * (S - pw) / 2);
  for (let i = 0; i < 4; i++) { const w = S - 2 * pw, g = new THREE.ExtrudeGeometry(arch(w - .04, H - .55, 2.5), { depth: .1, bevelEnabled: false }), q = mesh(g, tile, TW), r = i * Math.PI / 2, d = S / 2 - .22; q.rotation.y = r; q.position.set(Math.sin(r) * d, .05, Math.cos(r) * d); const c = tb(w, .3, .3, white, 0, 0, 0); c.rotation.y = r; c.position.set(Math.sin(r) * (S / 2 - .17), H - .12, Math.cos(r) * (S / 2 - .17)); }
  tb(S - .2, .12, S - .2, rust, 0, H - .02, 0);
  const oct = (r1, r2, h, mt, y) => { const q = mesh(new THREE.CylinderGeometry(r1, r2, h, 8), mt, TW); q.position.y = y + h / 2; q.rotation.y = Math.PI / 8; return q; };
  oct(1.26, 1.3, 1.95, white, H + .08); oct(1.5, 1.4, .2, white, H + 2);
  for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4, q = new THREE.Mesh(new THREE.ShapeGeometry(arch(.62, 1.42, .55)), glass); q.rotation.y = a; q.position.set(Math.sin(a) * 1.215, H + .3, Math.cos(a) * 1.215); TW.add(q); }
  const prof = [[1.02, 0], [1.04, .16], [1.0, .2], [1.2, .42], [1.3, .75], [1.24, 1.08], [1.02, 1.38], [.7, 1.6], [.4, 1.74], [.2, 1.92], [.06, 2.12], [0, 2.14]].map(p => new THREE.Vector2(...p));
  const dome = mesh(new THREE.LatheGeometry(new THREE.SplineCurve(prof).getPoints(64), 64), gold, TW); dome.position.y = H + 2.16;
  { const y = H + 4.25, a = mesh(new THREE.CylinderGeometry(.03, .045, 1.0, 8), gold, TW); a.position.y = y + .45; const b = mesh(new THREE.SphereGeometry(.12, 16, 12), gold, TW); b.position.y = y + .3; const c = mesh(new THREE.TorusGeometry(.17, .035, 8, 24, 4.6), gold, TW); c.position.y = y + 1.1; c.rotation.z = 2.4; }
  const horn = std('#cfccc2', { side: THREE.DoubleSide, roughness: .45 }, { clean: 1 }); for (const [a, b] of [[-1, -1], [1, 1], [-1, 1], [1, -1]]) { const h = mesh(new THREE.CylinderGeometry(.21, .05, .5, 24, 1, true), horn, TW); h.position.set(a * (S / 2 - .1), H + .62, b * (S / 2 - .1)); h.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(a, .1, b).normalize()); }
  { const z = S / 2, r = tb(3.7, .1, 1.35, std('#96512f', { roughness: .6 }, { pbr: 'roof_tiles_14', s: 1.6 }), .1, 3.05, z + .5); r.rotation.x = .2; tb(2.1, 2.9, .12, dark, 0, 0, z - .08); tb(1.3, 1.5, .06, creamW, .1, 1.1, z); tb(.1, 1.7, .1, white, .1, 1, z + .05); for (const x of [-1.6, 1.75]) tb(.08, 2.95, .08, white, x, 0, z + 1.05); }
  poly(['md1', 'md2', 'md3', 'md4'], std('#77777a', {}, { ground: 1, pbr: 'concrete_floor_worn_001', s: 2.5 }), .06); for (const [a, b] of [['md1', 'md2'], ['md2', 'md3'], ['md4', 'md1']]) { bar(up(a, .3), up(b, .3), .22, .6, white); }

  // --- DEWAN SOLAT
  const g2 = lerp('mSE', 'gable', .36);
  poly(['rW', 'V', 'S0', 'S1', 'mSW', 'mSE', g2, 'gable'], teal); poly(['pS', 'S1', 'mSW', 'mSE', g2, 'g1'], green, .03); poly(['V', 'S0', 'S1', 'pS'], tealD, .035);
  poly(['gable', 'mNE', 'nW', 'musA', 'rW'], teal); poly(['musA', 'q1', 'q2', 'rW'], must, .04);
  poly(['nW', 'nNW', 'mW1', 'm2', 'musA'], must); poly(['musA', 'm2', 'rW'], olive); poly(['m2', 'mJ', 'rW'], olive); poly(['m2', 'mW1', 'mW2', 'mJ'], must);
  poly(['wR', 'wNW', 'wSW', 'wAp'], tealB); poly(['wAp', 'wSW', 'wSE'], tealD); poly(['wR', 'wAp', 'wSE', 'V'], tealD); poly(['wR', 'V', 'rW'], tealD);
  const cap = (a, b, c = tealD, w = .26) => bar(up(a, .05), up(b, .05), w, .07, c); cap('rW', 'gable'); cap('wAp', 'wSW'); cap('wAp', 'wSE'); cap('wAp', 'wR'); cap('musA', 'rW', white, .16); cap('musA', 'm2', std('#b8602a'), .12); cap('m2', 'mW1', olive, .2);
  bar(up('gable', -.05), up('gE', -.05), .12, .55, yellow); bar(up('gE', -.1), up('mSE', -.1), .1, .3, green); bar(up('gable', -.1), up('mNE', -.1), .1, .3, gut);
  for (const [a, b] of [['mSW', 'mSE'], ['S1', 'mSW'], ['wSW', 'wSE'], ['wNW', 'wSW'], ['mNE', 'nNW'], ['nNW', 'mW1'], ['mW1', 'mW2']]) bar(up(a, -.12), up(b, -.12), .1, .22, gut);
  // tebar layar hujung timur
  const inE = (p, z) => { p = P(p); return [p[0] - .45, p[1] + .2, z]; }; { const a = inE(g2, 0), b = inE('gable', 0), c = inE('mNE', 0); quad(a, b, 0, P(g2)[2] - .15, P('gable')[2] - .15, oliveW); quad(b, c, 0, P('gable')[2] - .15, P('mNE')[2] - .15, oliveW); }
  // dinding dewan
  const wl = (a, b, z = 3) => quad(P(a), P(b), 0, z, z, oliveW), sE = lerp('mSE', 'mSW', .06), nIn = (k, dx, dy) => { const p = P(k); return [p[0] + dx, p[1] + dy, 3]; };
  const A1 = nIn('mSE', -.9, .9), A2 = inE(g2, 3), A3 = nIn('mSW', 3.2, 1.6), A4 = nIn('wSE', .6, 3.4), A5 = nIn('wSW', 4.6, 4.2), A6 = nIn('wNW', 2.2, -1.4), A7 = nIn('mW1', 1, -.8), A8 = nIn('nNW', .6, -1), A9 = nIn('mNE', -.9, -.8);
  for (const [a, b] of [[A2, A1], [A1, A3], [A3, A4], [A4, A5], [A5, A6], [A6, A7], [A7, A8], [A8, A9]]) wl(a, b, 3.05);
  const face = (a, b, t, w, h, z, mat, out = .05) => { a = P(a); b = P(b); const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy), g = mesh(new THREE.BoxGeometry(w, h, .1), mat); g.position.set(a[0] + dx * t + dy / L * out, z, -(a[1] + dy * t - dx / L * out)); g.rotation.y = Math.atan2(dy, dx); return g; };
  for (const t of [.35, .68]) { face(A1, A2, t, 1.6, 1.35, 1.75, white, .04); face(A1, A2, t, 1.42, 1.18, 1.75, glass, .1); } for (const [t, z] of [[.12, 2], [.86, 2.1], [.96, 1.65]]) { face(A1, A2, t, .95, .7, z, white, .25); }
  for (const t of [.12, .36, .6, .84]) { face(A5, A4, t, 1.7, 1.5, 1.6, glass, .1); }
  for (const [a, b, n] of [['wSW', 'wSE', 5], ['wNW', 'wSW', 4]]) for (let i = 0; i <= n; i++) { const p = lerp(a, b, .02 + .96 * i / n); post([p[0] + .25, p[1] + .25], p[2] - .1, white); } for (const t of [.05, .95]) { const p = lerp('S1', 'mSW', t); post([p[0] + .3, p[1] + .2], p[2] - .1, tealP); }
  // serambi timur
  const l3 = lerp('lNE', 'lNW', .24), l4 = lerp('lSE', 'lSW', .2); poly([l4, l3, 'lNW', 'lSW'], tealD); poly(['lSE', 'lNE', l3, l4], lite); bar(up('lSE', -.08), up('lNE', -.08), .1, .18, gut); bar(up('lSW', -.05), up('lSE', -.05), .1, .16, tealD);
  for (let i = 0; i <= 5; i++) { const p = lerp('lSE', 'lNE', .03 + .94 * i / 5); post([p[0] - .5, p[1] + .1], p[2] - .1, white); }
  // kanopi kecil, kabin besi, bumbung rata
  poly(['canW', 'canN', 'canE', 'canS'], tealD); for (const k of ['canW', 'canN', 'canE', 'canS']) { const c = lerp(lerp('canW', 'canE', .5), k, .92); post(c, P(k)[2] - .1, tealP); }
  poly(['conWN', 'conEN', 'conES', 'conWS'], dk('#a9bdd2', .75)); walls(['conWN', 'conEN', 'conES', 'conWS'], creamW, .25, .05);
  poly(['fl1', 'fl2', 'fl3', 'fl4'], rust); walls(['fl1', 'fl2', 'fl3', 'fl4'], wall2(std('#857a5e', {}, PL)), .15, .05);
  for (const [k, r] of [['tank2', .55], ['tank3', .55]]) { const p = P(k), q = mesh(new THREE.CylinderGeometry(r, r, 1.7, 20), steel); q.rotation.z = Math.PI / 2; q.rotation.y = .45; q.position.set(p[0], p[2] + .1, -p[1]); }
  { const p = P('tower'); box(2, 4.1, 2, std('#2f69b8', {}, PL), p[0], 0, p[1], .5); box(2.9, .18, 2.9, white, p[0], 4.1, p[1], .5); const t = mesh(new THREE.SphereGeometry(.75, 20, 14), steel); t.position.set(p[0], 5.0, -p[1]); }
  // dua khemah kanopi
  { const tent = std('#dfe3ea', { roughness: .62, side: THREE.DoubleSide }, { clean: 1 }), a = P('tNW'), b = P('tNE'), c = P('tSE'), d = [a[0] + c[0] - b[0], a[1] + c[1] - b[1]], e = 2.25, ap = 4.05; const pt = (p, z = e) => [p[0], p[1], z], mid = (p, q) => [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2, e], t1 = mid(a, b), t2 = mid(d, c);
    for (const q of [[pt(a), t1, t2, pt(d)], [t1, pt(b), pt(c), t2]]) { const cx = q.reduce((s, p) => s + p[0], 0) / 4, cy = q.reduce((s, p) => s + p[1], 0) / 4, top = [cx, cy, ap], v = []; for (let i = 0; i < 4; i++) { const p = q[i], r = q[(i + 1) % 4], N = 6; const at = s => { const k = Math.pow(s, 1.25); return z => 0; }; for (let s = 0; s < N; s++) { const f = t => [t, Math.pow(t, 1.35)], [u0, h0] = f(s / N), [u1, h1] = f((s + 1) / N), L = (p, u, h) => [p[0] + (cx - p[0]) * u, e + (ap - e) * h, -(p[1] + (cy - p[1]) * u)]; const A = L(p, u0, h0), B = L(r, u0, h0), C = L(r, u1, h1), D = L(p, u1, h1); v.push(...A, ...B, ...C, ...A, ...C, ...D); } post(p, e, gut, .04); bar(p, r, .04, .28, tent); }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.computeVertexNormals(); mesh(g, tent); } }

  // --- bangsal motosikal
  poly(['ms1', 'ms2', 'ms6', 'ms5'], lite); poly(['ms2', 'ms3', 'ms4', 'ms6'], lite); for (let i = 0; i <= 6; i++) { const p = lerp('ms6', 'ms4', i / 6); post(p, 2.55, gut, .06); }
  poly(['pd1', 'pd2', 'pd3', 'pd4'], std('#b9ab98', {}, { ground: 1, pbr: 'concrete_floor_worn_001', s: 3 }), .05);

  // --- blok utara
  poly(['crSW', 'crSE', 'crNE', 'crNW'], red); walls(['crSW', 'crSE', 'crNE', 'crNW'], brick, .7); for (let i = 0; i < 14; i++) { const s = [P('crSW')[0] + .45, P('crSW')[1] + .5], e = [P('crSE')[0] - .3, P('crSE')[1] + .5]; face(s, e, .05 + i * .066, 1.9, 1, 2, white, .2); face(s, e, .05 + i * .066, 1.75, .85, 2, dark, .26); }
  poly(['ws2', 'ws3', 'ws4', 'ws1'], silver2); poly(['s2S', 's2SE', 's2NE', 's2N'], silver2); walls(['s2S', 's2SE', 's2NE', 's2N'], brick, .8); poly(['s1S', 's1SE', 's1NE', 's1N'], silver); walls(['s1S', 's1SE', 's1NE', 's1N'], brick, .7);
  poly(['csR', 'csRn', 'csEn', 'csE'], cream); { const w2 = P('csW').map((v, i) => v + P('csRn')[i] - P('csR')[i]); poly(['csW', w2, 'csRn', 'csR'], cream); const zE = [P('csE')[0], P('csE')[1]], zW = [P('csW')[0], P('csW')[1]], R0 = P('csR'); quad(zW, R0, 0, P('csW')[2], R0[2], creamW); quad(R0, zE, 0, R0[2], P('csE')[2], creamW); quad(P('csE'), P('csEn'), 0, P('csE')[2] - .1, P('csEn')[2] - .1, creamW); }
  poly(['bl1', 'bl2', 'bl3', 'bl4'], blue); poly(['bl4', 'bl3', 'bl5', 'bl6'], silver); for (const t of [0, .25, .5, .75, 1]) post(lerp('bl1', 'bl2', t), 3.2, dark); quad(lerp('bl1', 'bl4', .3), lerp('bl2', 'bl3', .3), 0, 3, 3, dark);
  { const c = [55.5, 29.5], r = -.36; box(10.5, 6, 9, brick, c[0], 0, c[1], r); const h = mesh(new THREE.ConeGeometry(9.2, 2.3, 4), cream); h.rotation.y = r + Math.PI / 4; h.scale.set(1, 1, .9); h.position.set(c[0], 7.1, -c[1]); }

  // --- gelanggang futsal (empat penjuru diukur)
  const cN = ['courtNW', 'courtNE', 'courtSE', 'courtSW'], cen = lerp(lerp('courtNW', 'courtSE', .5), lerp('courtNE', 'courtSW', .5), .5), fl = (ks, mt, y) => { const q = poly(ks.map(k => { const p = P(k); return [p[0], p[1], 0]; }), mt, y); q.castShadow = false; };
  const ins = d => cN.map(k => { const p = P(k), L = Math.hypot(p[0] - cen[0], p[1] - cen[1]); return lerp(p, cen, d / L); }), g0 = { ground: 1 }, I = ins(2.1), J = ins(5), pt = std('#dfe9dc', {}, g0);
  // pondok kayu di tepi gelanggang: bumbung zink dua belah, tiang kayu dan pangkin (bumbung diukur, bahagian bawah ikut bingkai dron 32 dan 36 s)
  { const wd = std('#54402f', { roughness: .85 }, { pbr: 'weathered_brown_planks', s: 1.3, noao: 1 }), wd2 = std('#665040', { roughness: .85 }, { pbr: 'weathered_brown_planks', s: 1.1, noao: 1 }), zn = std('#7f8b90', { roughness: .6, side: THREE.DoubleSide }, { rib: 1, noao: 1 });
    const m1 = lerp('sr1', 'sr4', .5), m2 = lerp('sr2', 'sr3', .5), ax = m2[0] - m1[0], ay = m2[1] - m1[1], W1 = Math.hypot(ax, ay), W2 = W1 * .5, e = [ax / W1, ay / W1], z = [e[1], -e[0]], HL = 2.15, zr = m2[2], z1 = m1[2], z2 = zr - (zr - z1) * .85;
    const w = (u, v, h) => [m2[0] + e[0] * u + z[0] * v, m2[1] + e[1] * u + z[1] * v, h], pt4 = (a, b, h, sz, mt) => { const c = w(a, b, 0); return box(sz, h, sz, mt, c[0], 0, c[1], Math.atan2(e[1], e[0])); };
    poly([w(-W1, -HL, z1), w(0, -HL, zr), w(0, HL, zr), w(-W1, HL, z1)], zn, .04); poly([w(0, -HL, zr), w(W2, -HL, z2), w(W2, HL, z2), w(0, HL, zr)], zn, .04); bar(w(0, -HL - .03, zr + .06), w(0, HL + .03, zr + .06), .26, .05, std('#97a2a6', { roughness: .5 }));
    const uA = -W1 + .62, uB = W2 - .3, V = HL - .3, hA = z1 + (zr - z1) * .62 / W1 - .1, hB = z2 + (zr - z2) * .3 / W2 - .1;
    for (const v of [-V, V]) { pt4(uA, v, hA, .15, wd); pt4(uB, v, hB, .15, wd); pt4(0, v, zr - .1, .13, wd); bar(w(uA - .5, v, hA - .1), w(0, v, zr - .1), .07, .13, wd); bar(w(uB + .25, v, hB - .02), w(0, v, zr - .1), .07, .13, wd); bar(w(uA, v, hA - .16), w(uB, v, hB - .16), .06, .12, wd); }
    for (const [u, h] of [[uA, hA], [uB, hB], [0, zr - .1]]) bar(w(u, -HL + .08, h), w(u, HL - .08, h), .08, .13, wd); for (const [u, h] of [[uA, hA], [uB, hB]]) for (const s of [-1, 1]) bar(w(u, s * V, h - .6), w(u, s * (V - .55), h - .06), .06, .08, wd);
    const ph = .52, a0 = uA + .06, a1 = uB - .06, n = 20; for (let i = 0; i < n; i++) { const u = a0 + (a1 - a0) * (i + .5) / n; bar(w(u, -V - .1, ph + (i % 3) * .004), w(u, V + .1, ph + (i % 3) * .004), (a1 - a0) / n - .014, .04, i % 4 === 1 ? wd : wd2); }
    for (const v of [-V, 0, V]) bar(w(a0, v, ph - .09), w(a1, v, ph - .09), .08, .13, wd); for (const u of [a0, a1]) bar(w(u, -V - .1, ph - .07), w(u, V + .1, ph - .07), .05, .16, wd); for (const u of [a0 + .1, (a0 + a1) / 2, a1 - .1]) for (const v of [-V + .2, 0, V - .2]) pt4(u, v, ph - .12, .11, wd); }
  const netM = std('#8fa39b', { transparent: true, opacity: .28, side: THREE.DoubleSide }); for (const [a, b] of [['courtNW', 'courtNE'], ['courtNE', 'courtSE'], ['courtSE', 'courtSW']]) { const o = (k) => { const p = P(k), L = Math.hypot(p[0] - cen[0], p[1] - cen[1]); return lerp(cen, p, 1 + 1.6 / L); }, A = o(a), B = o(b), n = quad(A, B, 0, 3.6, 3.6, netM); n.castShadow = false; for (let i = 0; i <= 8; i++) post(lerp(A, B, i / 8), 3.7, std('#7d8c86'), .05); }

  // --- wakaf berbumbung jingga
  const orange = std('#b04a26', { roughness: .7 }, { pbr: 'roof_tiles_14', s: 2 }); for (const [x, n, r] of [[...px(505, 899), .25], [T.gazSW[0], T.gazSW[1], .25], [T.gazS[0], T.gazS[1], .25], [T.gazE[0], T.gazE[1], -.2]]) { const g = new THREE.Group(); g.position.set(x, 0, -n); g.rotation.y = r; G.add(g); for (const s of [-1, 1]) { const q = mesh(new THREE.BoxGeometry(3.9, .08, 2.15), orange, g); q.position.set(0, 2.95, s * .95); q.rotation.x = s * .42; for (const t of [-1, 1]) { const c = mesh(new THREE.BoxGeometry(.14, 2.5, .14), dark, g); c.position.set(t * 1.6, 1.25, s * 1.6); } } const f = mesh(new THREE.BoxGeometry(3.6, .15, 3.6), std('#a89b8a'), g); f.position.y = .08; }

}
const rnd2 = i => { const x = Math.sin(i * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x); };
