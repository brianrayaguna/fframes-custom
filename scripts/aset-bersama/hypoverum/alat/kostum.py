"""Kostum tokoh: warna, tekstur kain dan rambut. Dipakai oleh tokoh.py di dalam Blender."""
import math
import numpy as np
from bentuk import *

BAYANG = "#b0888a"  # pengali warna di bagian gelap


# Garis rambut: (sudut dari depan, jarak dari ubun-ubun) dalam derajat. Sudut positif ke kanan tokoh di layar.
_samping = [(57, 66), (60, 86), (64, 107), (68, 99), (74, 114), (80, 109), (92, 121), (112, 129), (145, 133), (180, 134)]
_kiri = [(-a, q) for a, q in _samping[::-1]]
# `garis` = tepi rambut, `jambul` = tebal tambahan di dahi, `gores` = goresan tinta, `kilat` = goresan terang,
# `gelap` = baji bayangan. Goresan ditulis dari pangkal ke ujung.
GAYA_RAMBUT = {
    # disisir ke samping dengan jambul di dahi
    "klimis": dict(garis=_kiri + [(-48, 60), (-34, 57), (-23, 47), (-10, 55), (8, 64), (26, 66), (40, 58), (50, 57)] + _samping, jambul=.13,
                   gores=[[(-23, 46), (-12, 34), (12, 30), (36, 42), (50, 56)], [(-17, 51), (0, 42), (20, 41), (34, 50), (40, 57)], [(-12, 54), (4, 50), (18, 52), (25, 62)],
                          [(-25, 45), (-42, 38), (-62, 52), (-72, 78)], [(-36, 56), (-52, 52), (-64, 66), (-70, 88)], [(58, 44), (70, 62), (76, 92)], [(48, 34), (74, 46), (90, 78)]],
                   kilat=[[(-15, 31), (10, 25), (36, 34), (54, 48)], [(-4, 47), (14, 46), (28, 54)], [(-34, 36), (-58, 44), (-72, 66)]],
                   gelap=[[(-19, 49), (-2, 39), (20, 38), (38, 52)], [(-30, 48), (-50, 46), (-66, 64), (-74, 92)], [(54, 50), (68, 62), (78, 96)]]),
}


# Bagian rambut di muka mengikuti lengkung pelipis. Jambul dan cambang
# berbeda panjang supaya kemiringan kepala terbaca dari siluet.
GAYA_RAMBUT["sisir"] = dict(
    garis=[(-180,134),(-112,128),(-85,117),(-76,109),(-71,116),(-68,104),
           (-65,108),(-61,89),(-58,80),(-51,75),(-39,72),(-26,71),(-12,64),
           (15,59),(30,60),(45,63),(52,72),(54,82),(58,87),(59,91),(66,111),(74,113),
           (79,115),(96,124),(132,132),(180,134)],
    jambul=.065, belah=-36, tinggi=65, lebar=20,
    gores=[[(-24,67),(-12,42),(5,33),(37,30),(59,44)],
           [(-26,69),(-5,40),(22,31),(42,35)],
           [(-10,64),(6,56),(23,53),(36,56)],
           [(-28,70),(-35,71),(-44,68),(-51,59)],
           [(30,44),(53,53),(64,67)],[(48,52),(66,70),(76,86)]],
    kilat=[[(-52,75),(-62,79),(-70,100)]],
    gelap=[[(-42,54),(-10,26),(29,22),(52,33)],[(13,47),(45,49),(60,69)],
           [(55,64),(69,90),(75,107)]])

GAYA_RAMBUT["ombak"] = dict(
    garis=[(-180,134),(-88,122),(-74,117),(-66,106),(-60,78),(-48,61),
           (-34,66),(-23,54),(-14,70),(-2,78),(14,79),(28,74),(40,59),
           (48,73),(56,80),(61,87),(64,113),(75,108),(84,120),(120,132),(180,134)],
    jambul=.225, belah=9, tinggi=60, lebar=36,
    gores=[[(-24,55),(-11,71),(9,75),(30,68),(42,54)],
           [(-16,63),(-11,48),(7,42),(26,55),(31,69)],
           [(-9,69),(-4,54),(8,53),(21,61),(23,72)],
           [(7,75),(4,67),(11,58),(19,61)],
           [(-23,46),(-41,39),(-57,55),(-66,76)],
           [(-35,55),(-53,52),(-66,71)],
           [(39,49),(50,61),(67,74)],[(49,34),(65,67),(76,95)]],
    kilat=[[(-55,47),(-25,31),(-14,28)],[(26,28),(47,38),(56,54)],[(48,43),(64,64),(72,94)]],
    gelap=[[(-18,64),(-1,73),(17,75),(35,63)],
           [(-36,51),(-53,48),(-66,79)],[(39,49),(64,69),(72,89)]])


def gelombang_depan(L, c, r, f, s, u, warna, terang):
    """Bentuk lengkung di atas pelipis, melipat masuk ke belahan rambut."""
    titik = [
        (-.84, .59, .54, .155, .165),
        (-.69, .73, .64, .222, .22),
        (-.43, .76, .675, .21, .204),
        (-.22, .62, .789, .153, .17),
        (.03, .32, .87, .132, .128),
        (.28, .18, .784, .050, .065),
    ]
    simpul = [(*(c + r * (-x*s + y*f + z*u)), a*r, b*r) for x,y,z,a,b in titik]
    m = bahan("lipatan" + L.nama, None, warna, BAYANG, -.34, rim=.18, tepi=terang)
    ob, _ = tabung(L, "jambul", simpul, m, f, 50, 58, bulat=(r*.17,r*.11),
                   garis=.78, dalam=.90)
    kilau = [c + r * (-x*s + y*f + z*u) for x,y,z in [
        (-.715,.83,.515), (-.775,.88,.66), (-.64,.94,.77), (-.46,.95,.789)]]
    pita(L,"kilau_jambul",ob,kilau,lambda t: r*.018*math.sin(t*math.pi),
         bahan("kilaujambul" + L.nama, None, terang, terang, -9), .0016, 44)


def rambut(L, c, r, depan, atas, gaya, w, terang):
    """Rambut sebagai satu bentuk mulus dengan goresan panjang yang mengikuti arah sisir."""
    g = GAYA_RAMBUT[gaya]; f, s, u = urai(depan, atas); A = np.array(g["garis"], float)
    sudut = np.unique(np.r_[np.linspace(-180, 180, 361), A[:, 0]]); tepi = np.interp(sudut, A[:, 0], A[:, 1])
    halus = np.array([np.average(tepi, weights=np.exp(-((sudut - a) / 4.5) ** 2)) for a in sudut]); u_ = np.clip((56 - np.abs(sudut)) / 6, 0, 1); tepi = tepi * (1 - u_) + halus * u_  # dahi melengkung, cambang tetap lancip
    arah = lambda a, q: (f * math.cos(a) - s * math.sin(a)) * math.sin(q) + u * math.cos(q)

    def p(x, y):
        i = int(round(x * (len(sudut) - 1))); q = tepi[i] * max(y, .004)
        k = 1.03 + .055 * (1 - y ** 6) + g["jambul"] * math.exp(-((sudut[i] - g.get("belah", 12)) / g.get("lebar", 46)) ** 2) * math.exp(-((q - g.get("tinggi", 46)) / 24) ** 2)
        if "belah" in g:
            # Lebih berat di sisi belahan, ujung rambut menempel pada pelipis.
            k += .064 * math.sin(math.radians(sudut[i] * 2)) * math.sin(math.radians(q)) ** 2 * (1 - y ** 5)
        if gaya == "sisir":
            # Dua gelombang terpisah di atas pelipis dan pada belahan.
            k += .120 * math.exp(-((sudut[i] + 57) / 14) ** 2 - ((q - 54) / 16) ** 2)
            k += .065 * math.exp(-((sudut[i] - 26) / 41) ** 2 - ((q - 44) / 23) ** 2)
        v = arah(math.radians(sudut[i]), math.radians(q))
        if gaya == "sisir":
            # Tarikan panjang dari jambul ke mahkota dan lekuk di atas cambang.
            sisi = -float(v @ s)
            tinggi = max(0., float(v @ u))
            jambul = .074 * math.exp(-((sisi + .12) / .75) ** 2)
            lekuk = .048 * math.exp(-((sisi + .76) / .16) ** 2)
            k += (jambul - lekuk) * tinggi ** 2 * (1 - y ** 5)
        return c + v * r * k
    ob = kisi(L, "rambut", p, len(sudut) - 1, 48, bahan("rambut" + L.nama, None, w, BAYANG, .02, rim=.24, tepi=terang), True, .004, dalam=.64 if "belah" in g else .8)
    if gaya == "sisir":
        gelombang_depan(L, c, r, f, s, u, w, terang)
    P = lambda t: [c + arah(math.radians(a), math.radians(q)) * r * 1.06 for a, q in t]; ujung = lambda l: lambda x: l * min(1, x / .3) ** .7 * (1 - x) ** .8
    for nama, l, m, d in (("gelap", r * .062, bahan("rambutgelap" + L.nama, None, w, BAYANG, 9), .0010), ("kilat", r * .020, bahan("rambutkilat" + L.nama, None, terang, terang, -9), .0018)):
        for i, t in enumerate(g[nama]):
            try: pita(L, f"{nama}{i}", ob, P(t), ujung(l), m, d, 40)
            except (ValueError, IndexError): pass  # goresan di sisi yang tidak terlihat
    for i, t in enumerate(g["gores"]):
        try: goresan_kain(L, f"gores{i}", ob, P(t), r * (.015 if "belah" in g else .024), .25)
        except (ValueError, IndexError): pass


# Tekstur baju, lengan dan celana berasal dari kain.py.
# Rambut memakai nama gaya, warna dasar dan kilap. Kumis memakai dua warna.
def jas(nama, rambut, kumis=None):
    return dict(
        kain=f"jas_{nama}", lengan=f"lengan_{nama}", kaki="celana_jas", sepatu="#7a4b35",
        manset="#f3debb", lipat="#263340", tali=None, kerah=None, tangan=.118, leher=.862,
        topi=None, rambut=rambut, kumis=kumis,
    )


KOSTUM = {
    "kurir": jas("kurir", ("sisir", "#71422d", "#c78954")),
    "kepala": jas("kepala", ("ombak", "#412e2a", "#7d5847"), ("#4a3029", "#936855")),
}
