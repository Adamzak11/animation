# Banding rakaman dron dengan model dari kamera yang sama -> boards/banding.jpg
#   node scene/render.mjs 1280 kerja/semak semua semak.json 720 && python3 tools/banding.py rujukan/dron
import json, sys
from PIL import Image, ImageDraw, ImageFont
S = [s['id'] for s in json.load(open('scene/semak.json'))]; W = 960; R = []
for i in S:
    a, b = Image.open(f'{sys.argv[1]}/{i[1:]}.png').convert('RGB'), Image.open(f'kerja/semak/{i}.png').convert('RGB'); R.append([q.resize((W, round(W * q.height / q.width)), Image.LANCZOS) for q in (a, b)])
h = max(q.height for r in R for q in r); im = Image.new('RGB', (W * 2 + 12, (h + 12) * len(R) + 44), '#0c1220'); d = ImageDraw.Draw(im); f = ImageFont.load_default(26); d.text((14, 6), 'Rakaman dron', fill='#f2b740', font=f); d.text((W + 26, 6), 'Model 3D', fill='#f2b740', font=f)
for i, r in enumerate(R): [im.paste(q, (k * (W + 12), 44 + i * (h + 12))) for k, q in enumerate(r)]
im.save('boards/banding.jpg', quality=88); print('boards/banding.jpg', im.size)
