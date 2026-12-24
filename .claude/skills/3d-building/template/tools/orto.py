# Warna sebenar bumbung dan tanah daripada bingkai dron, dan teduhan (AO) daripada model -> data/orto-*.jpg|png, data/ao.png
#   node scene/render.mjs 540 kerja/topo topo && python3 tools/orto.py [folder bingkai dron]
# Folder bingkai: <nama bingkai>.png seperti dalam data/ukur.json (contoh rujukan/dron/30.0.png). Tanpa folder: hanya ao.png dibuat.
# Jalankan semula setiap kali bentuk bangunan, pagar atau kereta berubah.
import json, os, sys, cv2, numpy as np
from scipy import ndimage as nd
TP = json.load(open('scene/tapak.json')); K = TP['petak']; r = .05; X0, N1 = K['x0'], K['n1']; W, H = round((K['x1'] - X0) / r), round((N1 - K['n0']) / r); ZM = K['tinggiMaks']
ld = lambda c: np.fromfile(f'kerja/topo/topo{c}.f32', 'f4').reshape(H, W, 2)[::-1]
A, B = ld(0), ld(1); hz, hc = np.maximum(A[..., 0], 0), np.maximum(B[..., 0], 0); idm = A[..., 1].astype(int); car = B[..., 1] == 9999
if hz.max() > ZM: print(f'AMARAN: model setinggi {hz.max():.1f} m tetapi petak.tinggiMaks {ZM} m. Naikkan dalam tapak.json, jika tidak bahagian atas menjadi gelap.')
el = lambda m: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(m / r) * 2 + 1,) * 2); dil = lambda m, s: cv2.dilate(m.astype('u1'), el(s)) > 0; ero = lambda m, s: cv2.erode(m.astype('u1'), el(s)) > 0
pix = lambda p: [(p[0] - X0) / r, (N1 - p[1]) / r]
# --- teduhan: pecahan langit yang nampak (16 arah)
q = 2; h1 = cv2.resize(hc, (W // q, H // q), interpolation=cv2.INTER_AREA); rr = r * q; yy, xx = np.mgrid[:h1.shape[0], :h1.shape[1]].astype('f4'); v = np.zeros_like(h1)
for k in range(16):
    a = k * np.pi / 8 + .1; mx = np.zeros_like(h1)
    for d in (.15, .3, .5, .8, 1.2, 1.7, 2.4, 3.3, 4.5, 6, 8, 11, 15, 20): mx = np.maximum(mx, (cv2.remap(h1, (xx + np.cos(a) * d / rr).astype('f4'), (yy + np.sin(a) * d / rr).astype('f4'), cv2.INTER_LINEAR, borderValue=0) - h1) / d)
    v += 1 - mx / np.sqrt(1 + mx * mx)
top = v / 16; cov = (cv2.resize(hz, h1.shape[::-1], interpolation=cv2.INTER_AREA) > 1.9) | (cv2.resize(car.astype('f4'), h1.shape[::-1]) > .5); op = 1 - cov.astype('f4')
und = np.where(cov, .06 + .5 * cv2.GaussianBlur(op, (0, 0), 1.1 / rr) + .3 * cv2.GaussianBlur(op, (0, 0), 3 / rr), top)
cv2.imwrite('data/ao.png', (np.stack([np.clip(h1 / ZM, 0, 1), cv2.GaussianBlur(np.clip(und, 0, 1), (0, 0), 1), np.clip(top, 0, 1)], -1) * 255).astype('u1')); print('data/ao.png', h1.shape)
if len(sys.argv) < 2: sys.exit()
# --- unjur setiap bingkai ke atas model, buang yang terlindung
D0 = sys.argv[1]; U = json.load(open('data/ukur.json')); E, N = np.meshgrid((X0 + (np.arange(W) + .5) * r).astype('f4'), (N1 - (np.arange(H) + .5) * r).astype('f4'))
def R(y, p, l):
    cy, sy, cp, sp = np.cos(y), np.sin(y), np.cos(p), np.sin(p); f = np.array([sy * cp, cy * cp, sp]); g = np.array([cy, -sy, 0]); u = np.cross(g, f); c, s = np.cos(l), np.sin(l); return np.array([c * g + s * u, s * g - c * u, f])
hs = hc.copy(); hs[car] = 0; I, w = [], []
for k in U['kamera']:
    fn = f"{D0}/{k['bingkai']}.png"
    if not os.path.exists(fn): print('tiada', fn); continue
    im = cv2.imread(fn); Hh, Ww = im.shape[:2]; f = k['f'] * Ww / k['saiz'][0]; p = np.array(k['p']); M = R(*p[3:]).astype('f4'); dx, dy, dz = E - p[0], N - p[1], hz - p[2]
    c = [M[i, 0] * dx + M[i, 1] * dy + M[i, 2] * dz for i in range(3)]; ok = c[2] > 2; z = np.where(ok, c[2], 1); a, b = Ww / 2 + f * c[0] / z, Hh / 2 + f * c[1] / z; ok &= (a > 4) & (a < Ww - 5) & (b > 4) & (b < Hh - 5)
    for t in TP.get('teraAir', []): ok &= ~((a > t[0] * Ww) & (a < t[2] * Ww) & (b > t[1] * Hh) & (b < t[3] * Hh))   # [x0,y0,x1,y1] pecahan bingkai
    L = np.hypot(dx, dy); ux, uy, sl = -dx / L, -dy / L, -dz / L; vis = ok.copy()
    for s in np.concatenate([np.arange(.5, 6, .25), np.arange(6, 1.4 * ZM + 6, .6)]): vis &= ~(cv2.remap(hs, ((E + ux * s - X0) / r - .5).astype('f4'), ((N1 - (N + uy * s)) / r - .5).astype('f4'), cv2.INTER_NEAREST, borderValue=0) > hz + sl * s + .12)
    d = np.sqrt(L * L + dz * dz); I.append(cv2.remap(im, a.astype('f4'), b.astype('f4'), cv2.INTER_CUBIC).astype('f4')); w.append(np.where(vis, np.abs(dz) / d / d ** 2 * 1e4, 0).astype('f4')); print(k['bingkai'], 'nampak', f'{vis.mean():.0%}')
if not I: sys.exit('tiada bingkai')
I, w = np.stack(I), np.stack(w); nf = len(I)
def isi(img, ok):   # isi lubang daripada piramid, lancar
    P = [(img * ok[..., None], ok.astype('f4'))]
    while min(P[-1][1].shape) > 4: a, b = P[-1]; P.append(tuple(cv2.resize(z, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) for z in (a, b)))
    c = P[-1][0] / np.maximum(P[-1][1], 1e-4)[..., None]
    for a, b in P[-2::-1]: c = cv2.resize(c, b.shape[::-1], interpolation=cv2.INTER_CUBIC); k = np.clip(b, 0, 1)[..., None]; c = np.where(k > .02, a / np.maximum(b, 1e-4)[..., None] * k + c * (1 - k), c)
    return np.clip(c, 0, 255)
def pilih(ok, s=np.s_[:, :]):   # bingkai terbaik bagi setiap titik, sempadan dilembutkan
    t = np.stack([cv2.GaussianBlur(np.where(ok[i], w[i][s], 0), (0, 0), 6) * ok[i] for i in range(nf)]) ** 6; m = t.sum(0); return (I[(slice(None),) + s] * t[..., None]).sum(0) / np.maximum(m, 1e-9)[..., None], m > 1e-7
def isian(polys): m = np.zeros((H, W), 'u1'); [cv2.fillPoly(m, [np.array([pix(p) for p in q], 'i4')], 1) for q in polys]; return m > 0
kaw = isian([TP['kawasan']]); bb = isian(TP['bumbungRakaman']) if TP.get('bumbungRakaman') else dil(kaw, 3)   # bumbung yang guna warna rakaman
roof = (hz > 1.9) & bb; Rf = np.zeros((H, W, 3), 'f4'); Mk = np.zeros((H, W), 'f4'); ids, num = np.unique(idm[roof], return_counts=True)
for i, c in zip(ids, num):   # setiap permukaan bumbung diisi sendiri supaya warna tidak meleleh ke sebelah
    if c < 400: continue
    m = (idm == i) & roof; ys, xs = np.where(m); s = np.s_[max(ys.min() - 30, 0):ys.max() + 30, max(xs.min() - 30, 0):xs.max() + 30]; mm = m[s]; core = ero(mm, .28); im, good = pilih((w[(slice(None),) + s] > 0) & core, s)
    if good.sum() < .25 * mm.sum(): continue
    fl = isi(im, ero(good, .05)); Rf[s][mm] = fl[mm]; Mk[s][mm] = 1
if Mk.any(): cv2.imwrite('data/orto-bumbung.jpg', isi(Rf, Mk > 0).astype('u1'), [1, 90])
g, gok = pilih(np.stack([(w[i] > 0) & ~dil(car, .75) & ~dil(hz > .35, .6) for i in range(nf)])); gok &= kaw & ~isian(TP.get('buangTanah', [])); lab = cv2.cvtColor(g.clip(0, 255).astype('u1'), cv2.COLOR_BGR2LAB).astype('f4')[..., 0]
loc = cv2.GaussianBlur(np.where(gok, lab, 0), (0, 0), 50) / np.maximum(cv2.GaussianBlur(gok.astype('f4'), (0, 0), 50), 1e-3); gok &= ~dil(cv2.morphologyEx((gok & (np.abs(lab - loc) > 45)).astype('u1'), cv2.MORPH_OPEN, el(.08)) > 0, .3)   # buang orang, motosikal, bayang keras
print('tanah sah', f'{gok.sum() / max(kaw.sum(), 1):.0%}'); dd = cv2.resize((nd.distance_transform_edt(~gok[::4, ::4]) * 4 * r).astype('f4'), (W, H)); med = np.median(g[gok], 0) if gok.any() else np.array([128.] * 3); k = np.clip((dd - 1.5) / 6, 0, 1)[..., None]
cv2.imwrite('data/orto-tanah.jpg', (isi(g, gok) * (1 - k) + med * k).astype('u1'), [1, 88]); gm = cv2.GaussianBlur(ero(kaw, .5).astype('f4'), (0, 0), 14) * (1 if gok.sum() > .15 * kaw.sum() else 0)
mk = (np.stack([np.zeros_like(gm), gm, Mk], -1) * 255).astype('u1'); cv2.imwrite('data/orto-topeng.png', cv2.resize(mk, (W // 2, H // 2), interpolation=cv2.INTER_AREA))
f = lambda x: cv2.resize(x, (700, round(700 * H / W)), interpolation=cv2.INTER_AREA); cv2.imwrite('kerja/orto-semak.jpg', np.hstack([f(cv2.imread('data/orto-tanah.jpg')), f(cv2.imread('data/orto-bumbung.jpg')) if Mk.any() else f(mk), f(mk)])); print('semak dengan mata: kerja/orto-semak.jpg')
