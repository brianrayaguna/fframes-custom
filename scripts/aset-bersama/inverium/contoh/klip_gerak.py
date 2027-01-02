"""Klip uji 3 detik: lengan naik lalu menunjuk, kepala menoleh, mata berkedip.
python3 klip_gerak.py keluar.json [bagian jumlah_bagian]"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "blender")); from rangka import campur_pose
from pemeran import TOKOH
FPS = 24
R = dict(ke=(-.1, -.66, .12), siku=(-1, .1, -.6), jari=(.85, -.45, .25), telapak=(-.25, -.3, -.9), bentuk="kepal"); K = dict(L=dict(ke=(1.9, .4), hadap=30), R=dict(ke=(-1.75, -.45), hadap=-24))
def P(pinggul, miring, tulang, kepala, bahu, ke, siku, jari, telapak, bentuk): return dict(pinggul=pinggul, miring=miring, tulang=tulang, kepala=kepala, bahu=dict(L=bahu), lengan=dict(L=dict(ke=ke, siku=siku, jari=jari, telapak=telapak, bentuk=bentuk), R=R), kaki=K)
DIAM = P((.35, 0, 0), (0, 0, -3), (2, -8, 4), (3, -40, -3), 0, (.24, -.9, .1), (.5, 0, -1), (.1, -1, .2), (-1, -.1, -.1), "santai")
ANCANG = P((.5, -.28, -.05), (2, -4, -4), (9, -15, 6), (9, -34, -5), -3, (.16, -.84, .26), (.6, 0, -1), (-.1, -.9, .4), (-1, -.1, -.2), "santai")
NAIK = P((.0, .0, .03), (0, 2, 1), (-2, 4, -1), (-2, -2, 2), 8, (.44, -.34, .6), (.7, -.7, -.2), (.55, .25, .8), (-.8, -.5, .3), "tunjuk")
LEWAT = P((-.52, .03, .1), (1, 4, 5), (-4, 18, -6), (-3, 24, -2), 13, (.64, .3, .66), (.3, -1, -.2), (.6, .5, .64), (-.7, -.5, .5), "tunjuk")
TUNJUK = P((-.4, 0, .05), (0, 3, 4), (-3, 13, -4), (0, 18, -3), 10, (.69, .2, .6), (.3, -1, -.2), (.72, .2, .62), (-.66, -.6, .3), "tunjuk")
KUNCI = [(.0, DIAM), (.5, DIAM), (.75, ANCANG), (1.0, NAIK), (1.25, LEWAT), (1.58, TUNJUK), (3., TUNJUK)]
EKS = [(0., "tenang"), (.75, "tenang"), (1.25, "marah"), (3., "marah")]; KEDIP = {.25: .55, 1 / 3: 1, 5 / 12: .5, 11 / 12: .7, 1.: 1, 13 / 12: .45, 2.25: .6, 2 + 1 / 3: 1, 2 + 5 / 12: .5}
def pada(k, t, lembut=True):
    for (a, x), (b, y) in zip(k, k[1:]):
        if a <= t <= b: u = (t - a) / (b - a); return campur_pose(x, y, u * u * (3 - 2 * u) if lembut else u)
def lembar():
    """Gambar per dua frame selama bergerak; saat diam hanya satu gambar dan kedipannya."""
    o, pakai = [], []
    for i in range(0, 72, 2):
        t = i / FPS; kd = next((v for k, v in KEDIP.items() if abs(k - t) < .01), 0); td = 0. if t < .5 else (1.5833 if t >= 1.58 else t); nama = f"klip_{round(td * FPS):02d}" + (f"_k{round(kd * 100)}" if kd else ""); pakai.append([round(t, 4), nama])
        if nama in [x["nama"] for x in o]: continue
        e = pada(EKS, td); o.append(dict(nama=nama, tokoh=TOKOH["nakhoda"], ukuran=[1120, 1400], skala=72, tuju=(.9, .25, 0), hadap=20, pose=pada(KUNCI, td), ekspresi=e, kedip=kd))
    return o, pakai
if __name__ == "__main__":
    o, pakai = lembar(); a, n = map(int, sys.argv[2:4]) if len(sys.argv) > 3 else (0, 1); json.dump(o[a::n], open(sys.argv[1], "w")); json.dump(pakai, open(os.path.join(os.path.dirname(sys.argv[1]) or ".", "klip_urutan.json"), "w")); print(len(o), "gambar")
