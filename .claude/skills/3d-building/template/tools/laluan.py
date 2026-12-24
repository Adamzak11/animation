# Laluan dron pada 60 fps, dikunci pada rentak muzik -> data/laluan.json (satu baris setiap bingkai)
#   python3 tools/laluan.py      (perlu data/rentak.json daripada tools/muzik.py; tanpanya kamera tidak berdenyut ikut dram)
import json, os, numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.ndimage import gaussian_filter1d
TP = json.load(open('scene/tapak.json')); MS = TP['masa']; FPS = 60; T = MS['tamat']; N = T * FPS; t = np.arange(N) / FPS
DROP, HUJAN, REDA, DROP2, AKHIR = (MS[k] for k in ('drop', 'hujan', 'reda', 'drop2', 'akhir')); K1, K2 = MS['kilat']
dram = np.array(json.load(open('data/rentak.json'))['dram']) if os.path.exists('data/rentak.json') else np.zeros(N); dram = np.pad(dram, (0, max(0, N - len(dram))))[:N]
PE, PN = TP['pusat']; H = TP['tinggi']; J = TP['jejari']
def k(masa, az, jauh, z, fov, lihat=None):   # kamera di arah az (0=utara, 90=timur) sejauh jauh*jejari dari pusat; lihat = tinggi sasaran pada pusat, atau (timur, utara, tinggi)
    a = np.radians(az); L = lihat if isinstance(lihat, tuple) else (PE, PN, H * .5 if lihat is None else lihat); return (masa, (PE + J * jauh * np.sin(a), PN + J * jauh * np.cos(a), z), L, fov)
def titik(az, jauh, z): a = np.radians(az); return (PE + J * jauh * np.sin(a), PN + J * jauh * np.cos(a), z)
# ================= UBAH DI SINI untuk setiap tempat. Titik permulaan yang munasabah; sesuaikan dengan bangunan, kemudian semak amaran di bawah.
KUNCI = [
    k(0, 236, 1.16, 1.8, 60, H * .4), k(2.4, 234, 1.08, 2.4, 62, H * .45), k(4.2, 231, 1.04, H * .6, 63, H * .4), k(5.2, 228, 1.15, H * 1.25, 62, H * .25), k(DROP, 224, 1.35, H * 1.6, 60, H * .18),   # imbasan, naik
    k(DROP + .9, 214, 1.22, H * 1.3, 68, H * .25), k(DROP + 2.1, 192, 1.05, H * .85, 74, H * .3), k(DROP + 3.4, 166, 1.15, H * 1.2, 70, H * .25), k(DROP + 4.7, 144, 1.3, H * 1.8, 63, H * .15), k(HUJAN - .3, 134, 1.32, H * 1.85, 61, H * .15),   # menjunam dan mengelilingi
    k(HUJAN + 1, 158, 1.05, H * .95, 74, H * .3), k(HUJAN + 2.2, 188, .95, H * .5, 76, H * .4), k(HUJAN + 3.3, 214, 1.02, H * .34, 72, H * .45), k(HUJAN + 4.5, 229, 1.1, 3.2, 63, H * .45), k(REDA, 234, 1.04, 2.5, 60, H * .46),   # rendah dalam ribut
    k(REDA + 1.5, 230, .82, H * .5, 60, H * .55), k(REDA + 3, 219, .68, H * .95, 60, H * .68), k(REDA + 4.6, 200, .52, H * 1.08, 57, H * .82), k(REDA + 6.4, 165, .42, H * 1.04, 50, H * .9), k(DROP2, 122, .36, H * .97, 45, H * .94),   # naik mengelilingi puncak
    k(DROP2 + .8, 136, .42, H * .88, 66, titik(200, .95, 4)), k(DROP2 + 1.7, 162, .74, H * .62, 80, titik(194, 1.7, 2)), k(DROP2 + 3, 178, 1.3, H * .5, 80, titik(176, 2.4, 2)), k(DROP2 + 4.4, 173, 1.68, H * .75, 70, titik(138, 1.7, 2)), k(DROP2 + 5.7, 163, 1.66, H * .95, 61, H * .2),   # terjun merentas tapak, pusing balik
    k(DROP2 + 7.1, 172, 1.32, H * .55, 78, H * .3), k(DROP2 + 8.6, 188, 1.06, H * .36, 80, H * .4), k(DROP2 + 10, 203, .96, H * .36, 72, H * .5), k(DROP2 + 10.9, 205, .9, H * .5, 68, H * .55), k(AKHIR - .4, 188, .9, H * .95, 65, H * .55),   # laju dan rendah, kemudian naik
    k(AKHIR + .5, 164, 1.02, H * 1.25, 60, H * .52), k(AKHIR + 2.4, 140, 1.22, H * 1.48, 56, H * .5), k(T - 1.8, 126, 1.36, H * 1.6, 54, H * .5), k(T, 120, 1.42, H * 1.64, 53.5, H * .5)]   # undur, tajuk
KUNCI_TERUS = [(REDA + 1.5, DROP2 + .1), (AKHIR - .5, T + 9)]   # tempoh pandangan dikunci terus pada sasaran (puncak kekal di tengah)
# =================
kt = np.array([q[0] for q in KUNCI], float); P, L = (np.array([q[i] for q in KUNCI], float) for i in (1, 2)); assert (np.diff(kt) > 0).all(), 'masa kunci mesti menaik'
S = CubicSpline(kt, P, bc_type='clamped'); p = S(t); p[:, 2] = gaussian_filter1d(PchipInterpolator(kt, P[:, 2])(t), 12, mode='nearest'); d = L - P;   # tinggi tanpa lajakan, supaya kamera tidak terbenam
g1 = lambda x, s: gaussian_filter1d(x, s, mode='nearest')
yaw = np.unwrap(np.arctan2(d[:, 0], d[:, 1])); y = g1(PchipInterpolator(kt, yaw)(t), 7); q = g1(PchipInterpolator(kt, np.arctan2(d[:, 2], np.hypot(d[:, 0], d[:, 1])))(t), 7); f = g1(PchipInterpolator(kt, [z[3] for z in KUNCI])(t), 6)
Q = PchipInterpolator(kt, L)(t) - p; w = np.clip(sum(np.clip(np.minimum((t - a) / 1.3, (b - t) / .35), 0, 1) for a, b in KUNCI_TERUS), 0, 1); w = g1(w, 5)
y2 = np.arctan2(Q[:, 0], Q[:, 1]); y2 = y + (y2 - y + np.pi) % (2 * np.pi) - np.pi; y = y * (1 - w) + y2 * w; q = q * (1 - w) + np.arctan2(Q[:, 2], np.hypot(Q[:, 0], Q[:, 1])) * w
v = np.gradient(p, 1 / FPS, axis=0); ac = np.gradient(v, 1 / FPS, axis=0); al = (ac[:, :2] * np.stack([np.cos(y), -np.sin(y)], 1)).sum(1); sp = np.linalg.norm(v, axis=1)
roll = -np.degrees(np.arctan(gaussian_filter1d(al, 14) / 32)) * .9 - np.degrees(np.gradient(y, 1 / FPS)) * .045; roll = gaussian_filter1d(np.clip(roll, -21, 21), 8)
# hentakan: tolakan fov kecil dan gegaran halus pada titik besar
big = sum(g * np.where(t >= a, np.exp(-(t - a) * 4.5), 0) for a, g in ((DROP, 1), (K1, .8), (REDA, .5), (DROP2, 1), (AKHIR, 1)))
act = np.interp(t, [0, DROP - .1, DROP, REDA, REDA + .5, DROP2 - .1, DROP2, AKHIR, AKHIR + 1, T], [.15, .2, 1, 1, .15, .2, 1, 1, .2, 0]); f = f + dram * act * .9 + big * 2.6
nz = lambda s: sum(np.sin(2 * np.pi * fr * t + s * 7.3 * i + s) * a for i, (fr, a) in enumerate(((5.3, .5), (8.9, .3), (13.7, .2)), 1)); sh = .05 * np.clip(sp / 30, 0, 1) + .55 * big + .06 * dram * act
y = y + np.radians(nz(1) * sh * .55); q = q + np.radians(nz(2) * sh * .7); roll = roll + nz(3) * sh * .9
# suasana: imbasan biru -> siang -> ribut -> reda -> senja
I = lambda xs, ys: np.interp(t, xs, ys); sm = lambda x: x * x * (3 - 2 * x); M = ['petang', 'ribut', 'reda', 'senja']
mx = sm(I([HUJAN - 1, HUJAN + 1], [0, 1])); mx = np.where(t >= REDA, 1 + sm(I([REDA, REDA + 2.6], [0, 1])), mx); mx = np.where(t >= DROP2, 2 + sm(I([DROP2, DROP2 + 2.6], [0, 1])), mx)
tau = np.maximum(t - DROP, 0); wave = 30 * tau + 45 * tau ** 2 + 14 * tau ** 3 + 900 * np.maximum(tau - 1.7, 0) ** 3; wave = np.where(wave > 6000, 1e5, wave)
SI = DROP - 1.4; scanH = np.where(t < SI, .2 + (H + 1.5) * sm(np.clip((t - .2) / (SI - .2), 0, 1)), H + 1.7 + (t - SI) * 60); scanH = np.where(t > DROP - .5, 1e4, scanH)   # imbasan siap 1.4 s sebelum drop
def kilat(tt): u = t - tt; return np.where(u < 0, 0, np.where(u < .06, 1, np.exp(-np.maximum(u - .06, 0) / .2))) * (u < 1.2)
O = dict(cam=p, yaw=y, pitch=q, roll=roll, fov=f, mx=mx, wave=wave, scanH=scanH, langit=I([DROP + .2, DROP + 3.2], [0, 2]), rain=sm(I([HUJAN + .1, HUJAN + 1.2], [0, 1])) * (1 - sm(I([REDA, REDA + 1.3], [0, 1]))), drops=.85 * sm(I([HUJAN + .7, HUJAN + 1.6], [0, 1])) * (1 - sm(I([REDA + 1, REDA + 4], [0, 1]))),
 wet=sm(I([HUJAN - .1, HUJAN + 1.4], [0, 1])) * I([0, REDA, DROP2, DROP2 + 2, DROP2 + 5.5, T], [1, 1, .6, .5, 0, 0]), b1=kilat(K1), b2=kilat(K2) * .75, far=kilat(MS['kilatJauh']) * .45, cerah=gaussian_filter1d(I([0, DROP2 - .2, DROP2 + .6, DROP2 + 4.6, DROP2 + 6, T], [1, 1, 1.13, 1.13, 1.04, 1.04]), 12), naik=sm(I([0, .5], [0, 1])), wind=I([0, HUJAN - 1, HUJAN + 1, REDA, REDA + 3, T], [.5, .6, 2, 2, .7, .5]))
json.dump({'fps': FPS, 'kunci': ['e', 'n', 'z'] + list(O)[1:], 'mood': M, 'data': [[round(float(z), 5) for z in np.concatenate([np.atleast_1d(O[c][i]) for c in O])] for i in range(N)]}, open('data/laluan.json', 'w'), separators=(',', ':'))
# semakan: jarak dari permukaan (peta tinggi ao.png), halangan [timur, utara, jejari, tinggi], halaju, putaran
bad = []; mn = 99; G = TP['petak']; hm = None
import cv2; ao = cv2.imread('data/ao.png')
if ao is not None and ao.shape[0] > 2: hm = ao[:, :, 0] / 255 * G['tinggiMaks']
else: print('AMARAN: data/ao.png masih kosong, langgar bangunan TIDAK disemak (node scene/render.mjs 540 kerja/topo topo && python3 tools/orto.py)')
KW = np.array(TP['kawasan'], 'f4').reshape(-1, 2)
def sendiri(c): import cv2; return len(KW) > 2 and cv2.pointPolygonTest(KW, (float(c[0]), float(c[1])), False) >= 0   # bangunan sendiri tidak dikira jiran
try: JR = [w for w in json.load(open('data/osm.json'))['ways'] if w['k'] == 'bina' and not sendiri(np.mean(w['p'], 0))]
except Exception: JR = []
JR = [(np.array(w['p']).min(0) - 1.5, np.array(w['p']).max(0) + 1.5, w.get('h', 7)) for w in JR]; JR = [b for b in JR if hm is None or not (G['x0'] < b[0][0] and b[1][0] < G['x1'] and G['n0'] < b[0][1] and b[1][1] < G['n1'])]
OB = [(PE, PN, H * .12, H)] + TP['halangan']
for i in range(N):
    e, n, z = p[i]
    if hm is not None:
        h, wd = hm.shape; u, vv = int((e - G['x0']) / (G['x1'] - G['x0']) * wd), int((G['n1'] - n) / (G['n1'] - G['n0']) * h); r = max(2, int(1.2 / (G['x1'] - G['x0']) * wd))
        if 3 < u < wd - 3 and 3 < vv < h - 3:
            c = z - hm[max(0, vv - r):vv + r, max(0, u - r):u + r].max(); mn = min(mn, c)
            if c < 1.3: bad.append((round(t[i], 2), 'permukaan', round(float(c), 2)))
    for o in OB:
        if np.hypot(e - o[0], n - o[1]) < o[2] + .5 and z < o[3] + .4: bad.append((round(t[i], 2), 'halangan', [round(float(a), 1) for a in o[:2]]))
    for a, b, h_ in JR:
        if a[0] < e < b[0] and a[1] < n < b[1] and z < h_ + 1: bad.append((round(t[i], 2), 'bangunan jiran', [round(float(x)) for x in (a + b) / 2]))
    if z < 1.2: bad.append((round(t[i], 2), 'terlalu rendah', round(float(z), 2)))
print('jarak minimum', round(float(mn), 2), 'm; halaju maks', sp.max().round(1), 'm/s pada', t[sp.argmax()].round(2), 's; pusingan maks', np.degrees(abs(np.gradient(y, 1 / FPS))).max().round(), 'darjah/s pada', float(t[np.argmax(abs(np.gradient(y)))].round(2)), 's (elok bawah 170); senget', roll.min().round(), roll.max().round())
kump = []   # sambung bingkai berturutan menjadi satu julat
for a, s, x in bad:
    for q in kump:
        if q[2] == s and a - q[1] < .12 and (s == 'permukaan' or s == 'terlalu rendah' or q[3] == x): q[1] = a; q[3] = min(q[3], x) if isinstance(x, float) else x; break
    else: kump.append([a, a, s, x])
for a, b, s, x in kump: print(f'  LANGGAR {float(a):.2f}-{float(b):.2f} s: {s} {x}')
if not bad: print('tiada pelanggaran')
print('halaju setiap saat', ' '.join(f'{s}:{sp[s * 60]:.0f}' for s in range(T)))
