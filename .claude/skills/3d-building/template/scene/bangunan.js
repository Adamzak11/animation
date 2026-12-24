// BANGUNAN UTAMA. Fail ini ditulis semula untuk setiap tempat.
// Bina daripada titik ukuran: data/ukur.json (tools/ukur.py). Contoh penuh: videos/masjid-ittifaqiyah-kuantan/scene/mosque.js.
// Bentuk di bawah hanya CONTOH supaya projek baharu boleh dirender terus. Jangan hantar kepada pengguna sebagai bangunan sebenar.
import * as THREE from 'three';
import { alat } from './alat.js';
export function bina({ G, T, MIN, TP, std, corr, tex, noise, glass, lamp, white, grey, gold, dark }) {
  const A = alat({ G, T, std, corr, white }), { mesh, dua, zink, poly, quad, walls, bar, up, arch, face, kubah, kotak, post } = A;
  const PL = { pbr: 'plastered_wall_04', s: 1.6, dirt: .6, ns: .7 }, krim = dua(std('#c4bba4', {}, PL)), hijau = zink('#5c8b6f'), hijauD = zink('#11806d');
  const [e, n] = [MIN.x, MIN.n], H = TP.tinggi, b = H * .76;

  // menara: badan segi empat, gerbang pada empat muka, kubah
  const S = H * .19; kotak(S, b, S, white, e, n); const biru = std('#2c5fae', { roughness: .3 }, { dirt: .25 });
  for (let i = 0; i < 4; i++) { const g = new THREE.ExtrudeGeometry(arch(S * .6, b * .92, S * .7), { depth: .1, bevelEnabled: false }), q = mesh(g, biru), r = i * Math.PI / 2; q.rotation.y = r; q.position.set(e + Math.sin(r) * (S / 2 - .04), .1, -n + Math.cos(r) * (S / 2 - .04)); }
  const k = H * .066; { const o = mesh(new THREE.CylinderGeometry(k * 1.05, k * 1.1, H * .1, 8), white); o.position.set(e, b + H * .05, -n); }
  kubah([[1, 0], [1.02, .16], [1.18, .42], [1.28, .75], [1.2, 1.1], [.95, 1.4], [.6, 1.66], [.2, 1.95], [0, 2.12]].map(p => p.map(v => v * k * .92)), gold, e, b + H * .1, n);

  // dewan: bumbung dua cerun daripada enam titik, dinding dan tingkap
  const x0 = e + S, x1 = x0 + 24, y0 = n - 9, y1 = n + 9, t = { a: [x0, y0, 4], b: [x1, y0, 4], c: [x1, y1, 4], d: [x0, y1, 4], r0: [x0, n, 7.5], r1: [x1, n, 7.5] };
  poly([t.a, t.b, t.r1, t.r0], hijau); poly([t.r0, t.r1, t.c, t.d], hijauD); bar(up(t.r0, .05), up(t.r1, .05), .3, .08, white);
  for (const x of [x0 + .7, x1 - .7]) { quad([x, y0 + .7], [x, n], 0, 4.1, 7.3, krim); quad([x, n], [x, y1 - .7], 0, 7.3, 4.1, krim); } // tebar layar
  walls([t.a, t.b, t.c, t.d], krim, .7); for (const [p, q] of [[t.a, t.b], [t.c, t.d]]) for (let i = 0; i < 6; i++) { const f = .1 + i * .16; face(p, q, f, 1.7, 1.7, 2, white, -.48); face(p, q, f, 1.5, 1.5, 2, glass, -.44); }
}
