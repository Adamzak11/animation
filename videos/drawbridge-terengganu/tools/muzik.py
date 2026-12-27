# Susun muzik ikut bar supaya drop jatuh pada masa dalam scene/tapak.json -> assets/audio/muzik.wav, data/rentak.json
#   python3 tools/muzik.py --analisis     dengar strukturnya dahulu: tenaga setiap bar dan hentakan kuat dalam muzik mentah
#   python3 tools/muzik.py                susun ikut "muzik.potong": [[masa video, masa muzik mentah, panjang, dB tambahan, buang bas bawah Hz ini (dua yang akhir pilihan)], ...] (saat; 120 BPM, jadi guna gandaan 2 s)
import subprocess, json, sys, wave, numpy as np
from scipy.signal import butter, sosfilt
TP = json.load(open('scene/tapak.json')); MS = TP['masa']; T = MS['tamat']; D = MS['drop']; sr = 48000
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'assets/audio/muzik-mentah.mp3', '-ac', '2', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'f4').reshape(-1, 2).astype('f8')
def sampul(y, dur):
    m = y.mean(1); lo = sosfilt(butter(4, [35 / (sr / 2), 160 / (sr / 2)], 'band', output='sos'), m); h = sr // 60; e = np.array([np.sqrt(np.mean(lo[i * h:(i + 1) * h] ** 2)) for i in range(int(min(dur, len(y) / sr) * 60))]); on = np.maximum(e - np.concatenate([[0] * 4, e[:-4]]), 0); on /= max(np.percentile(on, 99.5), 1e-9)
    pk = [i / 60 for i in range(2, len(on) - 2) if on[i] > .6 and on[i] == on[max(0, i - 8):i + 9].max()]; return m, on, pk
def bar(m, s): return ' '.join(f'{i}:{20 * np.log10(np.sqrt(np.mean(m[i * sr:(i + s) * sr] ** 2)) + 1e-6):.0f}' for i in range(0, int(len(m) / sr) - s + 1, s))
if '--analisis' in sys.argv:
    m, on, pk = sampul(x, 1e9); print('panjang', round(len(x) / sr, 1), 's\ndB setiap 2 s:', bar(m, 2), '\nhentakan kuat:', [round(p, 2) for p in pk]); print(f'Pilih potongan supaya bahagian paling kuat bermula pada {D} s dan {MS["drop2"]} s, dan pukulan akhir pada {MS["akhir"]} s.'); sys.exit()
y = np.zeros((int((T + .5) * sr), 2)); xf = int(.012 * sr)
for i, (v, m, d, *db) in enumerate(TP['muzik']['potong']):
    ek = TP['muzik']['potong'][i + 1:i + 2]; xo = int(.35 * sr) if ek and len(ek[0]) > 4 else xf   # ekor panjang sebelum bahagian ringan
    a, b = int(v * sr), int(m * sr); n = min(int(d * sr) + xo, len(x) - b, len(y) - a + xo); pre = xf if i else 0; s = x[b - pre:b + n].copy(); f = np.ones(len(s))
    if len(db) > 1: s = sosfilt(butter(2, db[1] / (sr / 2), 'high', output='sos'), s, axis=0)   # bas dibuang supaya melodi terasa ringan
    if pre: f[:pre] = np.sin(np.linspace(0, np.pi / 2, pre))
    f[-xo:] *= np.cos(np.linspace(0, np.pi / 2, xo)); s *= f[:, None] * 10 ** ((db[0] if db else 0) / 20); k = a - pre; e = min(len(y), k + len(s)); y[k:e] += s[:e - k]
# intro: tapisan dibuka perlahan sehingga drop. Tiada senyap panjang sebelum drop
n = int(D * sr); seg = y[:n].copy(); out = np.zeros_like(seg); B = 1200; zi = [np.zeros((2, 2)), np.zeros((2, 2))]
for i in range(0, n, B):
    fc = 140 * (9000 / 140) ** min(1, (i / sr / (D * .93)) ** 1.25); sos = butter(4, fc / (sr / 2), output='sos')
    for c in (0, 1): out[i:i + B, c], zi[c] = sosfilt(sos, seg[i:i + B, c], zi=zi[c])
y[:n] = out * (10 ** (np.interp(np.arange(n) / sr, [0, .7, D * .85, D], [-26, -8, -2.5, -1.5]) / 20))[:, None]
D2 = MS['drop2']; t = np.arange(len(y)) / sr; y *= np.interp(t, [D2 - .22, D2 - .16, D2 - .02, D2 - .005], [1, .12, .12, 1])[:, None]; y *= np.interp(t, [0, T - 1, T + .4], [1, 1, 0])[:, None]; y /= abs(y).max() / .89
w = wave.open('assets/audio/muzik.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y * 32767).astype('<i2').tobytes()); w.close()
m, on, pk = sampul(y, T); on = np.pad(on, (0, max(0, T * 60 - len(on)))); env = np.zeros(len(on)); v = 0
for i, o in enumerate(on): v = max(v * .86, min(o, 1)); env[i] = v
json.dump({'fps': 60, 'dram': [round(float(q), 3) for q in env]}, open('data/rentak.json', 'w')); print('hentakan kuat', [round(p, 2) for p in pk]); print('dB setiap saat', bar(m, 1))
rs = [20 * np.log10(np.sqrt(np.mean(m[int((D - .2 * (i + 1)) * sr):int((D - .2 * i) * sr)] ** 2)) + 1e-6) for i in range(int(D * 5) - 2)]; dm = next((i for i, a in enumerate(rs) if a > -42), len(rs)) * .2
if dm > .5: print(f'AMARAN: senyap {dm:.1f} s sebelum drop. Terasa lambat; pilih bahagian intro lain')
for k in ('drop', 'drop2', 'akhir'): d = min((abs(p - MS[k]) for p in pk), default=9); print(k, MS[k], 's:', 'kena' if d < .09 else f'TIDAK KENA, hentakan terdekat {d:.2f} s jauhnya')
