# Muat turun jalan, air dan bangunan daripada OpenStreetMap -> data/osm.json (meter dari lat/lon dalam scene/tapak.json)
#   python3 tools/osm.py [jejari meter, asal 800]
# Data (c) OpenStreetMap contributors, ODbL: kredit wajib ditulis dalam video atau kapsyen.
import json, math, sys, urllib.request, urllib.error
T = json.load(open('scene/tapak.json')); la, lo = T['lat'], T['lon']; r = float(sys.argv[1]) if len(sys.argv) > 1 else 800
KX, KY = 111320 * math.cos(math.radians(la)), 110580
while True:
    dx, dy = r / KX, r / KY; u = f'https://api.openstreetmap.org/api/0.6/map.json?bbox={lo-dx:.5f},{la-dy:.5f},{lo+dx:.5f},{la+dy:.5f}'
    try: E = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'storyboard-research/1.0'}), timeout=60))['elements']; break
    except urllib.error.HTTPError as e:
        if e.code != 400 or r < 200: raise
        r *= .7; print('terlalu banyak data, jejari dikecilkan kepada', round(r))
N = {e['id']: (round((e['lon'] - lo) * KX, 1), round((e['lat'] - la) * KY, 1)) for e in E if e['type'] == 'node'}
J = {'trunk': 'trunk', 'trunk_link': 'secondary', 'motorway': 'trunk', 'motorway_link': 'secondary', 'primary': 'primary', 'primary_link': 'secondary', 'secondary': 'secondary', 'tertiary': 'tertiary', 'unclassified': 'unclassified', 'residential': 'residential', 'living_street': 'residential', 'service': 'service'}
def tinggi(t):
    try: return round(float(str(t.get('height', '')).split()[0]), 1)
    except Exception: pass
    try: return round(float(t['building:levels']) * 3.3 + .6, 1)
    except Exception: return None
o = []
for e in E:
    if e['type'] != 'way': continue
    t = e.get('tags') or {}; p = [N[n] for n in e['nodes'] if n in N]
    if len(p) < 2: continue
    if t.get('highway') in J: o.append({'k': J[t['highway']], 'n': t.get('name', ''), 'p': p})
    elif t.get('waterway') in ('canal', 'river'): o.append({'k': t['waterway'], 'n': t.get('name', ''), 'p': p})
    elif t.get('building') and len(p) > 3:
        w = {'k': 'bina', 'n': t.get('name', ''), 'p': p}; h = tinggi(t)
        if h: w['h'] = h
        o.append(w)
json.dump({'source': '(c) OpenStreetMap contributors, ODbL 1.0', 'origin': [lo, la], 'ways': o}, open('data/osm.json', 'w'), separators=(',', ':'), ensure_ascii=False)
c = {}
for w in o: c[w['k']] = c.get(w['k'], 0) + 1
print('jejari', round(r), 'm', c); print('bernama:', sorted({w['n'] for w in o if w['n'] and w['k'] != 'bina'})[:20], sorted({w['n'] for w in o if w['n'] and w['k'] == 'bina'})[:20])
near = sorted(((round(min(math.hypot(*q) for q in w['p'])), w['n'], w.get('h')) for w in o if w['k'] == 'bina'), key=lambda x: x[0])[:5]; print('bangunan paling dekat dengan asal (m, nama, tinggi):', near)
