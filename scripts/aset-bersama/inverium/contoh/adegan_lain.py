"""Adegan uji lain: malam berlampu, tinta di atas kertas, dan tiga gambar reaksi dari dekat.

python3 adegan_lain.py bidikan bidikan.json
python3 adegan_lain.py lukis folder_umpan keluar"""
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kuas"))
import kuas
from latar import LANTAI, Kamera, Latar
from lukis_tokoh import Cat, lukis
from pemeran import TOKOH, WARNA
from tinta import basuh, sapuan_basah

# Kamera rendah dan dekat: lawan bicara menjulang, garis mata di bawah dagu.
MALAM = Kamera(tuju=(1.5, 4.2, 0), skala=82, jarak=26, dongak=-9)
# Wajah dari dekat. Ruang kosong di sisi arah tatapan.
DEKAT = Kamera(tuju=(-1.1, 6.6, 0), skala=255, jarak=30, dongak=3)
REAKSI = {"ragu": (["tenang", "sedih", .45], (.1, .1)), "lirik": (["tenang", "sedih", .45], (-.6, -.02)), "dekat": ("takut", (-.6, -.02))}
TINTA = Kamera(tuju=(0, 4.4, 0), skala=84, jarak=34, dongak=5)


def bidikan():
    return [
        MALAM.bidikan("lain_malam", TOKOH["juru_tulis"], (4.2, 0, 0), hadap=-28, matahari=(-.85, .5, .35), ekspresi=["tenang", "takut", .45], lirik=(-.5, 0),
                      pose=dict(tulang=(14, -8, 4), kepala=(-4, -14, 5), bahu=dict(L=8, R=12),
                                lengan=dict(R=dict(ke=(-.2, -.38, .72), siku=(-1, -.8, 0), jari=(.2, .15, 1), telapak=(.1, -1, .1), bentuk="buka", renggang=7),
                                            L=dict(ke=(-.1, -.3, .5), siku=(1, -.7, 0), jari=(-.8, .35, .3), telapak=(-.3, -.1, -1), bentuk="cengkeram")))),
        TINTA.bidikan("lain_kiri", TOKOH["nakhoda"], (-4.6, 0, 1), hadap=34, matahari=(.8, .7, .4), ekspresi=["senyum", "bicara", .4], lirik=(.4, 0),
                      pose=dict(tulang=(8, 12, -4), kepala=(3, 8, -8), bahu=dict(L=7),
                                lengan=dict(L=dict(ke=(.3, -.35, .72), siku=(1, -.6, 0), jari=(.2, .1, 1), telapak=(-.1, 1, .2), bentuk="buka", renggang=8),
                                            R=dict(ke=(-.5, -.72, .1), siku=(-1, 0, -.6), bentuk="kepal")))),
        TINTA.bidikan("lain_kanan", TOKOH["penjual"], (4.8, 0, 0), hadap=-36, matahari=(.8, .7, .4), ekspresi=["tenang", "marah", .45], lirik=(-.45, .05),
                      pose=dict(tulang=(-3, -4, 4), kepala=(-3, -8, 8), bahu=dict(L=4, R=4),
                                lengan=dict(L=dict(ke=(-.3, -.5, .36), siku=(1, -.5, 0), jari=(-1, .1, .15), telapak=(0, .1, -1), bentuk="santai"),
                                            R=dict(ke=(.28, -.44, .56), siku=(-1, -.5, 0), jari=(1, .2, .1), telapak=(0, .1, -1), bentuk="santai")))),
        *(DEKAT.bidikan(n, TOKOH["penjual"], hadap=-30, matahari=(-.8, .45, .4), ekspresi=e, lirik=l,
                        pose=dict(tulang=(3, -4, 2), kepala=(2, -6, 4), bahu=dict(L=8, R=6),
                                  lengan=dict(L=dict(ke=(.15, -.95, .05), siku=(.4, 0, -1)), R=dict(ke=(-.15, -.95, .05), siku=(-.4, 0, -1))))) for n, (e, l) in REAKSI.items()),
    ]


def malam(umpan):
    L = Latar(MALAM, (-.85, .5, .35), teduh="#0c1038", hangat="#ffb45a", udara="#16204a", kabut=(30, 95), benih=5)
    L.langit("#0b1330", "#2f3f78", 5)
    for i in range(40):
        x, y, r = L.rng.uniform(0, 1920), L.rng.uniform(0, 520), L.rng.uniform(1.2, 3.2)
        L.isi([[(x - r, y), (x, y - r), (x + r, y), (x, y + r)]], "#ffe9b8", lebar=.4)
    lingkar = lambda x, y, r: [(x + math.cos(a) * r, y + math.sin(a) * r) for a in np.linspace(0, math.tau, 26, False)]
    L.isi([lingkar(1010, 190, 118)], "#3e4d86", lebar=4, kering=1.)
    L.isi([lingkar(1010, 190, 84)], "#ffe6ad", lebar=2.5)
    L.awan(1180, 320, 620, 90, "#8f8fc0", "#56609c", "#2f3a70", 8)
    for x, z, w, h, hd in ((-30, -46, 15, 22, 20), (-13, -58, 13, 17, 8), (8, -60, 14, 21, -6), (28, -44, 15, 24, -20)):
        L.rumah((x, LANTAI, z), (w, h, 13), "#4a5590", "#2b2e5c", hd, kusen="#1a1a3a", lampu=.4)
    for i, x in enumerate((-16, -12.5, -3, 0)):
        L.orang((x, -24 + 2 * i), ("#5a3f6b", "#3f5f8f", "#6b4a3a", "#4a3a6e")[i], "#1a1430", tinggi=15.5, hadap=(1, -1, 1, -1)[i], gaya=(3, 8, 1, 6)[i])
    g, _ = lukis(umpan, "lain_malam", Cat(**{**WARNA["juru_tulis"], "atasan": "#3a4f8a"}, teduh="#14104a", hangat="#ffb45a", hitam=True, titik=1., tepi="#ffc76a", batas=(-.35, .32, .8)), potong=True)
    L.tempel(g)

    def depan(F):
        F.putaran((-5.4, -2.2, 10), [(1.1, 0), (1.3, .2), (.5, .5), (.4, 2.2), (.9, 2.5), (.9, 2.7)], "#000000")
        F.orang((-9.6, 7), "#000000", tinggi=17, hadap=1, gaya=15)
    L.depan(depan, "#07060f", "#ff9f45")
    return L


def tinta(umpan):
    L = Latar(TINTA, (.8, .7, .4), teduh="#8a5a4a", warna="#f6ecd8", benih=8)
    L.gosok(np.ones((L.k.h, L.k.w), np.float32), "#e9d9bd", 8, .9, 300)
    for x0, y0, x1, y1, w, mr in ((60, 170, 930, 930, "#e9a957", -7), (1010, 120, 1880, 860, "#86b5ac", 5)):
        basuh(L.k, sapuan_basah(L.k, x0, y0, x1, y1, L.rng, 6, mr), w, 260, L.bn + x0, kuat=.9)
    for n, t, bas, k in (("lain_kiri", "nakhoda", dict(penutup="#d8403a", kulit="#dca06c", sabuk="#d8403a"), dict(titik=.9)), ("lain_kanan", "penjual", dict(atasan="#4fa597", kulit="#f0bd92", kerah="#f0cf7a"), {})):
        g, _ = lukis(umpan, n, Cat(**{**WARNA[t], **k}, gaya="tinta", basuh=bas), potong=True)
        L.tempel(g)
    return L


def reaksi(umpan):
    """Latar satu kali, tiga wajah. Hanya wajah yang berubah di antara gambar."""
    L = Latar(DEKAT, (-.8, .45, .4), teduh="#170d3a", hangat="#ffb45a", benih=12)
    L.langit("#14183e", "#4a3a78", 5)
    L.rumah((9, LANTAI, -20), (18, 26, 10), "#4a4480", hadap=-14, bata=.9, lampu=.5)
    dasar = L.k.a.copy()
    for n in REAKSI:
        L.k.a = dasar.copy()
        g, _ = lukis(umpan, n, Cat(**WARNA["penjual"], teduh="#3a1250", tepi="#ffb25a"), potong=True)
        L.tempel(g)
        L.k.simpan(n)


if __name__ == "__main__":
    if sys.argv[1] == "bidikan":
        Path(sys.argv[2]).write_text(json.dumps(bidikan()))
    else:
        kuas.OUT = sys.argv[3]
        for f in [malam, tinta, reaksi] if len(sys.argv) < 5 else [globals()[sys.argv[4]]]:
            if L := f(sys.argv[2]):
                L.k.simpan(f.__name__)
