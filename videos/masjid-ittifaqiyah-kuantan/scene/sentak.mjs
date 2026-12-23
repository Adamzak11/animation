// Sentakan saat 6-7 (garis masa video 45 s, bingkai n): zum menyentak ke menara pada 6.0, 6.5, 6.75, 6.875 s, pecah keluar pada 7.0 s.
// sentak(n, r) menerima nilai laluan r (objek) dan memulangkan nilai yang diganti. Berakhir pada bingkai 600.
export const HENTAK = [[6, .3, 1], [6.5, .56, -1], [6.75, .78, 1], [6.875, 1, -1]], SASAR = [-35.9, -9, 10.5], TELE = 25;
const D = Math.PI / 180, mix = (a, b, k) => a + (b - a) * k, ex = x => Math.exp(-x);
export function zum(T) { // 0 = laluan asal, 1 = tele penuh; setiap sentakan melepasi sedikit lalu melantun
  let k = 0, p = 0; for (const [t, v] of HENTAK) if (T >= t) { const d = T - t; k += (v - p) * (1 - ex(d / .028) * Math.cos(d * 38)); p = v; } return k + (T >= 6 && T < 7 ? .03 * (T - 6) : 0);
}
export function sentak(n, r) {
  const T = n / 60; if (n < 360 || n >= 600) return null; const d = T - 7, o = {}; let k, sh = 0, rl = 0, kick = 0;
  if (d < 0) { k = zum(T); for (const [t, , s] of HENTAK) if (T >= t) { const u = T - t; rl += s * 5.5 * ex(u / .11) * Math.cos(u * 26); sh += .35 * ex(u / .07); } }
  else { k = 1.03 * ex(d / .03); kick = ex(d / .2) * (1 - ex(d / .025)); sh = 1.5 * ex(d / .2); rl = -11 * ex(d / .16) * Math.sin(d * 24); o.wave = d > 2 ? Math.max(r.wave, 1.4 * r.wave) : r.wave * mix(2.2, 1.4, Math.min(1, d / 1.2)); }
  const f0 = Math.tan(r.fov * D / 2), f1 = Math.tan(TELE * D / 2); let f = Math.atan(f0 * Math.pow(f1 / f0, k)) / D * 2; f += (104 - r.fov) * kick;
  const x = SASAR[0] - r.e, y = SASAR[1] - r.n, z = SASAR[2] - r.z, A = Math.atan2(x, y), P = Math.atan2(z, Math.hypot(x, y)), q = 1 - Math.pow(1 - Math.min(1, Math.max(0, k)), 2.2), sc = D * f / 60, w = T * 6.2832;
  o.yaw = mix(r.yaw, A, q) + sh * sc * (Math.sin(w * 13) + .6 * Math.sin(w * 21 + 1)); o.pitch = mix(r.pitch, P, q) + sh * sc * (Math.sin(w * 15 + 2) + .6 * Math.sin(w * 24)); o.roll = r.roll + rl; o.fov = f;
  o.cerah = r.cerah * (d < 0 ? 1 + .5 * HENTAK.reduce((s, [t]) => s + (T >= t ? ex((T - t) / .05) : 0), 0) : 1 + 1.1 * ex(d / .07)); return o;
}
