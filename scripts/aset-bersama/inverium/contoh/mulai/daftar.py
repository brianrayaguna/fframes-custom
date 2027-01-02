"""Gambar episode ini. Ganti tokoh, tempat dan pose contoh dengan rancangan dari narasi.

Jalankan scripts/aset-bersama/inverium/alat/gambar.sh <proyek> semua dari akar repositori."""
from episode import LANTAI, Adegan, Kamera, Lapis, Pose

M, U = "macrodetails/", "macrodetails/universal-"
TOKOH = {
    "penjaga": dict(
        target={M + "asian-male-old": 1, U + "male-old-averagemuscle-averageweight": 1, "head/head-oval": .6},
        rambut="pendek", tebal_rambut=.14, kepala=1.25, tangan=1.2,
        atasan=dict(lengan=.8, bawah=-1.2, kerah=.5, longgar=1.2, lengan_lebar=.9, pita=.14),
        bawahan=dict(jenis="sarung", panjang=-6.5, lebar=.14)),
}
WARNA = {"penjaga": dict(kulit="#c07f50", atasan="#4f6f8f", bawahan="#6b3f3a", sabuk="#d9b25a", uban=.6, kerut=1.)}


def langit(L):
    L.langit("#4f7f9a", "#ffd9a0")
    L.awan(1500, 300, 700, 160, "#fff0cf", "#f2bf95", "#b08aa0", 9)


def tanah(L):
    L.lantai("#b98a5a", z0=-60, batu=60)
    L.bayangan([(-6.4, -1), (-3, -1), (-3, 1), (-6.4, 1)], 13, .75)
    L.bayangan([(6, -38), (26, -38), (26, -22), (6, -22)], 15)


def gudang(L):
    L.rumah((16, LANTAI, -30), (20, 15, 14), "#d9b07a", "#7f3f38", -14, bata=.7)


def pagar(L):
    L.depan(lambda F: [F.balok((x, LANTAI + 2.5, 12), (.9, 6, .9), "#000000", 8) for x in (-13, -9, 15)], tepi_cahaya="#f0a860")


ADEGAN = {
    "halaman": Adegan(
        Kamera(tuju=(0, 2.4, 0), skala=54, jarak=38, dongak=6), matahari=(.75, .5, .4),
        cat=dict(teduh="#40183f", tepi="#ffe0a0"), latar=dict(teduh="#3b1a48", udara="#eec09a", kabut=(40, 150)), lebar=2560,
        lapis={"langit": Lapis(langit), "tanah": Lapis(tanah, tanah=True), "gudang": Lapis(gudang, z=-30), "pagar": Lapis(pagar, z=12)}),
}

TURUN = dict(ke=(-.2, -.94, .04), siku=(-.4, 0, -1), jari=(-.1, -1, .2), telapak=(1, -.1, -.1), bentuk="santai")
KAKI = dict(L=dict(ke=(1., .4), hadap=22), R=dict(ke=(-1., -.3), hadap=-18))
DIAM = dict(tulang=(3, 2, 2), kepala=(2, -6, 2), lengan=dict(L=dict(ke=(.2, -.94, .04), siku=(.4, 0, -1), jari=(.1, -1, .2), telapak=(-1, -.1, -.1), bentuk="santai"), R=TURUN), kaki=KAKI)
TUNJUK = dict(tulang=(-3, 12, -3), kepala=(0, 16, -3), bahu=dict(L=10), lengan=dict(
    L=dict(ke=(.71, .2, .58), siku=(.3, -1, -.2), jari=(.76, .2, .58), telapak=(-.66, -.6, .3), bentuk="tunjuk"), R=TURUN), kaki=KAKI)
DI = dict(adegan="halaman", tokoh="penjaga", letak=(-4.7, 0, 0), hadap=22)
POSE = {
    "penjaga_diam": Pose(**DI, pose=DIAM, lirik=(.2, 0)),
    "penjaga_kedip": Pose(**DI, pose=DIAM, lirik=(.2, 0), kedip=1, wajah_dari="penjaga_diam", bagian=("mata", "alis")),
    "penjaga_tunjuk": Pose(**DI, pose=TUNJUK, ekspresi=["takut", "bicara", .5], lirik=(.3, .05), titik={"telunjuk": "ujung2.L"}),
}
