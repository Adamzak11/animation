// Alat membina bangunan daripada titik ukuran. Titik: [timur, utara, tinggi] dalam meter, atau nama titik dalam data/ukur.json.
import * as THREE from 'three';
export function alat({ G, T, std, corr, white }) {
  const P = k => { if (typeof k !== 'string') return k; if (!T[k]) throw new Error('titik tiada dalam ukur.json: ' + k); return T[k]; };
  const lerp = (a, b, t) => P(a).map((v, i) => v + (P(b)[i] - v) * t), up = (k, d) => { const p = P(k); return [p[0], p[1], p[2] + d]; };
  const mesh = (g, mat, par = G) => { const q = new THREE.Mesh(g, mat); q.castShadow = q.receiveShadow = true; par.add(q); return q; };
  const dua = m => { m.side = THREE.DoubleSide; return m; };                      // bahan nampak dari dua belah (dinding nipis)
  const zink = (c, k = .8) => corr('#' + new THREE.Color(c).multiplyScalar(k).getHexString()); // bumbung zink beralur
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
  // bentuk gerbang runcing (lebar, tinggi, tinggi hujung) untuk ExtrudeGeometry atau ShapeGeometry
  const arch = (w, h, tip) => { const s = new THREE.Shape(); s.moveTo(-w / 2, 0); s.lineTo(w / 2, 0); s.lineTo(w / 2, h - tip); s.quadraticCurveTo(w / 2 - .05 * w, h - tip * .45, 0, h); s.quadraticCurveTo(-w / 2 + .05 * w, h - tip * .45, -w / 2, h - tip); return s; };
  // kotak nipis (tingkap, pintu) pada dinding a-b, di kedudukan t (0-1), tengah pada ketinggian z
  const face = (a, b, t, w, h, z, mat, out = .05) => { a = P(a); b = P(b); const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy), g = mesh(new THREE.BoxGeometry(w, h, .1), mat); g.position.set(a[0] + dx * t + dy / L * out, z, -(a[1] + dy * t - dx / L * out)); g.rotation.y = Math.atan2(dy, dx); return g; };
  // kubah: profil [jejari, tinggi] dilarik keliling paksi
  const kubah = (prof, mat, x, y, n, par = G) => { const q = mesh(new THREE.LatheGeometry(new THREE.SplineCurve(prof.map(p => new THREE.Vector2(...p))).getPoints(64), 64), mat, par); q.position.set(x, y, -n); return q; };
  // kotak: lebar x, tinggi, dalam, pada (timur, utara), dasar z0, putaran r
  const kotak = (w, h, d, mat, e, n, z0 = 0, r = 0, par = G) => { const q = mesh(new THREE.BoxGeometry(w, h, d), mat, par); q.position.set(e, z0 + h / 2, -n); q.rotation.y = r; return q; };
  return { P, lerp, up, mesh, dua, zink, poly, quad, walls, bar, post, arch, face, kubah, kotak };
}
