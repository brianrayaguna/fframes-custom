"""Unduh aset Poly Haven (CC0): model glTF 1k, tekstur 2k, HDRI 1k.
Jalankan dari folder proyek: unduh_ph.py model:fern_02 tekstur:weathered_planks hdri:misty_pines langit:misty_pines"""
import json,os,sys,urllib.request as u
from concurrent.futures import ThreadPoolExecutor as T
H={"User-Agent":"asset-fetch/1.0"}
def get(url): return u.urlopen(u.Request(url,headers=H),timeout=90).read()
def save(url,p):
    p=os.path.normpath(p); assert p.startswith("sumber/ph/")
    os.makedirs(os.path.dirname(p),exist_ok=True)
    if not os.path.exists(p): open(p,'wb').write(get(url))
def model(n):
    d=json.loads(get(f"https://api.polyhaven.com/files/{n}"))['gltf']['1k']['gltf']
    save(d['url'],f"sumber/ph/{n}/{n}.gltf")
    for k,v in d['include'].items(): save(v['url'],f"sumber/ph/{n}/{k}")
    save(f"https://cdn.polyhaven.com/asset_img/thumbs/{n}.png?width=256&height=256",f"sumber/ph/thumb/{n}.png")
def hdri(n):
    save(json.loads(get(f"https://api.polyhaven.com/files/{n}"))['hdri']['1k']['hdr']['url'],f"sumber/ph/hdri/{n}.hdr")
    save(f"https://cdn.polyhaven.com/asset_img/thumbs/{n}.png?width=256&height=256",f"sumber/ph/thumb/{n}.png")
def tex(n):
    d=json.loads(get(f"https://api.polyhaven.com/files/{n}"))
    for m,o in (('Diffuse','warna'),('nor_gl','normal')): save(d[m]['2k']['jpg']['url'],f"sumber/ph/tex/{n}-{o}.jpg")
    save(f"https://cdn.polyhaven.com/asset_img/thumbs/{n}.png?width=256&height=256",f"sumber/ph/thumb/{n}.png")
def langit(n):
    d=json.loads(get(f"https://api.polyhaven.com/files/{n}")); save(d['tonemapped']['url'],f"sumber/ph/langit/{n}.jpg")
def run(j):
    f,n=j
    try: f(n); return n+" ok"
    except Exception as e: return f"{n} GAGAL {e!r}"
JENIS={"model":model,"hdri":hdri,"tekstur":tex,"langit":langit}
with T(12) as p:
    for r in p.map(run,[(JENIS[j],n) for j,n in (a.split(":",1) for a in sys.argv[1:])]): print(r)
