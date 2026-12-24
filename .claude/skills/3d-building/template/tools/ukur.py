# Ukur bangunan daripada beberapa bingkai dron + satelit (bundle adjustment) -> data/ukur.json dan scene/semak.json
#   python3 tools/ukur.py [data/titik-piksel.json]
# Fail masukan (contoh penuh: references/ukur.md):
# { "satelit": {"mpp": 0.148, "asal": [790, 650]},                 meter setiap piksel; piksel yang jatuh pada lat/lon asal
#   "bingkai": {"30.0": {"saiz": [1280, 720], "tekaan": [25,-52,41,-40,-29]}, ...},   tekaan kamera: timur, utara, tinggi, arah (0=utara, 90=timur), condong
#   "titik": {"puncak": {"sat": [x,y], "30.0": [x,y], "36.0": [x,y], "h": 0}, ...},    piksel titik yang sama; "h" hanya untuk titik yang tingginya diketahui (tanah = 0)
#   "tegak": [["tapakKiri","atasKiri"], ...] }                       pasangan bawah/atas tepi menegak
# Titik perlu kelihatan dalam sekurang-kurangnya dua pandangan (satelit dikira satu), atau satu bingkai + "h".
import json, sys, numpy as np
from scipy.optimize import least_squares
from scipy.sparse import lil_matrix
D = np.pi / 180; I0 = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'data/titik-piksel.json')); S, F, P = I0.get('satelit'), I0['bingkai'], I0['titik']
FN, N = list(F), list(P); n, m = len(N), len(FN); ix = {k: i for i, k in enumerate(N)}
lemah = [k for k, p in P.items() if len([q for q in p if q != 'h']) + ('h' in p) < 2]
if lemah: sys.exit('titik ini hanya nampak dalam satu pandangan, tambah pandangan atau "h": ' + ', '.join(lemah))
def R(y, p, r):
    cy, sy, cp, sp = np.cos(y), np.sin(y), np.cos(p), np.sin(p); f = np.array([sy * cp, cy * cp, sp]); q = np.array([cy, -sy, 0]); u = np.cross(q, f); c, s = np.cos(r), np.sin(r); return np.array([c * q + s * u, s * q - c * u, f])
def proj(c, f, X, w): q = (X - c[:3]) @ R(*c[3:6]).T; z = np.maximum(q[:, 2], 1.); return np.stack([w[0] / 2 + f * q[:, 0] / z, w[1] / 2 + f * q[:, 1] / z], 1)
g = lambda s: np.array([(s[0] - S['asal'][0]) * S['mpp'], (S['asal'][1] - s[1]) * S['mpp']])
Is = [i for i, k in enumerate(N) if S and 'sat' in P[k]]; Gs = np.array([g(P[N[i]]['sat']) for i in Is]).reshape(-1, 2)
V = [([i for i, k in enumerate(N) if b in P[k]], np.array([P[k][b] for k in N if b in P[k]], float), F[b]['saiz']) for b in FN]
W0 = V[0][2][0]; mid = Gs.mean(0) if len(Gs) else np.zeros(2)
def awal(c0, f):       # letak titik tanpa satelit di tempat sinar kamera pertama jumpa aras 3 m
    X = np.zeros((n, 3))
    for i, k in enumerate(N):
        h = P[k].get('h'); z = 3. if h is None else h
        if i in Is: X[i] = [*Gs[Is.index(i)], z]; continue
        X[i] = [*mid, z]
        for j, b in enumerate(FN):
            if b not in P[k]: continue
            q = np.array([(P[k][b][0] - V[j][2][0] / 2) / f, (P[k][b][1] - V[j][2][1] / 2) / f, 1]) @ R(*c0[j][3:6]); t = (z - c0[j][2]) / q[2] if abs(q[2]) > 1e-6 else -1
            if 2 < t < 400: X[i] = c0[j][:3] + q * t; break
    return X
Hw = np.array([20. if 'h' in P[k] else .03 for k in N]); TG = [(ix[a], ix[b]) for a, b in I0.get('tegak', [])]
un = lambda v: (v[:n * 3].reshape(n, 3), [v[n * 3 + 6 * j:n * 3 + 6 * j + 6] for j in range(m)], v[-3] * W0, v[-2:])
def res(v, H0):
    X, c, f, t = un(v); r = [((X[Is, :2] + X[Is, 2:3] * t - Gs) / (S['mpp'] if S else 1) / 3).ravel()] + [((proj(c[j], f, X[I], w) - G) / 2).ravel() for j, (I, G, w) in enumerate(V)]
    return np.concatenate(r + [(X[:, 2] - H0) * Hw] + [(X[a, :2] - X[b, :2]) * 20 for a, b in TG] + [t * 2, [(v[-3] - .8) * 3]])
def jarang(nv, nr):
    J = lil_matrix((nr, nv), dtype=int); r = 0
    for i in Is: J[r:r + 2, i * 3:i * 3 + 3] = 1; J[r:r + 2, -2:] = 1; r += 2
    for j, (I, _, _) in enumerate(V):
        for i in I: J[r:r + 2, i * 3:i * 3 + 3] = 1; J[r:r + 2, n * 3 + 6 * j:n * 3 + 6 * j + 6] = 1; J[r:r + 2, -3] = 1; r += 2
    for i in range(n): J[r, i * 3 + 2] = 1; r += 1
    for a, b in TG:
        for q in (0, 1): J[r, a * 3 + q] = J[r, b * 3 + q] = 1; r += 1
    J[r:, -3:] = 1; return J
best = None; rng = np.random.default_rng(1)
for cuba in range(8):   # beberapa titik mula, supaya tekaan kamera yang kasar pun boleh
    c0 = [np.array([*F[b]['tekaan'][:3], F[b]['tekaan'][3] * D, F[b]['tekaan'][4] * D, 0]) + (0 if cuba == 0 else rng.normal(0, 1, 6) * [8, 8, 5, .15, .1, 0]) for b in FN]; f0 = [.7, .9, .6, 1.1][cuba % 4]
    X0 = awal(c0, f0 * W0); H0 = np.array([P[k].get('h', 3.) for k in N], float); v0 = np.concatenate([X0.ravel(), *c0, [f0, 0, 0]])
    try: o = least_squares(res, v0, args=(H0,), loss='soft_l1', jac_sparsity=jarang(len(v0), len(res(v0, H0))), x_scale='jac', max_nfev=120)
    except Exception as e: print('cubaan', cuba, 'gagal:', e); continue
    if best is None or o.cost < best.cost * .99: best = o; print('cubaan', cuba, 'kos', round(o.cost, 1))
    if best is not None and best.cost < .9 * sum(len(I) for I, _, _ in V): break
X, C, f, tilt = un(best.x); print('fokus', round(f), 'px; satelit condong', np.round(tilt, 2)); E = {k: {} for k in N}
for j, (I, G, w) in enumerate(V):
    e = np.hypot(*(proj(C[j], f, X[I], w) - G).T); print(f'bingkai {FN[j]}: median {np.median(e):.1f} px, paling besar {e.max():.1f} px; kamera', np.round(C[j][:3], 1), 'arah', np.round(C[j][3:] / D))
    for i, x in zip(I, e): E[N[i]][FN[j]] = round(float(x), 1)
for i, e in zip(Is, np.hypot(*((X[Is, :2] + X[Is, 2:3] * tilt - Gs) / S['mpp']).T) if len(Is) else []): E[N[i]]['sat'] = round(float(e), 1)
buruk = {k: v for k, v in E.items() if v and max(v.values()) > 6}; print('SEMAK titik ini (ralat > 6 px, mungkin tersalah klik):', buruk or 'tiada')
try: lama = json.load(open('data/ukur.json'))
except Exception: lama = {}
json.dump({**{k: lama[k] for k in ('kereta', 'motosikal') if k in lama}, 'nota': 'Meter; x timur, y utara, z atas. Dikira oleh tools/ukur.py.', 'titik': {**{k: v for k, v in lama.get('titik', {}).items() if k not in ix}, **{k: [round(float(q), 2) for q in X[i]] for i, k in enumerate(N)}}, 'kamera': [{'bingkai': b, 'saiz': F[b]['saiz'], 'f': round(float(f), 1), 'p': np.round(C[j], 5).tolist()} for j, b in enumerate(FN)]}, open('data/ukur.json', 'w'), indent=0)
json.dump([{'id': 'S' + b, 'mood': 'cerah', 'p': np.round(C[j], 5).tolist(), 'f': round(float(f) * 720 / F[b]['saiz'][1], 1)} for j, b in enumerate(FN)], open('scene/semak.json', 'w'))
np.set_printoptions(suppress=True)
for i, k in enumerate(N): print(f'{k:12s}', np.round(X[i], 2), E[k])
