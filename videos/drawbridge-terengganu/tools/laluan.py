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
_r = np.radians(2.7)
def D(x, y): return (.8 + x * np.cos(_r) - y * np.sin(_r), 1.55 + x * np.sin(_r) + y * np.cos(_r))   # paksi jambatan (x = ke timur merentas jalan, y = ke utara sepanjang jalan) -> dunia
def b(masa, x, y, z, lx, ly, lz, fov): return (masa, (*D(x, y), z), (*D(lx, ly), lz), fov)
BT = next(q for q in TP['bot'] if q.get('tanda'))   # bot bendera: bergerak lurus; bendera di buritan
def bot(masa): (x0, y0), (x1, y1) = BT['p']; l = np.hypot(x1 - x0, y1 - y0); u = (BT['s'] + BT['v'] * masa) / l; return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
def ekor(masa, jauh, sisi, z, lz, fov): e, n = bot(masa); return (masa, (e - 9.05 - jauh, n - 1.36 + sisi, z), (0, 0, lz), fov)   # kamera mengekor bendera: jauh = meter di belakang bendera, sisi = meter ke utara
KUNCI = [
    b(0, -238, -16, 3.2, 0, 0, 44, 60), b(2.4, -228, -18, 5, 0, 0, 45, 60), b(4.2, -214, -30, 28, 0, 0, 42, 61), b(5.2, -202, -58, 62, 0, 0, 36, 61), b(DROP, -184, -96, 86, 0, 0, 30, 62),   # imbasan dari air, naik
    b(7, -128, -152, 84, 0, -8, 31, 68), b(8, -54, -182, 63, 0, -20, 33, 74), b(8.9, -7, -156, 43, 0, 0, 37, 79), b(9.9, 0, -95, 33.5, 0, 38, 38, 84), b(10.8, 0, -39, 32.5, 0, 70, 37, 86), b(11.7, 0, 24, 33.5, -2, 120, 33, 86),   # menyelinap di bawah dua jambatan kaca
    b(12.6, -8, 82, 37, -66, 150, 22, 80), b(13.6, -58, 116, 30, -130, 62, 18, 76), b(14.6, -116, 96, 16, -46, 10, 36, 73), b(15.5, -160, 62, 8, 0, 4, 40, 68), b(16.5, -192, 24, 5.6, 0, 0, 34, 64), ekor(17.4, 21, 2.5, 6.6, 26, 62),   # rendah atas air dalam ribut, bot bendera di depan
    ekor(18.1, 11.5, .9, 7.9, 20, 61), ekor(18.8, 7.6, .4, 8.3, 19, 60), ekor(19.4, 5.6, .7, 8.7, 20, 60), ekor(19.95, -1.5, 4.6, 13, 28, 61),   # mengekor bendera ADAMZAK11, kemudian naik melepasinya
    b(20.7, -114, 26, 31, 0, 2, 40, 62), b(21.5, -82, 66, 60, 0, 4, 42, 61), b(22.5, -14, 112, 88, 0, 0, 40, 61), b(23.9, 88, 92, 82, 0, 0, 36, 60), b(25.1, 142, 34, 56, 0, 0, 35, 60), b(DROP2, 150, 4, 46, 0, 0, 34, 60),   # naik mengelilingi menara, matahari terbenam, jambatan diangkat
    b(27, 108, 0, 39, 0, 0, 34, 70), b(27.9, 48, -1, 32, -40, -12, 32, 82), b(28.55, 6, -2, 29, -30, -42, 40, 86), b(29.25, -36, -4, 28, -18, -42, 46, 86), b(30.2, -80, -26, 28, -12, -36, 46, 78),   # terjun di celah jambatan terbuka, memusing menara
    b(31.2, -98, 8, 25, 0, -4, 43, 72), b(32.4, -122, 60, 20, 0, 6, 42, 66), b(33.5, -120, 104, 32, 0, 14, 46, 64), b(34.8, -86, 92, 56, 2, 24, 54, 66), b(36, -60, 84, 86, 4, -8, 54, 67), b(37.2, -54, 90, 114, 8, -80, 36, 66), b(AKHIR, -60, 100, 116, 4, -50, 36, 64),   # naik sisi menara, bandar nampak
    b(39.6, -98, 126, 88, 0, -8, 30, 60), b(42, -148, 142, 42, 0, 0, 10, 57), b(T, -160, 148, 32, 0, 0, 7, 56)]   # undur, tajuk
KUNCI_TERUS = [(REDA + .2, DROP2 + .1), (AKHIR + .2, T + 9)]   # tempoh pandangan dikunci terus pada sasaran
# =================
kt = np.array([q[0] for q in KUNCI], float); P, L = (np.array([q[i] for q in KUNCI], float) for i in (1, 2)); assert (np.diff(kt) > 0).all(), 'masa kunci mesti menaik'
S = CubicSpline(kt, P, bc_type='clamped'); p = S(t); p[:, 2] = gaussian_filter1d(PchipInterpolator(kt, P[:, 2])(t), 12, mode='nearest'); d = L - P;   # tinggi tanpa lajakan, supaya kamera tidak terbenam
g1 = lambda x, s: gaussian_filter1d(x, s, mode='nearest')
yaw = np.unwrap(np.arctan2(d[:, 0], d[:, 1])); y = g1(PchipInterpolator(kt, yaw)(t), 7); q = g1(PchipInterpolator(kt, np.arctan2(d[:, 2], np.hypot(d[:, 0], d[:, 1])))(t), 7); f = g1(PchipInterpolator(kt, [z[3] for z in KUNCI])(t), 6)
Q = PchipInterpolator(kt, L)(t) - p; w = np.clip(sum(np.clip(np.minimum((t - a) / 1.3, (b - t) / .35), 0, 1) for a, b in KUNCI_TERUS), 0, 1); w = g1(w, 5)
y2 = np.arctan2(Q[:, 0], Q[:, 1]); y2 = y + (y2 - y + np.pi) % (2 * np.pi) - np.pi; y = y * (1 - w) + y2 * w; q = q * (1 - w) + np.arctan2(Q[:, 2], np.hypot(Q[:, 0], Q[:, 1])) * w
v = np.gradient(p, 1 / FPS, axis=0); ac = np.gradient(v, 1 / FPS, axis=0); al = (ac[:, :2] * np.stack([np.cos(y), -np.sin(y)], 1)).sum(1); sp = np.linalg.norm(v, axis=1)
roll = -np.degrees(np.arctan(gaussian_filter1d(al, 14) / 62)) * .9 - np.degrees(np.gradient(y, 1 / FPS)) * .045; roll = gaussian_filter1d(np.clip(roll, -16, 16), 8)
# hentakan: tolakan fov kecil dan gegaran halus pada titik besar
big = sum(g * np.where(t >= a, np.exp(-(t - a) * 4.5), 0) for a, g in ((DROP, 1), (K1, .8), (REDA, .5), (DROP2, 1), (AKHIR, 1)))
act = np.interp(t, [0, DROP - .1, DROP, REDA, REDA + .5, DROP2 - .1, DROP2, AKHIR, AKHIR + 1, T], [.15, .2, 1, 1, .15, .2, 1, 1, .2, 0]); f = f + dram * act * .9 + big * 2.6
nz = lambda s: sum(np.sin(2 * np.pi * fr * t + s * 7.3 * i + s) * a for i, (fr, a) in enumerate(((5.3, .5), (8.9, .3), (13.7, .2)), 1)); sh = .05 * np.clip(sp / 30, 0, 1) + .55 * big + .06 * dram * act
y = y + np.radians(nz(1) * sh * .55); q = q + np.radians(nz(2) * sh * .7); roll = roll + nz(3) * sh * .9
# suasana: imbasan biru -> siang -> ribut -> reda -> senja
I = lambda xs, ys: np.interp(t, xs, ys); sm = lambda x: x * x * (3 - 2 * x); M = ['petang', 'ribut', 'reda', 'senja', 'malam']; G0, G1 = MS['malam']
mx = sm(I([HUJAN - 1, HUJAN + 1], [0, 1])); mx = np.where(t >= REDA, 1 + sm(I([REDA, REDA + 2.2], [0, 1])), mx); mx = np.where(t >= REDA + 2.4, 2 + sm(I([REDA + 2.4, G0 - .2], [0, 1])), mx); mx = np.where(t >= G0, 3 + sm(I([G0, G1], [0, 1])), mx)
tau = np.maximum(t - DROP, 0); wave = 30 * tau + 45 * tau ** 2 + 14 * tau ** 3 + 9000 * np.maximum(tau - 1.3, 0) ** 3; wave = np.where(wave > 6000, 1e5, wave)
SI = DROP - 1.4; scanH = np.where(t < SI, .2 + (H + 1.5) * sm(np.clip((t - .2) / (SI - .2), 0, 1)), H + 1.7 + (t - SI) * 60); scanH = np.where(t > DROP - .5, 1e4, scanH)   # imbasan siap 1.4 s sebelum drop
def kilat(tt): u = t - tt; return np.where(u < 0, 0, np.where(u < .06, 1, np.exp(-np.maximum(u - .06, 0) / .2))) * (u < 1.2)
tl = np.maximum(t - DROP2, 0); lampR = np.where(t < DROP2, 0, 30 + 95 * tl + 150 * tl ** 2 + 60 * tl ** 3); neon = np.where(t < DROP2, 0, I([DROP2, DROP2 + .05, DROP2 + .1, DROP2 + .17, DROP2 + .24, DROP2 + .5, DROP2 + 1.6], [1.5, 1.4, .35, .3, 1.5, 1.35, 1]))   # jambatan berkelip sekali, kemudian menyala; bandar menyusul
warna = sm(I([30, 30.12], [0, 1])) + sm(I([34, 34.12], [0, 1])) + sm(I([AKHIR, AKHIR + .6], [0, 1])); buka = sm(I(MS['angkat'], [0, 1])) - sm(I(MS['turun'], [0, 1]))
O = dict(cam=p, yaw=y, pitch=q, roll=roll, fov=f, mx=mx, wave=wave, scanH=scanH, langit=I([DROP + .2, DROP + 3.2], [0, 2]), rain=sm(I([HUJAN + .1, HUJAN + 1.2], [0, 1])) * (1 - sm(I([REDA - .5, REDA + .35], [0, 1]))), drops=.85 * sm(I([HUJAN + .7, HUJAN + 1.6], [0, 1])) * (1 - sm(I([REDA - .4, REDA + .4], [0, 1]))),
 wet=sm(I([HUJAN - .1, HUJAN + 1.4], [0, 1])) * I([0, REDA, DROP2, T], [1, 1, .8, .55]), b1=kilat(K1), b2=kilat(K2) * .75, far=kilat(MS['kilatJauh']) * .45, cerah=np.ones(N), naik=sm(I([0, .5], [0, 1])), neon=neon, lampR=lampR, warna=warna, buka=buka, wind=I([0, HUJAN - 1, HUJAN + 1, REDA, REDA + 3, T], [.5, .6, 2, 2, .7, .5]))
json.dump({'fps': FPS, 'kunci': ['e', 'n', 'z'] + list(O)[1:], 'mood': M, 'data': [[round(float(z), 5) for z in np.concatenate([np.atleast_1d(O[c][i]) for c in O])] for i in range(N)]}, open('data/laluan.json', 'w'), separators=(',', ':'))
# semakan: jarak 3D dari jambatan (node scene/render.mjs 270 kerja/x bucu -> kerja/bucu0.f32, bucu1.f32), bangunan jiran, air dan tanah, halaju, pusingan
from scipy.spatial import cKDTree
bad = []; rasa = np.full(N, 99.)
if os.path.exists('kerja/bucu0.f32'):
    KD = [cKDTree(np.fromfile(f'kerja/bucu{i}.f32', 'f4').reshape(-1, 3)) for i in (0, 1)]
    for i in (0, 1): sel = (buka < .999) if i == 0 else (buka > .001); rasa[sel] = np.minimum(rasa[sel], KD[i].query(p[sel])[0])
    for i in np.where(rasa < 4.5)[0]: bad.append((t[i], 'jambatan', round(float(rasa[i]), 1)))
else: print('AMARAN: kerja/bucu0.f32 tiada, langgar jambatan TIDAK disemak')
import cv2; KT = [(cv2.boxPoints(((e, n), (w, dd), np.degrees(r))), h) for e, n, w, dd, h, r, _ in TP['menaraBandar']] + [(np.array(w['p'], 'f4'), w.get('h', 7)) for w in json.load(open('data/osm.json'))['ways'] if w['k'] == 'bina' and not any(np.hypot(np.mean(w['p'], 0)[0] - q[0], np.mean(w['p'], 0)[1] - q[1]) < q[2] for q in TP['buangBangunan'])]
for i in range(0, N, 3):
    e, n, z = p[i]; darat = any(cv2.pointPolygonTest(np.array(P_, 'f4'), (float(e), float(n)), False) >= 0 for P_ in TP['laut']['darat'])
    for P_, h_ in KT:
        if z < h_ + 4 and cv2.pointPolygonTest(P_.astype('f4'), (float(e), float(n)), True) > -5: bad.append((t[i], 'bangunan jiran', round(float(h_), 1)))
    if z < (16 if darat else 1.6): bad.append((t[i], 'terlalu rendah atas ' + ('darat' if darat else 'air'), round(float(z), 1)))
PJB = {'lautDalam': (17, 9.2), 'pukatHijau': (12.5, 6)}; rb = np.full(N, 99.)   # jarak kamera dari kotak setiap bot (bendera termasuk)
for B in TP['bot']:
    P_ = np.array(B['p'], float); s_ = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P_, axis=0).T))]); u = B['s'] + B['v'] * t; c = np.stack([np.interp(u, s_, P_[:, i]) for i in (0, 1)], 1); w_ = np.clip(np.searchsorted(s_, u) - 1, 0, len(P_) - 2); h = P_[w_ + 1] - P_[w_]; h /= np.linalg.norm(h, axis=1)[:, None]; L_, H_ = PJB.get(B['jenis'], (9, 3)); q_ = p[:, :2] - c; a_ = (q_ * h).sum(1); m_ = q_[:, 0] * -h[:, 1] + q_[:, 1] * h[:, 0]
    rb = np.minimum(rb, np.linalg.norm([np.maximum(abs(a_) - L_ / 2, 0), np.maximum(abs(m_) - 2.4, 0), np.maximum(p[:, 2] - H_, 0)], axis=0))
    if B.get('tanda'): z_ = (a_ + 9.05) * 1.0; print('bendera: jarak kamera', ' '.join(f'{x:.1f}s {np.linalg.norm([z_[int(x * 60)], m_[int(x * 60)] + 1.36, p[int(x * 60), 2] - 7.1]):.1f}m' for x in np.arange(17, 20.6, .4)))
for i in np.where(rb < 1.4)[0]: bad.append((t[i], 'bot', round(float(rb[i]), 1)))
print('jarak minimum dari bot', rb.min().round(1), 'm pada', t[rb.argmin()].round(2), 's')
print('jarak minimum dari jambatan', rasa.min().round(1), 'm pada', t[rasa.argmin()].round(2), 's; halaju maks', sp.max().round(1), 'm/s pada', t[sp.argmax()].round(2), 's; pusingan maks', np.degrees(abs(np.gradient(y, 1 / FPS))).max().round(), 'darjah/s pada', float(t[np.argmax(abs(np.gradient(y)))].round(2)), 's; senget', roll.min().round(), roll.max().round())
kump = []
for a, s, x in bad:
    for q in kump:
        if q[2] == s and a - q[1] < .12: q[1] = a; q[3] = min(q[3], x); break
    else: kump.append([a, a, s, x])
for a, b_, s, x in kump: print(f'  LANGGAR {float(a):.2f}-{float(b_):.2f} s: {s} {x}')
if not bad: print('tiada pelanggaran')
print('halaju setiap saat', ' '.join(f'{s}:{sp[s * 60]:.0f}' for s in range(T)))
