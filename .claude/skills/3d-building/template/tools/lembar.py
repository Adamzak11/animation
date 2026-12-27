# Helaian bingkai untuk disemak dengan mata: python3 tools/lembar.py <folder jpg> <keluar.jpg> [lebar] [lajur] [dari-hingga saat] [langkah]
import glob, os, sys
from PIL import Image, ImageDraw
d, out, w, c = sys.argv[1], sys.argv[2], int((sys.argv + [''] * 9)[3] or 180), int((sys.argv + [''] * 9)[4] or 10); a, b = map(float, ((sys.argv + [''] * 9)[5] or '0-999').split('-')); k = int((sys.argv + [''] * 9)[6] or 1)
no = lambda f: int(os.path.splitext(os.path.basename(f))[0]) / 60; F = [f for f in sorted(glob.glob(d + '/*.jpg')) if a <= no(f) <= b][::k]; im0 = Image.open(F[0]); h = round(w * im0.height / im0.width); im = Image.new('RGB', (c * w, -(-len(F) // c) * h))
for i, f in enumerate(F): q = Image.open(f).resize((w, h), Image.LANCZOS); ImageDraw.Draw(q).text((4, 4), f'{no(f):.2f}', fill='yellow'); im.paste(q, (i % c * w, i // c * h))
os.makedirs(os.path.dirname(out) or '.', exist_ok=True); im.save(out, quality=88); print(len(F), im.size)
