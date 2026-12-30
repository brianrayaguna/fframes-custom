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
           (-34,66),(-23,54),(-14,65),(-2,71),(14,70),(28,65),(40,56),
           (48,73),(56,80),(61,87),(64,113),(75,108),(84,120),(120,132),(180,134)],
    jambul=.225, belah=9, tinggi=60, lebar=36,
    gores=[[(-24,55),(-11,64),(9,67),(30,61),(42,54)],
           [(-16,60),(-11,43),(7,37),(26,48),(31,61)],
           [(-9,62),(-4,47),(8,46),(21,54),(23,64)],
           [(7,67),(4,59),(11,50),(19,53)],
           [(-23,46),(-41,39),(-57,55),(-66,76)],
           [(-35,55),(-53,52),(-66,71)],
           [(39,49),(50,61),(67,74)],[(49,34),(65,67),(76,95)]],
    kilat=[[(-55,47),(-25,31),(-14,28)],[(26,28),(47,38),(56,54)],[(48,43),(64,64),(72,94)]],
    gelap=[[(-18,61),(-1,66),(17,66),(35,56)],
           [(-36,51),(-53,48),(-66,79)],[(39,49),(64,69),(72,89)]])


# Rambut sebahu: cambang turun melewati dagu dan membingkai pipi. Ujung bawahnya ditambah oleh `helai_panjang`.
GAYA_RAMBUT["panjang"] = dict(
    garis=[(-180,150),(-110,146),(-80,142),(-66,132),(-60,112),(-55,88),(-48,70),(-36,56),(-20,47),(-6,42),
           (10,50),(26,60),(40,68),(50,82),(57,102),(63,126),(78,142),(110,146),(180,150)],
    jambul=.07, belah=-8, tinggi=52, lebar=40,
    gores=[[(-6,41),(-26,44),(-46,60),(-58,90)],[(-8,34),(-40,42),(-66,72),(-74,112)],[(-4,41),(16,46),(38,58),(52,84)],
           [(0,34),(34,42),(60,70),(70,110)],[(-60,40),(-82,74),(-90,120)],[(56,40),(80,74),(88,122)]],
    kilat=[[(-18,26),(-44,38),(-64,62)],[(16,28),(40,38),(60,60)],[(66,58),(76,86),(80,112)]],
    gelap=[[(-10,39),(-38,46),(-60,76),(-66,116)],[(4,40),(32,50),(54,78),(64,118)]])

# Sanggul: rambut ditarik ke belakang, bulatan diletakkan oleh `sanggul`.
GAYA_RAMBUT["sanggul"] = dict(
    garis=[(-180,130),(-100,124),(-78,112),(-70,96),(-64,78),(-54,62),(-38,50),(-18,44),(4,44),(24,49),(42,60),
           (55,76),(64,96),(72,112),(98,124),(180,130)],
    jambul=.05, belah=6, tinggi=48, lebar=60,
    gores=[[(-40,50),(-30,34),(-14,18)],[(-60,72),(-54,44),(-36,20)],[(-14,44),(-8,30),(0,16)],[(16,46),(16,30),(12,16)],
           [(44,60),(42,38),(32,20)],[(66,94),(66,56),(52,26)],[(-72,98),(-72,60),(-58,28)]],
    kilat=[[(-26,40),(-18,26),(-6,15)],[(30,46),(30,30),(22,17)],[(56,66),(56,44),(44,24)]],
    gelap=[[(-52,60),(-44,40),(-26,20)],[(54,72),(54,46),(40,22)]])


def helai_panjang(L, c, r, f, s, u, w, terang):
    """Dua untai di belakang pipi yang melengkung ke bahu."""
    m = bahan("rambut" + L.nama, None, w, BAYANG, .02, rim=.24, tepi=terang)
    for t in (-1, 1):
        P = [(t * .86, -.24, .10, .20, .26), (t * 1.02, -.20, -.42, .25, .28), (t * 1.05, -.12, -.94, .24, .25), (t * .92, .0, -1.40, .09, .10)]
        tabung(L, f"untai{t}", [(*(c + r * (-x * s + y * f + z * u)), a * r, b * r) for x, y, z, a, b in P], m, f, 40, 40, bulat=(r * .14, r * .08), dalam=.8)


def sanggul(L, c, r, f, s, u, w, terang):
    """Bulatan rambut di puncak belakang dengan ikat dan dua goresan melingkar."""
    m = bahan("rambut" + L.nama, None, w, BAYANG, .02, rim=.24, tepi=terang); p = c + r * (u * 1.22 - f * .10 - s * .10)
    ob = bola(L, "bulatan", p, (r * .43, r * .40, r * .37), m, 40, f, atas=u)
    tabung(L, "ikat", [(*(c + r * (u * .94 - f * .06 - s * .08)), r * .30, r * .28), (*(c + r * (u * 1.0 - f * .07 - s * .085)), r * .30, r * .28)], bahan("ikat" + L.nama, None, "#b8433c", BAYANG, 0), f, 40, 8, dalam=.8)
    for i, t in enumerate(([(-.30, .02), (-.12, .22), (.14, .20), (.28, .0)], [(-.20, -.12), (.0, .06), (.20, -.06)])):
        try: goresan_kain(L, f"bulat{i}", ob, [p + r * (-x * s + z * u + f * .5) for x, z in t], r * .022, .3)
        except (ValueError, IndexError): pass


def topi_pet(L, c, r, f, u, w="#5c6343", pita="#3d4330"):
    """Topi pet: mahkota lebar, pita, lencana, dan lidah mengilap di atas dahi."""
    s = np.cross(f, u); a = n(u - f * .16); d = n(f + u * .16); o = c + a * r * .52
    m, g, k = bahan("topi" + L.nama, None, w, BAYANG, .02, rim=.28), bahan("pitatopi" + L.nama, None, pita, BAYANG, 0), bahan("lidah" + L.nama, None, "#241a20", "#8a7a88", .35, rim=.3)
    tabung(L, "pita_topi", [(*(o + a * r * h), r * q, r * q) for h, q in ((0, .97), (.12, .97), (.26, .96))], g, d, nu=16, dalam=.8)
    tabung(L, "mahkota", [(*(o + a * r * h), r * q, r * q) for h, q in ((.22, .96), (.40, 1.16), (.54, 1.19), (.66, 1.04), (.70, .60), (.71, .05))], m, d, nu=40, dalam=.9)
    lidah = lambda x, y: o + a * r * (.02 - .24 * y + .10 * (abs(x * 2 - 1)) ** 2) + r * (math.sin((x - .5) * 2.1) * -s + math.cos((x - .5) * 2.1) * d) * (.96 + .40 * y * math.cos((x - .5) * 2.6))
    kisi(L, "lidah", lidah, 40, 8, k, False, r * .03, dalam=.9); bola(L, "lencana", o + a * r * .44 + d * r * 1.15, (r * .10, r * .05, r * .12), bahan("lencana", None, "#e0b04e", BAYANG, 0), 16, d, atas=a, garis=.6)


def gelombang_depan(L, c, r, f, s, u, warna, terang):
    """Bentuk lengkung di atas pelipis, melipat masuk ke belahan rambut."""
    titik = [
        (-.89, .59, .61, .155, .165),
        (-.76, .73, .76, .238, .22),
        (-.48, .76, .75, .23, .204),
        (-.22, .62, .82, .17, .17),
        (.03, .32, .87, .132, .128),
        (.28, .18, .784, .050, .065),
    ]
    simpul = [(*(c + r * (-x*s + y*f + z*u)), a*r, b*r) for x,y,z,a,b in titik]
    m = bahan("lipatan" + L.nama, None, warna, BAYANG, -.34, rim=.18, tepi=terang)
    ob, _ = tabung(L, "jambul", simpul, m, f, 50, 58, bulat=(r*.17,r*.11),
                   garis=.78, dalam=.90)
    kilau = [c + r * (-x*s + y*f + z*u) for x,y,z in [
        (-.785,.83,.635), (-.845,.88,.78), (-.71,.94,.89), (-.51,.95,.865)]]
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
    elif gaya == "panjang": helai_panjang(L, c, r, f, s, u, w, terang)
    elif gaya == "sanggul": sanggul(L, c, r, f, s, u, w, terang)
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
        potongan="jas", kain=f"jas_{nama}", lengan=f"lengan_{nama}", kaki="celana_jas", sepatu="#7a4b35",
        manset="#f3debb", lipat="#263340", tali=None, kerah=None, tangan=.118, leher=.862,
        topi=None, rambut=rambut, kumis=kumis,
    )


KOSTUM = {
    "kurir": jas("kurir", ("sisir", "#71422d", "#c78954")),
    "kepala": jas("kepala", ("ombak", "#412e2a", "#7d5847"), ("#4a3029", "#936855")),
    # Rambut `None` menghasilkan kepala botak.
    "perwira": dict(jas("kurir", None, ("#3a2a26", "#82604e")), potongan="seragam", kain="seragam", lengan="lengan_seragam", manset="#7d8558", lipat="#343a29", topi=topi_pet),
    "ilmuwan": dict(jas("kurir", ("sanggul", "#4b3a3f", "#9a7f7c")), potongan="lab", kain="lab", lengan="lengan_lab", manset="#fffdf6", lipat="#b9b0ad"),
    "warga": dict(jas("kurir", ("panjang", "#8a5a34", "#d9a566")), potongan="jubah", kain="jubah", lengan="lengan_jubah", kaki="kaki_polos", manset="#fffdf8", lipat="#c4b49a", sepatu="#8a5a3c"),
    "senator": dict(jas("kurir", None), potongan="jubah", kain="jubah", lengan="lengan_jubah", kaki="kaki_polos", manset="#fffdf8", lipat="#c4b49a", sepatu="#8a5a3c"),
}
