"""Dinding, lantai, dan perabot untuk ruang berperspektif. ruang.py [nama ...] menulis ke film/.

Gambar lantai dan dinding dilihat tegak lurus. `lantai` dan `dinding` di fframes menariknya ke titik hilang
yang sama. Garis tinta di sisi kanan setiap bidang lebih terang karena cahaya datang dari kanan atas.
"""
import math
import numpy as np, skia
import lokasi
from alam import A, Kertas, klip
from tinta import *

T = "#120b0c"
# Warna dasar, bayangan, terang, dan warna kedua.
KANTOR = ("#6d5a54", "#46363a", "#93796a", "#3b4a55")
AULA = ("#8c7d74", "#574a52", "#b9a78f", "#7c2f35")


def isi(c, q, w, garis=10, terang=None, gelap=None, d=(-7, 9)):
    """Bidang bertinta: kontur, warna dasar, lalu satu tepi terang dan satu bayangan tegas."""
    if garis: c.drawPath(q, cat(T, 1, garis=garis * 2))
    c.drawPath(q, cat(w))
    if gelap: c.drawPath(kurang(q, ubah(q, matriks(-d[0] * 2.4, -d[1] * 2.4))), cat(gelap))
    if terang: c.drawPath(kurang(q, ubah(q, matriks(*d))), cat(terang))


def serat(c, q, x, y, w, h, warna_, g, n=8, tegak=False):
    """Serat kayu: goresan panjang searah papan, dengan satu mata kayu sesekali."""
    with klip(c, q):
        for _ in range(n):
            a, b = A(g, 0, 1), A(g, .1, .9); l = A(g, .2, .6); k = A(g, -5, 5)
            p = [(x + a * w, y + b * h), (x + (a + l / 2) * w, y + b * h + k), (x + (a + l) * w, y + b * h)] if not tegak else [(x + b * w, y + a * h), (x + b * w + k, y + (a + l / 2) * h), (x + b * w, y + (a + l) * h)]
            c.drawPath(goresan(p, A(g, 2.5, 7)), cat(warna_, A(g, .35, .8)))
        if g.random() < .22:
            u, v = x + A(g, .2, .8) * w, y + A(g, .35, .65) * h; r = min(w, h) * .17
            for i in range(3): c.drawPath(ubah(lingkar(0, 0, r * (1.7 if not tegak else 1) * (1 - i * .3), r * (1 if not tegak else 1.7) * (1 - i * .3)), matriks(u, v)), cat(warna_, .7, garis=3.5))


def kecilkan(k):
    """Salinan seperdelapan untuk bagian lantai atau dinding yang jauh."""
    w, h = k.w // 8, k.h // 8; s = skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(w, h))
    s.getCanvas().drawImageRect(k.f.makeImageSnapshot(), skia.Rect(0, 0, w, h), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); s.makeImageSnapshot().save(f"{lokasi.FILM}/{k.nama}_k.png", skia.kPNG)


# ---------- lantai berulang 2400 x 2400 px ----------
def lantai_papan(nama="lantai_papan", N=("#5f4136", "#6e4c3b", "#7d5842", "#553a35"), benih=4):
    """Papan memanjang menjauhi kamera, jadi celahnya menuju titik hilang."""
    n = 2400; k = Kertas(nama, n, n, "#2a1a1a"); c = k.c; g = np.random.default_rng(benih); w = n // 8
    for i in range(8):
        y0 = int(g.integers(200, 1000))
        for y, h in ((y0 - n, n - 900), (y0 - 900, 900), (y0, n - 900), (y0 + n - 900, 900)):
            q = kotak(i * w + 5, y + 5, w - 10, h - 10); b = N[int(g.integers(0, 4))] if y >= y0 - 900 else N[i % 4]; c.drawPath(q, cat(b)); serat(c, q, i * w, y, w, h, kali(b, (.66, .60, .66)), np.random.default_rng(benih + i * 7 + (h == 900)), 9, True)
            c.drawPath(kurang(q, ubah(q, matriks(-8, 0))), cat(campur(b, "#f0c890", .34)))
            for e in (26, h - 26): c.drawPath(lingkar(i * w + w / 2, y + e, 8), cat(T))
    k.simpan(True); kecilkan(k)


def lantai_ubin():
    """Ubin dua warna dengan pantulan miring dan beberapa retakan."""
    n = 2400; k = Kertas("lantai_ubin", n, n, "#2b2430"); c = k.c; g = np.random.default_rng(6); s = n // 6
    for i in range(6):
        for j in range(6):
            q = kotak(i * s + 6, j * s + 6, s - 12, s - 12, 5); w = campur("#a89a8c" if (i + j) % 2 else "#5b4c54", "#8f7f78", A(g, 0, .22)); c.drawPath(q, cat(w))
            with klip(c, q):
                u = A(g, .1, .7) * s; c.drawPath(segi((i * s + u, j * s), (i * s + u + 60, j * s), (i * s + u - 120, (j + 1) * s), (i * s + u - 180, (j + 1) * s)), cat("#fff3dc", .12)); c.drawPath(kurang(q, ubah(q, matriks(-7, 7))), cat("#fff3dc", .40))
                if g.random() < .2: x, y = i * s + A(g, 40, 200), j * s + 6; c.drawPath(goresan([(x, y), (x + 50, y + 90, True), (x + 20, y + 170, True), (x + 90, y + 260)], 9, "b"), cat(T, .8))
    k.simpan(True); kecilkan(k)


def jalan_batu():
    """Paving jalan: batu bersudut tumpul dalam baris yang bergeser."""
    n = 2400; k = Kertas("jalan_batu", n, n, "#4c4036"); c = k.c; g = np.random.default_rng(8); b = 8; t = n // b
    for j in range(b):
        m = 6; w = n // m; ge = [A(g, -46, 46) for _ in range(m)]
        for i in range(-1, m + 1):
            x0 = i * w + ge[i % m] + (w // 2 if j % 2 else 0); x1 = (i + 1) * w + ge[(i + 1) % m] + (w // 2 if j % 2 else 0); r = np.random.default_rng(j * 31 + i % m); d = lambda: float(r.uniform(-13, 13)); y = j * t
            q = jalur([(x0 + 26, y + 11 + d()), (x1 - 26, y + 11 + d()), (x1 - 10, y + 40), (x1 - 11 + d() * .4, y + t - 40), (x1 - 34, y + t - 11), (x0 + 30, y + t - 11), (x0 + 11, y + t - 36), (x0 + 11, y + 38)]); w_ = ("#a08c6c", "#b09a76", "#93805f", "#a99170")[int(r.integers(0, 4))]
            c.drawPath(q, cat(T, .85, garis=10)); c.drawPath(q, cat(w_)); c.drawPath(kurang(q, ubah(q, matriks(-9, 9))), cat("#ddc797", .8)); c.drawPath(kurang(q, ubah(q, matriks(10, -12))), cat("#6c5a48", .75))
            with klip(c, q):
                for _ in range(3): u, v = float(r.uniform(x0, x1)), float(r.uniform(y, y + t)); c.drawPath(goresan([(u, v), (u + 40, v + d()), (u + 95, v)], 6), cat("#6c5a48", .6))
    k.simpan(True); kecilkan(k)


# ---------- dinding: 1000 px per T ----------
def panel(c, x, y, w, h, N, g):
    """Panel kayu di bagian bawah dinding."""
    q = kotak(x, y, w, h); isi(c, q, N[1], 7, campur(N[1], N[2], .6)); d = 34; q = kotak(x + d, y + d, w - 2 * d, h - 2 * d); isi(c, q, campur(N[1], N[0], .45), 5, N[2], kali(N[1], (.7, .7, .75))); serat(c, q, x + d, y + d, w - 2 * d, h - 2 * d, kali(N[1], (.7, .66, .7)), g, 5, True)


def jendela(c, x, y, w, h, langit=("#f7d68c", "#f3a765"), kisi=3):
    """Jendela tinggi berkisi. Kacanya sumber cahaya, jadi tetap paling terang di dinding."""
    isi(c, kotak(x - 40, y - 40, w + 80, h + 80, 6), "#4a3532", 9, "#a8775a"); q = kotak(x, y, w, h); c.drawPath(q, cat(T, 1, garis=14)); c.drawPath(q, gradien((0, y), (0, y + h), [(0, langit[0], 1), (1, langit[1], 1)]))
    with klip(c, q):
        for i, (u, t) in enumerate(((.0, .30), (.17, .22), (.36, .36), (.62, .25), (.80, .33))): c.drawRect(skia.Rect(x + u * w, y + h * (1 - t), x + (u + .24) * w, y + h), cat(campur(langit[1], "#7b4a52", .45 + .1 * (i % 2))))
        c.drawPath(segi((x + w * .55, y), (x + w * .85, y), (x + w * .35, y + h), (x + w * .05, y + h)), cat("#ffffff", .22))
    for i in range(1, 2): c.drawRect(skia.Rect(x + w * i / 2 - 13, y, x + w * i / 2 + 13, y + h), cat(T)); c.drawRect(skia.Rect(x + w * i / 2 - 6, y, x + w * i / 2 + 7, y + h), cat("#a8775a"))
    for i in range(1, kisi): c.drawRect(skia.Rect(x, y + h * i / kisi - 12, x + w, y + h * i / kisi + 12), cat(T)); c.drawRect(skia.Rect(x, y + h * i / kisi - 6, x + w, y + h * i / kisi + 6), cat("#a8775a"))
    isi(c, kotak(x - 70, y + h + 34, w + 140, 42, 5), "#6a4a3e", 9, "#c08d68")


def polos(k, N, g, noda=9):
    """Plester bertekstur cat dengan sapuan tegak dan gelap ke langit-langit."""
    c = k.c
    for _ in range(noda * 6): x, y, l = A(g, 0, k.w), A(g, 0, k.h * .7), A(g, 160, 620); c.drawPath(goresan([(x, y), (x + A(g, -14, 14), y + l / 2), (x + A(g, -20, 20), y + l)], A(g, 30, 120)), cat(N[0] if g.random() < .4 else campur(N[0], N[2 if g.random() < .5 else 1], .35), A(g, .18, .5)))
    c.drawRect(skia.Rect(0, 0, k.w, k.h * .45), gradien((0, 0), (0, k.h * .45), [(0, N[1], .85), (1, N[1], 0)]))


def dinding_kantor():
    """Dinding belakang 3,2 T x 2,2 T: dua jendela, peta di tengah, dan panel kayu."""
    N = KANTOR; k = Kertas("dinding_kantor", 3200, 2200, N[0]); c = k.c; g = np.random.default_rng(3); polos(k, N, g)
    for x in (330, 2310): jendela(c, x, 420, 560, 980)
    q = kotak(1200, 520, 800, 620, 4); isi(c, q, "#d9c290", 10, "#fff0c0", "#a98a63")
    with klip(c, q):
        for i, (x, y, s) in enumerate(((1380, 760, 1.0), (1700, 700, 1.25), (1560, 990, .8), (1860, 980, .6))): p = jalur([(x + math.cos(a) * 130 * s * (1 + .25 * math.sin(a * 3 + i)), y + math.sin(a) * 86 * s * (1 + .2 * math.cos(a * 4 + i))) for a in np.linspace(0, 6.28, 11)[:-1]]); c.drawPath(p, cat("#5a3b30", 1, garis=8)); c.drawPath(p, cat(("#9aa56a", "#b9784f", "#8aa08e", "#c39a52")[i]))
        c.drawPath(goresan([(1300, 960), (1480, 860), (1660, 900), (1840, 760)], 9, ""), cat("#9d2f2a"))
        for x in range(1300, 2000, 130): c.drawRect(skia.Rect(x, 520, x + 3, 1140), cat("#5a3b30", .35))
    for x in (1200, 2000): c.drawPath(lingkar(x, 522, 17), cat(T)); c.drawPath(lingkar(x - 3, 518, 9), cat("#e8b550"))
    for x in range(0, 3200, 320): panel(c, x, 1600, 320, 540, N, g)
    isi(c, kotak(-20, 1560, 3240, 48), campur(N[1], N[2], .5), 8, N[2]); isi(c, kotak(-20, 2130, 3240, 90), kali(N[1], (.75, .72, .78)), 8, N[0]); isi(c, kotak(-20, -20, 3240, 110), N[1], 9, N[0]); k.simpan()


def dinding_sisi():
    """Dinding samping berulang 2,4 T: rak buku di antara bidang plester dan panel."""
    N = KANTOR; k = Kertas("dinding_sisi", 2400, 2200, kali(N[0], (.88, .86, .92))); c = k.c; g = np.random.default_rng(5); polos(k, [kali(w, (.88, .86, .92)) for w in N], g)
    for x in range(0, 2400, 400): panel(c, x, 1600, 400, 540, N, g)
    isi(c, kotak(-20, 1560, 2440, 48), campur(N[1], N[2], .5), 8, N[2]); gambar_rak(c, 700, 300, 1000, 1830, g); isi(c, kotak(-20, 2130, 2440, 90), kali(N[1], (.75, .72, .78)), 8, N[0]); isi(c, kotak(-20, -20, 2440, 110), N[1], 9, N[0]); k.simpan(); kecilkan(k)


def gambar_rak(c, x, y, w, h, g, baris=5):
    """Rak buku: punggung buku berbeda tinggi, beberapa miring, dan celah gelap di belakangnya."""
    isi(c, kotak(x, y, w, h, 6), "#5b3c32", 13, "#a06c4c"); d = 42; t = (h - d) / baris
    for j in range(baris):
        y0, y1 = y + d + j * t, y + (j + 1) * t; q = kotak(x + d, y0, w - 2 * d, y1 - y0); c.drawPath(q, cat("#1f1418"))
        with klip(c, q):
            u = x + d + 12
            while u < x + w - d - 40:
                b, tt = A(g, 34, 74), A(g, .62, .90) * (y1 - y0); m = A(g, 7, 12) if g.random() < .14 else 0; w_ = ("#8c3a35", "#3f5f66", "#a9803f", "#57684a", "#6a4a63", "#c0ab86")[int(g.integers(0, 6))]
                c.save(); c.translate(u + b / 2, y1); c.rotate(m); q2 = kotak(-b / 2, -tt, b - 3, tt, 3); c.drawPath(q2, cat(T, 1, garis=9)); c.drawPath(q2, cat(w_)); c.drawPath(kurang(q2, ubah(q2, matriks(-7, 0))), cat(campur(w_, "#ffe9bd", .4)))
                for v in (.18, .80): c.drawRect(skia.Rect(-b / 2, -tt * v - 6, b / 2 - 3, -tt * v + 2), cat("#e6c67c", .8))
                c.restore(); u += b + (m and 26)
                if g.random() < .07: u += A(g, 40, 110)
        c.drawRect(skia.Rect(x + d, y0, x + w - d, y0 + 26), cat(T, .55)); isi(c, kotak(x + 14, y1 - 2, w - 28, 30, 3), "#7a5140", 8, "#bd8860")


def fasad(nama, dasar, atap, benih, lantai_=3):
    """Muka bangunan 1,6 T x 2,8 T. Jendela tidak seragam: tertutup, terbuka, atau berjemuran."""
    k = Kertas(nama, 1700, 3000); c = k.c; g = np.random.default_rng(benih); q = kotak(50, 260, 1600, 2700); isi(c, q, dasar, 15, campur(dasar, "#fff2cc", .55), None, (-16, 0))
    with klip(c, q):
        for _ in range(60): x, y = A(g, 0, 1700), A(g, 300, 2900); c.drawPath(goresan([(x, y), (x + A(g, 60, 200), y + A(g, -8, 8)), (x + A(g, 220, 460), y)], A(g, 14, 60)), cat(campur(dasar, ("#ffffff", "#5a3a3a")[int(g.integers(0, 2))], .22), A(g, .25, .6)))
        for _ in range(9):  # plester lepas memperlihatkan bata
            x, y = A(g, 80, 1500), A(g, 400, 2700)
            for i in range(int(g.integers(2, 5))): isi(c, kotak(x + (i % 2) * 74, y + (i // 2) * 38 + (i % 2) * 6, 66, 30, 4), "#b06a4c", 4, "#d99a74")
        c.drawRect(skia.Rect(50, 260, 1650, 520), gradien((0, 260), (0, 520), [(0, T, .7), (1, T, 0)]))
    for j in range(lantai_ - 1):
        for i in range(3):
            x, y = 210 + i * 460, 560 + j * 720; isi(c, kotak(x - 24, y - 24, 348, 468, 5), campur(dasar, "#4d3230", .55), 9, campur(dasar, "#ffffff", .35)); q = kotak(x, y, 300, 420); c.drawPath(q, cat("#2a2230")); r = g.random()
            if r < .45:
                for s in (0, 1): isi(c, kotak(x + s * 152, y, 148, 420), atap, 7, campur(atap, "#ffe9c0", .5)); [c.drawPath(goresan([(x + s * 152 + 22, y + 40 + v * 46), (x + s * 152 + 126, y + 40 + v * 46)], 9, ""), cat(kali(atap, (.55, .5, .55)))) for v in range(8)]
            elif r < .8: c.drawPath(segi((x, y), (x + 120, y), (x + 40, y + 420), (x, y + 420)), cat("#8fa3ad", .55)); c.drawRect(skia.Rect(x + 143, y, x + 157, y + 420), cat(T)); c.drawRect(skia.Rect(x, y + 200, x + 300, y + 214), cat(T))
            else: c.drawRect(skia.Rect(x, y, x + 300, y + 420), cat("#ffd277")); isi(c, jalur([(x + 70, y + 420, True), (x + 80, y + 290), (x + 150, y + 230), (x + 220, y + 290), (x + 230, y + 420, True)]), "#4a2f38", 0)
            isi(c, kotak(x - 44, y + 432, 388, 36, 4), campur(dasar, "#4d3230", .35), 8, "#f6e2b4")
    y = 260 + 720 * lantai_ - 260; q = jalur(f"640,2960! 640,{y+330} 850,{y+140} 1060,{y+330} 1060,2960!"); isi(c, q, "#4a2f2c", 13, "#91604a"); c.drawPath(goresan([(850, y + 190), (850, 2960)], 9, ""), cat(T)); c.drawPath(lingkar(900, 2580, 17), cat("#e0b04e"))
    q = segi((160, y + 60), (1540, y + 60), (1620, y + 190), (80, y + 190)); isi(c, q, "#9c3c37", 13)  # kerai toko
    with klip(c, q):
        for i in range(0, 12, 2): c.drawPath(segi((160 + i * 115, y + 60), (160 + (i + 1) * 115, y + 60), (80 + (i + 1) * 128, y + 190), (80 + i * 128, y + 190)), cat("#f0dcb4"))
        c.drawPath(segi((80, y + 168), (1620, y + 168), (1620, y + 190), (80, y + 190)), cat(T, .3))
    q = segi((0, 290), (130, 60), (1570, 60), (1700, 290)); isi(c, q, atap, 15)
    with klip(c, q):
        for j in range(4):
            for i in range(-1, 24): c.drawPath(ubah(jalur("0,0! 8,46 38,60 68,46 76,0!"), matriks(i * 76 + (j % 2) * 38, 60 + j * 58)), cat(campur(atap, "#ffe0b0", A(g, 0, .28)))); c.drawPath(ubah(goresan([(0, 0), (8, 46), (38, 60), (68, 46), (76, 0)], 8, ""), matriks(i * 76 + (j % 2) * 38, 60 + j * 58)), cat(T, .85))
    k.simpan()


def dinding_aula():
    """Dinding samping aula berulang 2,4 T: relung, pita hias, dan panji."""
    N = AULA; k = Kertas("dinding_aula", 2400, 2600, N[0]); c = k.c; g = np.random.default_rng(9); polos(k, N, g)
    for x in (120, 1320):
        q = jalur(f"{x},2360! {x},900 {x+480},480 {x+960},900 {x+960},2360!"); isi(c, q, N[1], 14, N[2]); q = jalur(f"{x+90},2360! {x+90},960 {x+480},600 {x+870},960 {x+870},2360!"); isi(c, q, "#2f2734", 9); p = segi((x + 300, 700), (x + 660, 700), (x + 660, 1720), (x + 480, 1860), (x + 300, 1720)); isi(c, p, N[3], 11, "#c9564e", "#4b1b26")
        c.drawPath(goresan([(x + 330, 740), (x + 330, 1690), (x + 480, 1810), (x + 630, 1690), (x + 630, 740)], 12, ""), cat("#d9a94b")); c.drawPath(ubah(segi(*[(math.cos(i * math.pi / 8) * (92 if i % 2 else 48), math.sin(i * math.pi / 8) * (92 if i % 2 else 48)) for i in range(16)]), matriks(x + 480, 1180)), cat("#d9a94b"))
    isi(c, kotak(-20, 2360, 2440, 260), N[1], 11, N[2]); isi(c, kotak(-20, 200, 2440, 110), N[2], 11, "#e9d8b4")
    for x in range(0, 2400, 120): isi(c, kotak(x + 22, 226, 76, 58, 4), N[0], 5)
    k.simpan(); kecilkan(k)


def pilar():
    """Pilar beralur 2,4 T. Dirikan berpasangan di beberapa jarak agar barisnya menuju titik hilang."""
    k = Kertas("pilar", 700, 2600); c = k.c; g = np.random.default_rng(2); q = kotak(130, 230, 440, 2160); isi(c, q, "#b3a494", 16)
    with klip(c, q):
        for i in range(7): x = 130 + i * 63; w = campur("#5b4c57", "#e8d9bb", min(1, i / 5)); c.drawRect(skia.Rect(x, 230, x + 63, 2390), cat(w)); c.drawRect(skia.Rect(x, 230, x + 15, 2390), cat(T, .75 if i < 5 else .5))
        for _ in range(14): x, y = A(g, 140, 560), A(g, 260, 2300); c.drawPath(goresan([(x, y), (x + 14, y + 50, True), (x - 8, y + 110)], 7, "b"), cat(T, .6))
        c.drawRect(skia.Rect(130, 230, 570, 460), gradien((0, 230), (0, 460), [(0, T, .7), (1, T, 0)]))
    for x, y, w, h in ((40, 40, 620, 90), (90, 130, 520, 100), (90, 2380, 520, 90), (30, 2470, 640, 100)): isi(c, kotak(x, y, w, h, 10), "#a59584", 15, "#efe0c0", "#6d5d62", (-8, 10))
    k.simpan()


def tirai():
    """Tirai berlipat 2,4 T untuk tepi depan atau belakang panggung."""
    k = Kertas("tirai", 900, 2600); c = k.c; q = jalur("60,20! 850,20! 830,700 800,1300 600,1800 560,2560! 60,2560!"); isi(c, q, "#84262f", 17)
    with klip(c, q):
        for i in range(9): x = 40 + i * 96; e = lambda y: x - (x - 60) * .42 * max(0, (y - 700) / 1900); c.drawPath(jalur([(x, 0, True), (e(900), 900), (e(1700), 1700), (e(2600), 2600, True), (e(2600) + 40, 2600, True), (e(1700) + 56, 1700), (e(900) + 58, 900), (x + 58, 0, True)]), cat("#4a1420")); c.drawPath(goresan([(x + 78, 0), (e(900) + 74, 900), (e(1700) + 70, 1700), (e(2600) + 50, 2600)], 13, ""), cat("#c74a49"))
    q = jalur("20,1650 330,1740 640,1690 650,1780 330,1850 20,1750"); isi(c, q, "#d6a243", 13, "#ffe39a"); k.simpan()


def batang_gelap():
    """Batang hutan gelap 2,6 T dengan akar dan dahan patah."""
    for v in (0, 1):
        k = Kertas(f"batang_gelap{v}", 1300, 2700); c = k.c; g = np.random.default_rng(20 + v); s = 1 if v else -1; X = lambda x: 650 + (x - 650) * s
        p = [(180, 2660, 1), (400, 2480), (500, 2100), (530, 1400), (500, 700), (460, 0, 1), (800, 0, 1), (790, 700), (770, 1150), (960, 960), (1160, 900, 1), (1180, 960, 1), (980, 1060), (790, 1330), (800, 2050), (900, 2450), (1140, 2660, 1), (820, 2600), (640, 2670, 1), (430, 2610)]; q = jalur([(X(a[0]), *a[1:]) for a in p]); isi(c, q, "#2b2c40", 17)
        with klip(c, q):
            c.drawPath(kurang(q, ubah(q, matriks(-62, 0))), cat("#4d5872"))
            for _ in range(46): x, y, l = A(g, 440, 840), A(g, 0, 2600), A(g, 120, 420); c.drawPath(goresan([(x, y), (x + A(g, -16, 16), y + l / 2), (x + A(g, -10, 10), y + l)], A(g, 8, 22)), cat("#0c0d18", A(g, .6, 1)))
            c.drawPath(kurang(q, ubah(q, matriks(-13, 5))), cat("#a4c4d8"))
            c.drawRect(skia.Rect(0, 0, 1300, 900), gradien((0, 0), (0, 900), [(0, "#0c0d18", .9), (1, "#0c0d18", 0)]))
        k.simpan()


def meja_atas():
    """Daun meja dilihat dari atas, 2400 x 2400 px, untuk adegan benda berganti di satu meja."""
    n = 2400; k = Kertas("meja_atas", n, n, "#6b4636"); c = k.c; g = np.random.default_rng(12); t = n // 6
    for j in range(6):
        q = kotak(-10, j * t + 5, n + 20, t - 10); w = ("#7a5040", "#6b4636", "#855a45", "#744b3a")[j % 4]; c.drawPath(q, cat(w)); serat(c, q, 0, j * t, n, t, kali(w, (.62, .56, .62)), g, 26); c.drawPath(kurang(q, ubah(q, matriks(0, 9))), cat("#d29a70", .7)); c.drawRect(skia.Rect(0, j * t - 6, n, j * t + 6), cat(T))
    k.simpan(True); kecilkan(k)


KERJA = {
    "lantai_papan": (lantai_papan,), "lantai_ubin": (lantai_ubin,), "jalan_batu": (jalan_batu,), "meja_atas": (meja_atas,),
    "dinding_kantor": (dinding_kantor,), "dinding_sisi": (dinding_sisi,), "dinding_aula": (dinding_aula,),
    "fasad_krem": (fasad, "fasad_krem", "#cbb083", "#a34a37", 14), "fasad_bata": (fasad, "fasad_bata", "#b57a5e", "#5d6a68", 15), "fasad_biru": (fasad, "fasad_biru", "#93a5a0", "#7d4a3c", 18),
    "pilar": (pilar,), "tirai": (tirai,), "batang_gelap": (batang_gelap,),
}

if __name__ == "__main__":
    tambahan = lokasi.episode("ruang_baru")
    if tambahan:
        KERJA.update(tambahan.KERJA)
    lokasi.gambar(KERJA, "Ruang")
