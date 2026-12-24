#!/usr/bin/env python3
"""Mulakan projek bangunan 3D baharu daripada templat skill 3d-building.
  python3 .claude/skills/3d-building/scripts/baru.py <slug> --nama "MASJID NEGARA" --lat 3.1420 --lon 101.6918 [--dir videos] [--tanpa-muat-turun]
Menyalin enjin, menulis tapak.json, memasang three, mengambil peta OSM, dan mengambil tekstur (diambil daripada projek lama kalau ada).
"""
import argparse, glob, json, os, re, shutil, subprocess, sys
a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument('slug'); a.add_argument('--nama', required=True); a.add_argument('--lat', type=float, required=True); a.add_argument('--lon', type=float, required=True); a.add_argument('--dir', default='videos'); a.add_argument('--tanpa-muat-turun', action='store_true'); o = a.parse_args()
if not re.fullmatch(r'[a-z0-9-]+', o.slug): sys.exit('slug: huruf kecil, nombor dan sempang sahaja')
SK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.abspath(os.path.join(o.dir, o.slug))
if os.path.exists(D): sys.exit(f'{D} sudah ada, tidak ditulis ganti')
shutil.copytree(os.path.join(SK, 'template'), D)
p = os.path.join(D, 'scene/tapak.json'); s = open(p).read()   # ganti teks supaya susun atur fail kekal mudah dibaca
s = s.replace('"slug": "contoh"', f'"slug": {json.dumps(o.slug)}').replace('"NAMA BANGUNAN"', json.dumps(o.nama.upper(), ensure_ascii=False)).replace('"lat": 3.75345, "lon": 103.26255', f'"lat": {o.lat}, "lon": {o.lon}').replace('"Nama Bangunan"', json.dumps(o.nama.title(), ensure_ascii=False)); json.loads(s); open(p, 'w').write(s)
json.dump({'name': o.slug, 'private': True, 'type': 'module', 'dependencies': {'three': '0.188.0'}}, open(os.path.join(D, 'package.json'), 'w'), indent=1)
for d in ('rujukan/dron', 'kerja', 'renders', 'boards/stills'): os.makedirs(os.path.join(D, d), exist_ok=True)
print('projek:', D); subprocess.run(['npm', 'i', '--silent', '--no-audit', '--no-fund'], cwd=D, check=True)
if o.tanpa_muat_turun: sys.exit()
root = os.path.dirname(os.path.dirname(os.path.dirname(SK)))
for d in glob.glob(os.path.join(root, 'videos', '*', 'assets')):   # guna semula tekstur yang sudah ada dalam repo (pautan keras, tiada ruang tambahan)
    for k in ('pbr', 'sky'):
        for f in glob.glob(os.path.join(d, k, '*')):
            q = os.path.join(D, 'assets', k, os.path.basename(f)); os.makedirs(os.path.dirname(q), exist_ok=True)
            if not os.path.exists(q):
                try: os.link(f, q)
                except OSError: shutil.copy(f, q)
r = subprocess.run([sys.executable, '-I', 'tools/ambil-bahan.py'], cwd=D, capture_output=True, text=True); print('tekstur:', 'siap' if r.returncode == 0 else r.stderr[-400:])
r = subprocess.run([sys.executable, 'tools/osm.py'], cwd=D, capture_output=True, text=True); print('peta:', r.stdout.strip() if r.returncode == 0 else r.stderr[-400:])
