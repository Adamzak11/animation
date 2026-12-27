// Kereta, motosikal dan pokok kelapa: bentuk prosedur, saiz sebenar dalam meter.
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
const lerp = (T, x) => { if (x <= T[0][0]) return T[0][1]; for (let i = 1; i < T.length; i++) if (x <= T[i][0]) { const [a, p] = T[i - 1], [b, q] = T[i], t = (x - a) / (b - a); return p + (q - p) * t; } return T[T.length - 1][1]; };
// depan = +x. belt: tinggi garis tingkap/bonet; roof: [mula cermin depan, mula bumbung, hujung bumbung, hujung cermin belakang, tinggi]
const TYPES = {
  hatch: { L: 3.85, w: .84, belt: [[-1.92, .86], [-1.8, .98], [.95, .93], [1.55, .82], [1.86, .66], [1.93, .5]], roof: [1.12, .42, -1.3, -1.8, 1.5] },
  sedan: { L: 4.4, w: .87, belt: [[-2.2, .74], [-2.08, .98], [-1.5, 1.0], [.85, .92], [1.65, .8], [2.08, .64], [2.2, .48]], roof: [1.0, .25, -.85, -1.6, 1.45] },
  mpv: { L: 4.6, w: .89, belt: [[-2.3, .9], [-2.2, 1.06], [1.1, 1.0], [1.75, .88], [2.18, .7], [2.3, .5]], roof: [1.42, .62, -1.85, -2.2, 1.78] },
};
function body(t) {
  // gelung roda dipotong pada badan sebenar, roda duduk di dalam, lampu belakang dan depan sebagai blok berasingan
  const { L, w, belt, roof: [w0, r0, r1, w1, H] } = TYPES[t], ax = L / 2 - .8, RA = .385, X = [...new Set([...Array(45)].map((_, i) => +(-L / 2 + L * i / 44).toFixed(3)).concat([-L / 2 + .04, w1, r1, -.55, -.47, r0, w0, L / 2 - .04, -ax - RA, -ax + RA, ax - RA, ax + RA]))].sort((a, b) => a - b), N = 9, v = [], ix = [[], [], [], [], []], end = x => Math.pow(1 - Math.pow(Math.min(1, Math.abs(x) / (L / 2 + .05)), 8), .5);
  const lb = x => (.7 + .3 * end(x)) * w; for (const x of X) {
    const W = lb(x), yb = lerp(belt, x), c = x > r0 ? Math.max(0, 1 - (x - r0) / (w0 - r0)) : x < r1 ? Math.max(0, 1 - (r1 - x) / (r1 - w1)) : 1, yr = yb + (H - yb) * Math.pow(c, .82), Wr = W * (.94 - .19 * c), dx = Math.abs(Math.abs(x) - ax), gel = dx < RA ? .3 + Math.sqrt(RA * RA - dx * dx) : 0, lo = Math.min(yb - .16, Math.max(.21 + .13 * (1 - end(x)), gel)), bl = dx < RA + .12 ? .018 : 0, y = f => lo + (yb - lo) * f;
    for (const p of [[W * .955 + bl, lo], [W * .99 + bl, y(.14)], [W + bl * .5, y(.52)], [W * .992, y(.86)], [W * .95, yb], [Wr + .012, yr - .055 * c], [Wr * .93, yr - .012], [Wr * .5, yr + .025], [0, yr + .035]]) v.push(x, p[1], p[0]);
  }
  const n = X.length, half = v.length / 3; for (let i = 0; i < half; i++) v.push(v[i * 3], v[i * 3 + 1], -v[i * 3 + 2]);
  const q = (g, a, b, c, d, f) => f ? ix[g].push(a, b, c, a, c, d) : ix[g].push(a, c, b, a, d, c);
  for (let i = 1; i < n; i++) for (let j = 1; j < N; j++) { const xm = (X[i] + X[i - 1]) / 2, a = (i - 1) * N + j - 1, b = i * N + j - 1, c = i * N + j, d = (i - 1) * N + j; let g = 0;
    const inC = xm >= w1 && xm <= w0, tiang = (xm > -.56 && xm < -.46) || (xm > r0 - .02 && xm < r0 + .07) || (xm < r1 + .05 && xm > r1 - .1); if (j === 5 && inC && !tiang) g = 1; if (inC && j > 5 && (xm > r0 + .02 || xm < r1 - .02) && (j > 6 || true)) g = 1; if (j === 1) g = 2;
    if (j === 4 && xm > L / 2 - .34) g = 4; q(g, a, b, c, d, true); q(g, a + half, b + half, c + half, d + half, false); }
  for (const [i, f] of [[0, 1], [n - 1, 0]]) for (let j = 1; j < N; j++) q(j < 3 ? 2 : 0, i * N + j - 1, i * N + j, i * N + j + half, i * N + j - 1 + half, !f);
  const all = new THREE.BufferGeometry(); all.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); all.setIndex(ix.flat()); all.computeVertexNormals();
  const part = k => { const g = new THREE.BufferGeometry(); g.setAttribute('position', all.attributes.position); g.setAttribute('normal', all.attributes.normal); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(v.length / 3 * 2), 2)); g.setIndex(ix[k]); return g.toNonIndexed(); };
  const kb = (a, b, c, x, y, z, ry = 0) => { const g = new THREE.BoxGeometry(a, b, c); g.rotateY(ry); g.translate(x, y, z); return g.toNonIndexed(); }, sil = (r1, r2, h, x, y, z, k = 24) => { const g = new THREE.CylinderGeometry(r1, r2, h, k); g.rotateX(Math.PI / 2); g.translate(x, y, z); return g.toNonIndexed(); };
  const dark = [kb(L - .5, .3, w * 1.5, 0, .36, 0)], hub = [], red = [], lampu = []; for (const x of [-ax, ax]) for (const s of [-1, 1]) { const z = s * (lb(x) - .1); dark.push(sil(.32, .32, .2, x, .32, z)); hub.push(sil(.215, .215, .204, x, .32, z, 20)); for (let k = 0; k < 5; k++) { const g = new THREE.BoxGeometry(.05, .17, .212); g.translate(0, .115, 0); g.rotateZ(k * 1.2566 + .3); g.translate(x, .32, z); dark.push(g.toNonIndexed()); } }
  const xb = -L / 2, yt = lerp(belt, xb + .12), wb = lb(xb); for (const s of [-1, 1]) { red.push(kb(.07, .15, .34, xb + .015, yt - .13, s * (wb - .16), s * .22)); red.push(kb(.26, .12, .03, xb + .2, yt - .12, s * (lb(xb + .2) * .985), -s * .16)); lampu.push(kb(.05, .1, .34, L / 2 - .03, lerp(belt, L / 2 - .1) - .06, s * (lb(L / 2) - .18), -s * .3)); }
  dark.push(kb(.03, .13, .5, xb - .005, yt - .32, 0), kb(.03, .16, .9, L / 2 + .002, .42, 0), kb(.05, .16, wb * 1.86, xb + .03, .36, 0)); lampu.push(...[-1, 1].map(s => kb(.012, .02, .001, 0, .5, s * w * .5)));
  const mir = [-1, 1].map(s => kb(.13, .13, .2, w0 - .3, lerp(belt, w0 - .3) + .1, s * (w + .07))), garis = []; for (const x of [r0 - .02, -.5, r1 + .32]) for (const s of [-1, 1]) garis.push(kb(.012, .5, .012, x, .62, s * (lb(x) + .001)));
  return { paint: mergeGeometries([part(0), ...mir]), glass: part(1), dark: mergeGeometries([part(2), ...dark, ...garis]), red: mergeGeometries(red), lampu: mergeGeometries([part(4), ...hub, ...lampu]) };
}
export const cars = () => Object.keys(TYPES).map(body);
export function motor() {
  const B = (w, h, d, x, y, z, r = 0) => { const g = new THREE.BoxGeometry(w, h, d); g.rotateZ(r); g.translate(x, y, z); return g.toNonIndexed(); }, tyre = x => { const g = new THREE.TorusGeometry(.25, .05, 8, 20); g.translate(x, .3, 0); return g.toNonIndexed(); };
  return { dark: mergeGeometries([tyre(-.6), tyre(.6), B(.62, .1, .24, -.32, .78, 0, -.05), B(.5, .22, .2, -.05, .36, 0), B(.05, .6, .06, .5, .62, 0, .35), B(.05, .05, .62, .4, 1.0, 0)]), paint: mergeGeometries([B(.7, .2, .2, -.38, .62, 0, .12), B(.16, .52, .34, .3, .6, 0, .3), B(.2, .2, .2, .46, .9, 0, .2), B(.3, .05, .14, .62, .58, 0, -.2)]) };
}
// pelepah kelapa dengan helaian daun sebenar
export function palm(rnd) {
  const v = [], nrm = [], ix = [], uv = [], F = 23; const P = (a, b, c) => { const i = v.length / 3; v.push(...a, ...b, ...c); ix.push(i, i + 1, i + 2); const A = new THREE.Vector3(...a), n = new THREE.Vector3(...b).sub(A).cross(new THREE.Vector3(...c).sub(A)).normalize(); if (n.y < 0) n.negate(); n.y += .5; n.normalize(); for (let k = 0; k < 3; k++) { nrm.push(n.x, n.y, n.z); uv.push(0, 0); } };
  for (let i = 0; i < F; i++) {
    const a = i * 2.399, el = 1.25 - i / F * 1.75, Lf = 3.5 + rnd() * .7, dr = 1.1 + rnd() * .5, C = t => { const r = t * Lf * Math.cos(el) * (1 - .12 * t), y = 7.05 + Math.sin(el) * t * Lf - t * t * dr * (1.5 + Math.cos(el)) * .75; return [Math.cos(a) * r, y, Math.sin(a) * r]; }, sx = -Math.sin(a), sz = Math.cos(a);
    for (let j = 0; j < 12; j++) { const p = C(j / 12), q = C((j + 1) / 12), w = .05 * (1 - j / 13); P([p[0] - sx * w, p[1], p[2] - sz * w], [p[0] + sx * w, p[1], p[2] + sz * w], q); }
    for (let j = 3; j < 40; j++) { const t = j / 40, p = C(t), q = C(Math.min(1, t + .05)), ll = .95 * Math.sin(Math.PI * Math.pow(t, .7) * .93 + .12) + .12, fx = (q[0] - p[0]) * 3.2, fz = (q[2] - p[2]) * 3.2, fy = (q[1] - p[1]) * 3.2, dw = .035; for (const s of [-1, 1]) { const tip = [p[0] + sx * s * ll + fx * ll, p[1] + fy * ll - ll * (.32 + rnd() * .35), p[2] + sz * s * ll + fz * ll], u = [q[0] - p[0], q[1] - p[1], q[2] - p[2]].map(k => k * dw / .16), md = [(p[0] + tip[0]) / 2, (p[1] + tip[1]) / 2 + ll * .09, (p[2] + tip[2]) / 2]; P([p[0] - u[0], p[1] - u[1], p[2] - u[2]], [p[0] + u[0], p[1] + u[1], p[2] + u[2]], md.map((k, i) => k + u[i])); P(md.map((k, i) => k + u[i]), md.map((k, i) => k - u[i]), tip); P([p[0] - u[0], p[1] - u[1], p[2] - u[2]], md.map((k, i) => k + u[i]), md.map((k, i) => k - u[i])); } }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nrm, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix);
  const tr = new THREE.CylinderGeometry(.13, .23, 7.1, 12, 10); tr.translate(0, 3.55, 0); const p = tr.attributes.position; for (let i = 0; i < p.count; i++) p.setX(i, p.getX(i) + Math.sin(p.getY(i) * .3) * .12); tr.computeVertexNormals(); const nuts = []; for (let i = 0; i < 7; i++) { const s = new THREE.SphereGeometry(.13, 8, 6); s.translate(Math.cos(i) * .3, 6.75 - (i % 2) * .15, Math.sin(i) * .3); nuts.push(s); }
  return { leaf: g, trunk: tr, nuts: mergeGeometries(nuts) };
}
