# Muat turun bahan CC0 dari Poly Haven ke assets/ (tidak disimpan dalam git).
#   python3 -I tools/ambil-bahan.py            langit dan tekstur. Pokok sudah dibakar dalam data/pokok-*.png
#   python3 -I tools/ambil-bahan.py --pokok    juga model pokok asal (hanya untuk scene/bakar.mjs)
import json, os, sys, urllib.request, concurrent.futures as cf
R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
UA = {'User-Agent': 'texture-fetch/1.0'}
TEX = 'asphalt_02 gravel_concrete_03 gravel_floor_02 leafy_grass sparse_grass aerial_grass_rock roof_tiles_14 plastered_wall_04 brick_wall_10 concrete_floor_worn_001 palm_tree_bark rusty_metal_sheet weathered_brown_planks'.split()
SKY = 'kloofendal_48d_partly_cloudy_puresky overcast_soil_puresky evening_road_01_puresky belfast_sunset_puresky wasteland_clouds_puresky'.split()
MOD = 'jacaranda_tree island_tree_02 shrub_04 searsia_lucida'.split()
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=100).read()
def save(u, p):
    p = os.path.join(R, p)
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p), exist_ok=True); d = get(u); open(p, 'wb').write(d)
    return p, os.path.getsize(p)
def jobs(a):
    f = json.loads(get('https://api.polyhaven.com/files/' + a))
    if a in TEX: return [(f[k]['1k']['jpg']['url'], f'pbr/{a}_{n}.jpg') for k, n in (('Diffuse', 'diff'), ('nor_gl', 'nor'), ('arm', 'arm')) if k in f]
    if a in SKY: return [(f['hdri']['2k']['hdr']['url'], f'sky/{a}.hdr'), (f['tonemapped']['url'], f'sky/{a}.jpg')]
    g = f['gltf']['1k']['gltf']; return [(g['url'], f'model/{a}/{a}.gltf')] + [(v['url'], f'model/{a}/{k}') for k, v in g['include'].items()]
with cf.ThreadPoolExecutor(10) as ex:
    J = [j for l in ex.map(jobs, TEX + SKY + (MOD if '--pokok' in sys.argv else [])) for j in l]
    for p, n in ex.map(lambda j: save(*j), J): print(f'{n/1e6:7.2f} MB', os.path.relpath(p, R))
