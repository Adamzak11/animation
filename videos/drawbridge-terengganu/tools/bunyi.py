# Campuran akhir: muzik + kesan bunyi ikut masa dalam scene/tapak.json -> assets/audio/campuran.wav
import subprocess, wave, json, numpy as np
from scipy.signal import butter, sosfilt
TP = json.load(open('scene/tapak.json')); MS = TP['masa']; T = MS['tamat']; DROP, HUJAN, REDA, DROP2, AKHIR = (MS[k] for k in ('drop', 'hujan', 'reda', 'drop2', 'akhir')); sr = 48000; N = T * sr
def L(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '2', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'f4').reshape(-1, 2).astype('f8')
S = {k: L(f'assets/audio/sfx_{k}.mp3') for k in ('imbas', 'gelombang', 'desir', 'desir2', 'hujan', 'guruh', 'angin')}
S = {k: v / np.sqrt(np.mean(v[np.abs(v).max(1) > .02 * np.abs(v).max()] ** 2)) * .1 for k, v in S.items()}   # purata tenaga disamakan
def on(x): e = np.abs(x).max(1); return int(np.argmax(e > .25 * e.max()))
out = np.zeros((N, 2)); lp = lambda x, f, k='low', o=2: sosfilt(butter(o, f / (sr / 2), k, output='sos'), x, axis=0)
def put(x, t, db, fi=.005, fo=.15, pan=0, at=0):
    x = x.copy(); n = len(x); a, b = int(fi * sr), int(fo * sr); x[:a] *= np.linspace(0, 1, a)[:, None]; x[-b:] *= np.linspace(1, 0, b)[:, None]; x *= 10 ** (db / 20) * np.array([1 - max(pan, 0) * .6, 1 + min(pan, 0) * .6])
    s = int(t * sr) - at; k = max(0, -s); e = min(N, s + n)
    if e > s + k: out[s + k:e] += x[k:e - s]
def loop(x, d, sampul, xf=1.0):
    m, f = int(d * sr), int(xf * sr); y = np.zeros((m + len(x), 2)); p = 0
    while p < m:
        z = x.copy()
        if p: z[:f] *= np.sin(np.linspace(0, np.pi / 2, f))[:, None]
        z[-f:] *= np.cos(np.linspace(0, np.pi / 2, f))[:, None]; y[p:p + len(z)] += z; p += len(z) - f
    return y[:m] * np.interp(np.arange(m) / sr, *sampul)[:, None]
im = S['imbas'][:int((DROP - .1) * sr)]; put(im, .1, -8, .4, .6)
g = np.tanh(S['gelombang'] * 2) / 2
for a, db in ((DROP, 4), (DROP2, 1), (AKHIR, 0)): put(g, a, db, at=on(g))
d = REDA + .75 - HUJAN; put(loop(lp(S['hujan'], 350, 'high'), d, ([0, 1.3, d - 2, d - .2, d], [0, 1, 1, 0, 0])), HUJAN, 10)   # Gemini dua kali menilai hujan terlalu perlahan pada 6 dB
h = lp(np.tanh(S['guruh'] * 2.2) / 2.2, 45, 'high'); put(h, MS['kilat'][0], 10, at=on(h), fo=1.5); put(lp(h, 900), MS['kilatJauh'] + .05, 0, at=on(h), fo=1.5); put(h[:, ::-1], MS['kilat'][1], 5, at=on(h), fo=1.5)
d = DROP2 + .2 - REDA - .2; put(loop(S['angin'], d, ([0, 1.5, d - 1.4, d], [0, 1, 1, 0])), REDA + .2, -2); d = T - AKHIR - 1
if d > 1.5: put(loop(S['angin'], d, ([0, min(2, d / 2), d], [0, 1, .2])), AKHIR + 1, -6)
# kain bendera berkibar, suis lampu dan deru jambatan: dijana dengan kod
rg = np.random.default_rng(11); bg = lambda s: rg.standard_normal((int(s * sr), 2)); tt = lambda s: np.arange(int(s * sr)) / sr
bt = TP.get('benderaDekat')
if bt:
    d = bt[1] - bt[0]; u = tt(d); ph = 2 * np.pi * np.cumsum(7.2 + 1.6 * np.sin(u * 2.3) + .8 * np.sin(u * 5.1)) / sr; e = np.clip(np.sin(ph), 0, 1) ** 5 * (.6 + .4 * np.sin(u * 3.7 + 1)) + .5 * np.clip(np.sin(ph * 1.5 + 1), 0, 1) ** 9
    k = lp(lp(bg(d), 2600), 190, 'high') * (e * np.interp(u, [0, d * .55, d * .85, d], [.12, .6, 1, 0]))[:, None]; put(k / np.abs(k).max() * .5, bt[0], 0)
for i, (a, g_) in enumerate(((0, 1), (.09, .45), (.24, .8))): u = tt(.35); z = lp(bg(.35), 3200) * np.exp(-u * 70)[:, None] * .5 + (np.sin(2 * np.pi * 74 * u) * np.exp(-u * 16))[:, None] * .5; put(z * g_ * .7, DROP2 + a, 0, .001, .1, (0, -.5, .5)[i])
for a, b in (MS['angkat'], MS['turun']): d = b - a; u = tt(d); z = lp(bg(d), 120) * 6 + lp(lp(bg(d), 700), 300, 'high') * .5 * (.6 + .4 * np.sin(2 * np.pi * 5.5 * u))[:, None]; put(z / np.sqrt(np.mean(z ** 2)) * .1, a, -9, .8, 1)
pk = lambda x: int(np.argmax(np.convolve((x ** 2).sum(1), np.ones(2400) / 2400, 'same')))
for i, (a, db, pan) in enumerate(TP['desir']): x = S['desir2' if i % 2 else 'desir']; put(x, a, db - 2, .05, .3, pan, at=pk(x))   # masa dron melintas dekat sesuatu
m = L('assets/audio/muzik.wav')[:N]; t = np.arange(len(m)) / sr
m = m * 10 ** (np.interp(t, [0, HUJAN - .1, HUJAN + .6, MS['kilat'][0] - .05, MS['kilat'][0] + .02, MS['kilat'][0] + .7, REDA], [0, 0, -1, -1, -3, -1, 0]) / 20)[:, None]
y = out * .8; y[:len(m)] += m * 1.12; y *= np.interp(np.arange(N) / sr, [0, T - .8, T], [1, 1, 0])[:, None]
w = wave.open('assets/audio/campuran-mentah.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(y / max(1, np.abs(y).max() / .98), -1, 1) * 32767).astype('<i2').tobytes()); w.close()
q = subprocess.run(['ffmpeg', '-hide_banner', '-y', '-i', 'assets/audio/campuran-mentah.wav', '-af', 'loudnorm=I=-13.5:TP=-1.3:LRA=14:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
gain = -13.6 - float(json.loads(q[q.rindex('{'):])['input_i']); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'assets/audio/campuran-mentah.wav', '-af', f'volume={gain}dB,aresample=192000,alimiter=limit=0.84:attack=3:release=60:level=0,aresample=48000', '-c:a', 'pcm_s16le', 'assets/audio/campuran.wav'], check=True)
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', 'assets/audio/campuran.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr.split('Summary:')[1]; print('sasaran: I kira-kira -14 LUFS, puncak -1 dBFS atau kurang'); print('\n'.join(l for l in r.split('\n') if 'I:' in l or 'Peak:' in l))
