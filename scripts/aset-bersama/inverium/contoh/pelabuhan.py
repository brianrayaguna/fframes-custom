"""Adegan uji lengkap: pasar pelabuhan sore. Latar dan tokoh memakai satu Kamera.

python3 pelabuhan.py bidikan bidikan.json          -> masukan manusia.py
python3 pelabuhan.py lukis folder_umpan keluar     -> pelabuhan.png"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kuas"))
import kuas
from latar import LANTAI, Kamera, Latar
from lukis_tokoh import Cat, lukis
from pemeran import KOIN, TOKOH, WARNA

KAM = Kamera(tuju=(0, 2.2, 0), skala=52, jarak=40, dongak=7)
SUN = (.78, .5, .36)
GUCI = [(.9, 0), (1.5, .9), (1.7, 2.), (1.35, 3.), (.75, 3.5), (.95, 3.9)]
TATA = {
    "pel_saudagar": ("saudagar", (-7.5, 0, 2), dict(hadap=42, ekspresi=["tenang", "senyum", .6], lirik=(.5, 0), telapak=dict(L=dict(profil=KOIN)),
        pose=dict(tulang=(2, 8, -2), kepala=(4, 6, -5), bahu=dict(L=5),
                  lengan=dict(L=dict(ke=(.1, -.36, .66), siku=(1, -.5, -.2), jari=(-.2, .1, .9), telapak=(.05, 1, .1), bentuk="tadah"),
                              R=dict(ke=(-.12, -.72, .3), siku=(-1, -.2, -.5), jari=(.8, .1, .5), telapak=(0, .3, -1), bentuk="santai")),
                  kaki=dict(L=dict(ke=(1.1, .9), hadap=18), R=dict(ke=(-1.2, -.4), hadap=-20))))),
    "pel_nakhoda": ("nakhoda", (6.8, 0, 0), dict(hadap=-38, ekspresi="marah", lirik=(-.3, .05),
        pose=dict(tulang=(9, -12, 5), kepala=(4, -10, 4), bahu=dict(R=9, L=2), miring=(0, 0, -3),
                  lengan=dict(R=dict(ke=(-.6, .02, .74), siku=(-.5, -1, 0), jari=(-.66, .06, .75), telapak=(.1, -1, .1), bentuk="tunjuk"),
                              L=dict(ke=(.5, -.62, -.2), siku=(1, 0, -.6), bentuk="kepal")),
                  kaki=dict(L=dict(ke=(1.8, -.9), hadap=34), R=dict(ke=(-1.5, 1.5), hadap=-6))))),
}


def bidikan():
    return [KAM.bidikan(n, TOKOH[t], l, matahari=SUN, **k) for n, (t, l, k) in TATA.items()]


def dagangan(s, P):
    for u, w in zip(np.linspace(-.8, .8, 6), ("#c8662f", "#e0a63f", "#7d8f3a", "#b8433a", "#d9b56a", "#8a4a6a")):
        c = P(u, s.rng.uniform(-.2, .5))
        s.putaran(c, [(.75, 0), (1., .55), (.92, .75)], "#a8794a")
        for _ in range(7):
            r = s.rng.uniform(.28, .4)
            s.putaran(c + [s.rng.uniform(-.55, .55), .62 + s.rng.uniform(0, .5), s.rng.uniform(-.4, .4)], [(.02, 0), (r * .9, r * .5), (r, r), (r * .8, r * 1.6), (.03, r * 1.95)], w)


def latar():
    L = Latar(KAM, SUN, teduh="#3b1748", hangat="#ffc873", udara="#f3b98a", kabut=(40, 140), benih=11)
    L.langit("#4f7f9a", "#ffcf8f")
    L.awan(1330, 330, 760, 190, "#fff0cf", "#f6bf92", "#b57f95", 11)
    L.awan(420, 210, 520, 120, "#fff0cf", "#f2b98f", "#a9809b", 8)
    L.laut("#3f7f86")
    L.kapal((34, LANTAI, -110), 46, hadap=8)
    L.kapal((-4, LANTAI, -165), 34, hadap=-14)
    L.lantai("#c98f5c", z0=-42, batu=90)
    for x, z, w, h, d, c, a, hd in ((-46, -44, 17, 19, 15, "#d9a066", "#8e3f38", 14), (-29, -34, 14, 14, 12, "#e6c58d", "#a44a36", 20), (47, -40, 18, 17, 14, "#c9785a", "#6c3a48", -18), (30, -52, 12, 12, 11, "#e2b67a", "#9a4638", -12)):
        L.bayangan([(x - w / 2, z - d / 2), (x + w / 2, z - d / 2), (x + w / 2, z + d / 2), (x - w / 2, z + d / 2)], h)
        L.rumah((x, LANTAI, z), (w, h, d), c, a, hd, bata=.8)
    L.palem((19, LANTAI, -30), 27, miring=-4)
    L.palem((-15, LANTAI, -40), 25, miring=3)
    warna = ["#a8434a", "#3f5f8f", "#d9cdb4", "#2f8478", "#c98a3a", "#5a3f6b", "#8f5a3a"]
    for i in range(26):
        z = -38 + i * .8
        x = L.rng.uniform(-24, 25)
        L.bayangan([(x - 1, z), (x + 1, z)], 9, .5)
        L.orang((x, z), warna[int(L.rng.integers(7))], ("#e9dcc2", "#c9a05a", "#4a3a6e", "#1f1620")[i * 3 % 4], tinggi=15.5 * L.rng.uniform(.88, 1.06), hadap=(-1) ** int(L.rng.integers(2)), gaya=int(L.rng.integers(16)) // 4 * 4 + i * 3 % 4)
    L.bayangan([(-25, -12), (-12, -12), (-12, -4), (-25, -4)], 9)
    L.tenda((-19, LANTAI, -9), 14, 7, 12.5, "#b8433a", hadap=16, isi=dagangan)
    L.bayangan([(15, -14), (28, -14), (28, -6), (15, -6)], 9)
    L.tenda((22, LANTAI, -11), 13, 7, 12, "#2f7f78", hadap=-18, isi=dagangan)
    for x, y, z, u, h in ((15.5, 1.7, -2, 3.4, 12), (18.4, 1.5, -1, 3., -8), (16.6, 4.8, -1.8, 2.8, 24)):
        if y < 2: L.bayangan([(x - u / 2, z - u / 2), (x + u / 2, z - u / 2), (x + u / 2, z + u / 2), (x - u / 2, z + u / 2)], u)
        L.balok((x, LANTAI + y, z), (u, u, u), "#9a683e", h, papan=4)
    for x, z, w in ((-15.5, 1, "#b4583a"), (-17.8, 2.5, "#7a5a78"), (-13.2, -1, "#c98a4a")):
        L.bayangan([(x - 1.2, z - .5), (x + 1.2, z + .5)], 3.6)
        L.putaran((x, LANTAI, z), GUCI, w)
    return L


def depan(F):
    F.balok((-10.8, LANTAI + 2, 13), (4.4, 4, 4), "#000000", 20)
    F.putaran((-10.6, LANTAI + 4, 13), [(.6, 0), (1.15, .8), (1.3, 1.7), (.5, 2.5), (.75, 2.9)], "#000000")
    F.putaran((-7.8, LANTAI, 14), GUCI, "#000000")
    F.orang((11.3, 13.5), "#000000", tinggi=14.5, hadap=-1, gaya=13)
    # Tepi kain tenda yang menggantung dan talinya.
    F.isi([[(700, -20, 1), (760, 26), (900, 66), (1060, 50, 1), (1180, 92), (1330, 74, 1), (1470, 130), (1620, 104, 1), (1790, 176), (1940, 140, 1), (1940, -20, 1)]], "#000000", lengkung=True)
    F.k.goresan([([(1330, 74), (1340, 150), (1332, 220)], 5, "#000000"), ([(1620, 104), (1634, 190), (1622, 262)], 6, "#000000")])


def adegan(umpan):
    L = latar()
    for _, (x, _, z), _k in TATA.values():
        L.bayangan([(x - 1.9, z - 1), (x + 1.9, z - 1), (x + 1.9, z + 1), (x - 1.9, z + 1)], 13, .75)
    for n, (t, _, _k) in TATA.items():
        g, _ = lukis(umpan, n, Cat(**WARNA[t], teduh="#4a1238", tepi="#ffdf9a"), potong=True)
        L.tempel(g)
    L.depan(depan, tepi_cahaya="#f0a860")
    return L


if __name__ == "__main__":
    if sys.argv[1] == "bidikan":
        Path(sys.argv[2]).write_text(json.dumps(bidikan()))
    else:
        kuas.OUT = sys.argv[3]
        adegan(sys.argv[2]).k.simpan("pelabuhan")
