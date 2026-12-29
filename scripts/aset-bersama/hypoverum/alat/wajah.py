"""Wajah datar bertinta di atas kepala polos dari Blender. Satuan: jari-jari kepala = 1, (0,0) = pusat kepala.

Mata, alis, kumis, dan mulut dirakit dari bagian `Muka`. Mulut boleh keluar dari garis kepala.
Tiap ekspresi menerima `v`: 0 atau 1, dua gambar yang bergantian saat tokoh bicara, tertawa, atau gemetar.
Semua ekspresi menghadap tiga perempat ke kanan. `wajah.py` membuat lembar ekspresi gambar/ekspresi.png.
"""
import math, sys
from contextlib import contextmanager
import numpy as np, skia
import lokasi
from tinta import *
from kepala import bentuk_kepala

T, RONGGA, RONGGA2, LIDAH, LIDAH2, LIDAH3 = "#140b09", "#a1898a", "#7d676e", "#c8705f", "#9c4f4b", "#ec9b80"
BIRU, BIRU2, UNGU = "#3fe6f2", "#c8fbff", "#c9b3b2"
NILA, RONA = "#8f8cc4", "#f0715f"  # bayang syok di dahi, rona pipi


class Muka:
    """Kanvas dengan pusat, jari-jari, dan kemiringan kepala. `cermin` membalik kiri dan kanan."""

    def __init__(s, c, x, y, r, miring=0, cermin=False, tebal=1.0, warna_kumis=None, tanpa_mata=False):
        s.c, s.r, s.k, s.warna_kumis, s.berkumis = c, r, tebal, warna_kumis, False; s.m = matriks(x, y, miring, -1 if cermin else 1, 1)
        s.tanpa_mata, s.mata = tanpa_mata, []  # `mata`: pusat dan jari-jari tiap mata dalam piksel gambar

    @contextmanager
    def bibir(s, turun):
        """Turunkan mulut di bawah kumis. Tokoh tanpa kumis tidak berubah."""
        lama = s.m
        if s.warna_kumis: s.m = skia.Matrix.Concat(s.m, matriks(0, turun * s.r))
        try: yield
        finally: s.m = lama

    def catat(s, x, y, rx):
        """Simpan letak mata. Hasil True berarti mata digambar terpisah, misalnya mata goyang di fframes."""
        q = s.m.mapXY(x * s.r, y * s.r); s.mata.append((q.x(), q.y(), rx * s.r)); return s.tanpa_mata

    def j(s, spec, tutup=True):
        return ubah(jalur([(x * s.r, y * s.r, *k) for x, y, *k in titik(spec)], tutup), s.m)

    def isi(s, spec, w, a=1.0): s.c.drawPath(s.j(spec), cat(w, a))

    def garis(s, spec, l, lancip="ab", w=T, a=1.0):
        s.c.drawPath(ubah(goresan([(x * s.r, y * s.r, *k) for x, y, *k in titik(spec)], l * s.k * s.r, lancip), s.m), cat(w, a))

    def tepi(s, q, l, w=T): s.c.drawPath(q, cat(w, 1, garis=l * s.k * s.r))

    def di_dalam(s, q): s.c.save(); s.c.clipPath(q, skia.ClipOp.kIntersect, True)

    def oval(s, x, y, rx, ry, putar=0):
        return ubah(ubah(lingkar(0, 0, rx * s.r, ry * s.r), matriks(x * s.r, y * s.r, putar)), s.m)

    # ---------- mata ----------
    def kosong(s, x, y, rx=.17, ry=.105, putar=-18, l=.036, kantung=2):
        """Mata putih tanpa biji: panik, teriak, murka. Garis kedua di bawahnya membuat bingkai tidak rata."""
        if s.catat(x, y, rx): return
        q = s.oval(x, y, rx, ry, putar); s.c.drawPath(q, cat("#ffffff")); s.tepi(q, l)
        s.tepi(s.oval(x + .012, y + .012, rx * 1.02, ry * .98, putar + 5), l * .38)
        a = math.radians(putar)
        for i in range(kantung):
            d = ry + .055 + i * .05; k = rx * (.72 - .25 * i); ox, oy = x - math.sin(a) * d, y + math.cos(a) * d
            s.garis(f"{ox-math.cos(a)*k},{oy-math.sin(a)*k-.02} {ox},{oy+.012} {ox+math.cos(a)*k},{oy+math.sin(a)*k-.02}", .016)

    def malas(s, x, y, l=.17, t=.105, putar=0, arah=1, kantung=2):
        """Mata setengah tertutup: kelopak lurus yang lebih panjang dari isi hitamnya. Ini mata sehari-hari di acuan."""
        if s.catat(x, y + t * .4, l): return
        a = math.radians(putar); R = lambda u, v: f"{x+u*math.cos(a)-v*math.sin(a):.4f},{y+u*math.sin(a)+v*math.cos(a):.4f}"
        s.isi(f"{R(-l*.82,0)}! {R(l*.82,0)}! {R(l*.62,t*.82)} {R(0,t)} {R(-l*.62,t*.75)}", T)
        s.garis(f"{R(-l*1.3 if arah>0 else -l,-.004)} {R(0,-.012)} {R(l if arah>0 else l*1.3,-.004)}", .034, "ab")
        for i in range(kantung): s.garis(f"{R(-l*.5*arah,t+.045+i*.05)} {R(l*.15*arah,t+.06+i*.05)} {R(l*(.9-.3*i)*arah,t*.55+.03+i*.055)}", .016)

    def pupil(s, x, y, rx, ry):
        """Biji mata di dalam `kosong`. Dilewati jika mata digambar terpisah."""
        if not s.tanpa_mata: s.c.drawPath(s.oval(x, y, rx, ry), cat(T))

    def bulat(s, x, y, rx=.13, ry=.085, putar=0):
        if not s.catat(x, y, rx): s.c.drawPath(s.oval(x, y, rx, ry, putar), cat(T))

    def pejam(s, x, y, l=.17, arah=1):
        """Mata terpejam kuat seperti tanda >: dua goresan, garis kedua lebih tipis."""
        s.garis(f"{x-l*arah},{y-.115} {x+l*.2*arah},{y-.035} {x+l*arah},{y+.012}", .058, "a"); s.garis(f"{x+l*arah},{y+.012} {x+l*.1*arah},{y+.04} {x-l*.85*arah},{y+.115}", .05, "b")
        s.garis(f"{x-l*1.0*arah},{y+.02} {x-l*1.35*arah},{y+.0}", .018, "b"); s.garis(f"{x-l*.95*arah},{y-.035} {x-l*1.4*arah},{y-.075}", .018, "b")

    def senang(s, x, y, l=.17):
        s.garis(f"{x-l},{y+.05} {x},{y-.075} {x+l},{y+.05}", .05)

    def binar(s, x, y, r=.20):
        """Mata memohon: bulatan hitam berisi tiga kilap."""
        if s.catat(x, y, r): return
        s.c.drawPath(s.oval(x, y, r, r * 1.08), cat(T))
        for a, b, k in ((-.28, -.38, .46), (.40, .12, .34), (-.22, .50, .30)): s.c.drawPath(s.oval(x + a * r, y + b * r, k * r, k * r * 1.05), cat("#ffffff"))

    def sipit(s, x, y, rx=.15, ry=.10, putar=0, pupil=0.0):
        """Mata sayu: kelopak atas lurus, bidang putih setengah lingkaran. `pupil` menggeser biji dari -1 sampai 1."""
        if s.catat(x, y, rx): return
        a = math.radians(putar); R = lambda u, v, t="": f"{x+u*math.cos(a)-v*math.sin(a):.4f},{y+u*math.sin(a)+v*math.cos(a):.4f}{t}"
        q = s.j(f"{R(-rx,0,'!')} {R(0,-ry*.16)} {R(rx,0,'!')} {R(rx*.66,ry*.8)} {R(0,ry)} {R(-rx*.66,ry*.8)}"); s.c.drawPath(q, cat("#ffffff"))
        s.di_dalam(q); s.isi(f"{R(rx*(pupil*.5-.33),-ry*.2)} {R(rx*(pupil*.5+.33),-ry*.2)} {R(rx*(pupil*.5+.27),ry*.6)} {R(rx*(pupil*.5-.27),ry*.6)}", T); s.c.restore()
        s.tepi(q, .022); s.garis(f"{R(-rx*1.22,ry*.05)} {R(0,-ry*.2)} {R(rx*1.22,ry*.05)}", .046)
        s.garis(f"{R(-rx*.6,ry+.05)} {R(rx*.1,ry+.075)} {R(rx*.8,ry+.03)}", .015)

    def silang(s, x, y, l=.11):
        s.garis(f"{x-l},{y-l*.8} {x+l},{y+l*.8}", .05); s.garis(f"{x+l},{y-l*.9} {x-l},{y+l*.7}", .05)

    # ---------- alis ----------
    def alis(s, x, y, l=.20, putar=0, lengkung=.10, w=.03, lancip="ab"):
        a = math.radians(putar); R = lambda u, v: f"{x+u*math.cos(a)-v*math.sin(a):.4f},{y+u*math.sin(a)+v*math.cos(a):.4f}"
        s.garis(f"{R(-l,lengkung*.5)} {R(-l*.1,-lengkung*.5)} {R(l,lengkung*.5)}", w, lancip)

    def alis_resah(s, x, y, l=.18, putar=0, w=.03):
        """Alis bergelombang: khawatir, terharu, atau menahan tangis."""
        a = math.radians(putar); p = [(-l, .02), (-l * .55, -.045), (-l * .1, .005), (l * .35, -.05), (l, -.01)]
        s.garis([(x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)) for u, v in p], w)

    def kerut(s, x, y, arah=1):
        """Kerut di antara mata: dua goresan pendek."""
        s.garis(f"{x},{y-.08} {x+.035*arah},{y-.02} {x+.02*arah},{y+.05}", .018); s.garis(f"{x+.06*arah},{y-.05} {x+.085*arah},{y} {x+.075*arah},{y+.04}", .014)

    # ---------- mulut ----------
    def mulut(s, spec, lidah=None, gigi=None, l=.040, gelap=None):
        q = s.j(spec); s.c.drawPath(q, cat(RONGGA)); s.di_dalam(q)
        if gelap: s.isi(gelap, RONGGA2)
        if lidah:
            s.isi(lidah[0], LIDAH)
            if len(lidah) > 1: s.isi(lidah[1], LIDAH2)
            k = s.j(lidah[0]); s.tepi(k, .024); s.di_dalam(k); s.c.translate(-.012 * s.r, .028 * s.r); s.tepi(k, .016, LIDAH3); s.c.restore()
        if gigi: s.isi(gigi, "#ffffff"); s.tepi(s.j(gigi), .022)
        s.c.restore(); s.tepi(q, l); return q

    def gerigi(s, spec, l=.034):
        """Garis mulut gemetar."""
        s.c.drawPath(ubah(goresan([(x * s.r, y * s.r, True) for x, y, *_ in titik(spec)], l * s.r, ""), s.m), cat(T))

    def kumis(s, spec, w, terang, serat, kilap=(), l=.036):
        """Kumis tebal: puncak bergelombang, ujung turun, serat pendek dari tepi bawah, kilap di puncak."""
        q = s.j(spec); s.tepi(q, l * 2); s.c.drawPath(q, cat(w)); s.di_dalam(q)
        s.c.drawPath(kurang(q, ubah(q, matriks(-.02 * s.r, -.075 * s.r))), cat(kali(w, (.70, .62, .64))))
        for i, k in enumerate(serat): s.garis(k, .024 if i % 2 else .032, "b")
        for k in kilap: s.garis(k, .030, "ab", terang)
        s.c.restore(); return q

    # ---------- tambahan ----------
    def keringat(s, x, y, k=1.0, putar=0):
        """Tetes sian dengan bayangan hitam di bawahnya, tanpa garis keliling."""
        a = lambda dx, dy, m: ubah(ubah(jalur(f"0,{-.15*s.r}! {.062*s.r},{.01*s.r} 0,{.075*s.r} {-.062*s.r},{.01*s.r}"), matriks((x + dx) * s.r, (y + dy) * s.r, putar, k * m)), s.m)
        s.c.drawPath(a(.012, .040, 1.16), cat(T)); s.c.drawPath(a(0, 0, 1), cat(BIRU)); s.c.drawPath(ubah(s.oval(x - .012 * k, y - .012 * k, .016 * k, .034 * k), matriks()), cat(BIRU2))

    def rona(s, x, y, r=.11):
        """Rona pipi: lingkaran jingga pudar dengan tiga goresan miring."""
        s.c.drawPath(s.oval(x, y, r, r * .82), cat(RONA, .55))
        for i in (-1, 0, 1): s.garis(f"{x+i*r*.5+r*.22},{y-r*.5} {x+i*r*.5},{y} {x+i*r*.5-r*.22},{y+r*.5}", .016, "ab", "#c94a3e")

    def bayang_dahi(s, sampai=.10):
        """Bayang syok yang turun dari dahi. Campuran Darken membiarkan rambut dan garis tetap gelap."""
        a, b = s.m.mapXY(0, -s.r), s.m.mapXY(0, sampai * s.r); s.di_dalam(s.oval(0, 0, .985, .985))
        s.c.drawPaint(gradien((a.x(), a.y()), (b.x(), b.y()), [(0, NILA, 1), (.55, NILA, .82), (1, NILA, 0)], skia.BlendMode.kDarken)); s.c.restore()
        for i, x in enumerate((-.34, -.20, -.06, .08, .22, .36, .50)): t = -.50 + .10 * (i % 2); s.garis(f"{x},-.86 {x},{(t-.86)/2} {x},{t+.12*(1-abs(x))}", .017, "b", "#5b5796")

    def arsir(s, x, y, n=3, miring=.03, t=.10, jarak=.05):
        for i in range(n): s.garis(f"{x+i*jarak},{y} {x+i*jarak+miring*.6},{y+t*.5} {x+i*jarak+miring},{y+t}", .016)


KUMIS = "0.5120,0.3900! 0.5580,0.2300 0.4982,0.1050 0.4292,0.1050 0.3786,0.1450! 0.3418,0.0650 0.2452,0.0450 0.1854,0.1100! 0.1256,0.0400 0.0244,0.0550 -0.0262,0.1300! -0.0814,0.1000 -0.1550,0.1450 -0.2056,0.2350 -0.2470,0.3700 -0.2194,0.4900! -0.1550,0.4800 -0.1274,0.3700 -0.0630,0.3150! 0.0428,0.2750 0.1716,0.3100! 0.2912,0.2700 0.4016,0.2950 0.4614,0.3500"
# Serat: pangkal di tepi bawah, belok, ujung di dalam kumis.
SERAT = ['0.4706,0.3600 0.4798,0.2850 0.4614,0.2150', '0.3878,0.3000 0.3786,0.2350 0.3510,0.1800', '0.2820,0.2750 0.2710,0.2100 0.2498,0.1550', '0.1762,0.3100 0.1762,0.2300 0.1808,0.1650', '0.0750,0.2850 0.0888,0.2100 0.1118,0.1550', '-0.0216,0.3050 -0.0032,0.2400 0.0198,0.1800', '-0.1090,0.3600 -0.0952,0.2850 -0.0676,0.2200', '-0.1734,0.4750 -0.1780,0.3800 -0.1550,0.3000']
KILAP = ['0.5120,0.1900 0.4752,0.1450 0.4292,0.1400', '0.3096,0.1100 0.2636,0.0850 0.2176,0.1000', '0.0980,0.0800 0.0428,0.0850 0.0106,0.1200', '-0.1136,0.1500 -0.1550,0.1900 -0.1780,0.2400']


def kumis(m, dy=.05, k=.92, t=.74, dx=0.0):
    """Kumis tokoh, jika kostumnya memiliki warna kumis. `dy` menggeser ke bawah, `k` melebarkan, `t` meninggikan, `dx` menggeser ke kanan.

    Nilai awal menyisakan ruang di bawah mata. Mulut diturunkan dengan `m.bibir`."""
    if not m.warna_kumis: return
    m.berkumis = True
    G = lambda q: " ".join(f"{.16+dx+(x-.16)*k:.4f},{y*k*t+dy:.4f}{'!' if s else ''}" for x, y, s in titik(q))
    m.kumis(G(KUMIS), *m.warna_kumis, [G(q) for q in SERAT], [G(q) for q in KILAP])


def bicara(m, v=0):
    """Menjelaskan: satu alis naik, mulut membuka dan menutup."""
    m.malas(-.16, -.10, .15); m.malas(.60, -.10, .13, arah=-1); m.alis(-.18, -.34, .16, 10, .09, .026); m.alis(.60, -.28, .14, -4, .05, .024)
    b = (.44, .30)[v]
    with m.bibir(0.24): m.mulut(f".08,.16! .30,.20 .52,.15! .50,{b} .30,{b+.06} .10,{b}")


def girang(m, v=0):
    """Tertawa lepas: satu mata terpejam kuat, satu bulatan hitam, mulut miring sebesar sepertiga wajah."""
    m.pejam(-.16, -.05, .17, 1)
    m.bulat(.62, -.07, .125, .082, 6)
    m.garis(".78,-.055 .90,-.035", .018, "b")
    m.garis(".77,-.005 .88,.03", .018, "b")
    m.alis(.60, -.27, .15, 8, .11, .026)
    m.alis(-.17, -.29, .17, -6, .05, .024)
    d = .10 * v
    with m.bibir(0.12):
        m.mulut(f"-.06,.16! .16,.205 .48,.18 .84,.04! .87,.27 .77,{.60-d} .52,{.77-d} .24,{.70-d} .04,{.44-d*.5}", (f".20,{.75-d} .27,{.45-d*.6} .47,{.36-d*.5} .68,{.40-d*.6} .80,{.60-d} .60,.86 .30,.86", f".50,.9 .52,{.60-d} .64,{.47-d*.6} .84,{.52-d} .80,.9"), gelap=f"-.1,.1! .10,.1! .14,.45 .26,.8! -.1,.8!")
        m.garis("-.12,.10 -.075,.155 -.085,.215", .030)
        m.garis(".80,-.0 .855,.035 .905,.03", .030)


def gigil(m, v=0):
    """Menggigil: mata terpejam rapat, gigi bergemeletuk, napas beku."""
    m.pejam(-.16, -.05, .16, 1)
    m.pejam(.60, -.06, .14, -1)
    m.alis(-.18, -.29, .17, -18, .05, .028)
    m.alis(.62, -.30, .14, 18, .05, .028)
    d = .045 * v
    m.keringat(-.50, .12, .8)
    m.arsir(-.44, .34, 3, .05, .11, .06)
    with m.bibir(0.2):
        m.mulut(f"-.02,{.25+d}! .22,.20 .54,{.22-d}! .58,.33 .53,{.46-d}! .25,.43 .02,{.47+d}! -.05,.36", None, f"-.02,{.25+d}! .22,.20 .54,{.22-d}! .58,.33 .53,{.46-d}! .25,.43 .02,{.47+d}! -.05,.36", l=.036)
        m.garis(f"-.03,.35 .10,{.32+d} .20,{.36-d} .32,{.31+d} .43,{.355-d} .57,.33", .024, "")
        for x in (.09, .20, .31, .43): m.garis(f"{x},.21 {x+.005},.34 {x},.45", .018, "")


def melotot(m, v=0):
    """Bencana: mata putih miring, mulut menganga."""
    m.kosong(-.20, -.12, .15, .105, -28, kantung=1)
    m.kosong(.64, -.13, .13, .10, 28, kantung=1)
    m.alis(-.24, -.36, .14, -30, .02)
    m.alis(.68, -.36, .12, 30, .02)
    m.arsir(-.42, .52, 3, .05, .14, .06)
    m.arsir(.66, .50, 3, -.04, .14, .06)
    with m.bibir(0.14):
        m.mulut(".04,.06! .24,.02 .42,.06! .52,.40 .50,.76! .24,.80 -.06,.77! -.04,.38", ("-.10,.84 .0,.62 .22,.565 .44,.62 .56,.84 .2,.95", ".26,.95 .28,.60 .44,.60 .56,.9"), gelap="-.1,.0! .12,.0! .08,.4 .10,.9! -.1,.9!")


def ngeden(m, v=0):
    """Mengerahkan tenaga: alis menukik, gigi terkatup."""
    d = .03 * v
    m.pejam(-.14, -.04, .16, 1)
    m.malas(.58, -.06, .15, .09, -10, 1, 1)
    m.garis(".05,-.10 -.10,-.19 -.40,-.27", .042, "b")
    m.garis(".36,-.11 .52,-.20 .78,-.26", .042, "b")
    m.kerut(.16, -.16, -1)
    m.kerut(.27, -.16, 1)
    m.keringat(-.48, -.02, .9)
    m.keringat(.88, .18, .7)
    with m.bibir(0.18):
        q = f"-.02,{.27+d}! .25,.22 .60,.20! .64,.32 .58,.43! .28,.43 .02,{.47-d}!"
        m.mulut(q, None, q, l=.038)
        m.garis(".0,.36 .3,.33 .61,.32", .022, "")
        for x in (.13, .26, .39, .51): m.garis(f"{x},.23 {x+.005},.44", .018, "")


def gila(m, v=0):
    """Menyemprot dengan girang: mata melebar tidak sama, senyum lebar bergigi, lidah."""
    d = .07 * v
    m.kosong(-.18, -.09, .19, .145, -8, kantung=1)
    m.pupil(-.13, -.07, .05, .055)
    m.kosong(.60, -.10, .15, .115, 10, kantung=1)
    m.pupil(.60, -.08, .042, .046)
    m.garis(".02,-.20 -.14,-.33 -.42,-.36", .044, "b")
    m.garis(".40,-.20 .55,-.32 .80,-.33", .044, "b")
    m.kerut(.18, -.16, -1)
    m.kerut(.27, -.17, 1)
    with m.bibir(0.12):
        m.mulut(f"-.22,.16! .10,.25 .46,.23 .84,.06! .86,.36 .70,{.68-d} .40,{.80-d} .10,{.72-d} -.12,{.48-d*.5}", (f".10,{.86-d} .20,{.56-d} .42,{.50-d} .66,{.56-d} .74,{.72-d} .5,.95", f".44,.95 .46,{.62-d} .58,{.58-d} .8,{.68-d} .7,.95"), "-.24,.14! .10,.23 .46,.21 .86,.04! .84,.17 .46,.345 .10,.36 -.17,.27!", l=.042)
        for x in (-.02, .12, .27, .42, .56, .69): m.garis(f"{x},.20 {x+.008},.35", .016, "")
        m.garis("-.28,.10 -.22,.16 -.24,.23", .03)
        m.garis(".83,.01 .885,.06 .90,.11", .03)


def bisik(m, v=0):
    """Berbisik ke penonton: melirik, satu alis naik, mulut kecil muncul di bawah kumis."""
    m.malas(-.16, -.10, .17, .10, -3, -1, 2); m.malas(.56, -.05, .15, .08, 8, 1, 1); m.alis(-.18, -.36, .18, -6, .15, .032); m.alis(.56, -.20, .17, 10, -.02, .036); m.kerut(.17, -.13, -1)
    if v: m.mulut(".00,.38! .36,.38! .38,.56 .30,.66! .06,.67! -.04,.55", (".0,.72 .10,.56 .22,.54 .36,.62 .3,.76",), l=.034)
    else: m.mulut(".04,.40! .32,.40! .30,.50 .18,.52 .06,.50", l=.030)
    kumis(m, .05, .92); m.arsir(.44, .56, 3, -.03, .09, .05)


def murka(m, v=0):
    """Menuding ke kamera: mata putih, mulut menganga sampai dagu, lidah bergelombang."""
    d = .08 * v; m.kosong(-.20, -.13, .20, .115, 16, kantung=1); m.kosong(.60, -.13, .17, .11, -16, kantung=1); m.garis(".12,-.10 .02,-.22 -.20,-.32 -.50,-.42", .056, "b"); m.garis(".30,-.10 .40,-.22 .62,-.32 .88,-.41", .056, "b"); m.kerut(.17, -.22, -1); m.kerut(.27, -.22, 1)
    m.mulut(f"-.30,.30! .16,.24 .62,.28! .74,.52 .66,{.88-d}! .40,{.98-d} .02,{.98-d} -.26,{.90-d}! -.36,.58", gelap="-.4,.2! -.14,.2! -.18,.6 -.06,1! -.4,1!", gigi="-.32,.26! .64,.24! .62,.42 .40,.36 .16,.44 -.08,.37 -.30,.45", l=.046)
    y = lambda a, k: a + (.055 * k if v else 0); q = f".10,{.93-d}! .02,{y(.74,-1)} .12,{y(.60,1)} .28,{y(.62,-1)} .40,{y(.72,1)} .56,{y(.72,-1)} .74,{y(.60,1)} .92,{y(.58,-1)} 1.08,{y(.70,1)}! .98,{y(.76,1)} .88,{y(.74,-1)} .74,{y(.82,1)} .58,{y(.92,-1)}! .40,{.95-d}"
    k = m.j(q); m.tepi(k, .080); m.c.drawPath(k, cat(LIDAH)); m.di_dalam(k); m.c.drawPath(kurang(k, ubah(k, matriks(0, -.06 * m.r))), cat(LIDAH2)); m.c.drawPath(kurang(k, ubah(k, matriks(0, .035 * m.r))), cat(LIDAH3)); m.c.restore(); m.garis(f".14,{y(.80,1)} .28,{y(.74,-1)} .42,{y(.83,1)} .58,{y(.82,-1)} .76,{y(.70,1)}", .020, "ab", LIDAH2)
    kumis(m, .0, 1.12, .8)
    for x, y0, r in ((1.02, .36, .030), (1.18, .48, .020), (-.52, .52, .026), (-.62, .36, .018)): m.c.drawPath(m.oval(x, y0, r * 1.5, r), cat(T)); m.c.drawPath(m.oval(x, y0, r * .8, r * .45), cat("#ffffff"))


def melongo(m, v=0):
    """Rahang jatuh: mata bulat kosong, mulut panjang di bawah kumis."""
    m.kosong(-.20, -.12, .16, .135, -14, kantung=1); m.kosong(.62, -.13, .135, .12, 14, kantung=1); m.pupil(-.18, -.11, .026, .028); m.pupil(.60, -.12, .024, .026); m.alis(-.24, -.38, .15, -24, .05, .032); m.alis(.66, -.38, .13, 24, .05, .032)
    m.mulut(".0,.34! .36,.34! .44,.66 .40,.93! .18,.96 -.02,.94! -.08,.66", ("-.05,1. .02,.82 .18,.77 .34,.82 .44,1.", ".22,1. .24,.80 .36,.80 .5,1."), gelap="-.1,.3! .06,.3! .02,.6 .04,1! -.1,1!", l=.042); kumis(m, .03, .92); m.keringat(-.54, .10, .9)


def tumbang(m, v=0):
    m.silang(-.18, -.08, .14); m.silang(.60, -.09, .12); m.alis(-.20, -.32, .16, -14, .05, .03); m.alis(.62, -.32, .13, 14, .05, .03); m.mulut(".02,.38! .24,.36 .44,.38! .42,.52 .24,.56 .06,.52", l=.032)
    q = m.j(".20,.44! .40,.44! .42,.66 .32,.76 .20,.68"); m.tepi(q, .07); m.c.drawPath(q, cat(LIDAH)); m.garis(".305,.46 .31,.64", .02, "b", LIDAH2); kumis(m, .05, .9); m.arsir(-.50, .40, 4, .04, .13, .055)


# ---------- ekspresi satu gambar ----------
def datar(m, v=0):
    m.malas(-.12, -.05, .17, .10, 0, -1)
    m.malas(.56, -.06, .15, .09, 0, 1)
    with m.bibir(0.22):
        m.garis(".06,.26 .22,.245 .42,.255", .034)

def panik(m, v=0):
    m.kosong(-.14, -.06, .185, .12, -16)
    m.kosong(.60, -.08, .155, .112, 18)
    m.alis(-.16, -.33, .18, -24, .03)
    m.alis(.62, -.34, .15, 26, .03)
    m.keringat(-.54, .02, .95)
    m.keringat(.90, .22, .8)
    with m.bibir(0.22):
        m.gerigi(".0,.33 .11,.24 .18,.31 .30,.22 .38,.30 .49,.215 .58,.29 .68,.225")
        m.arsir(.27, .40, 3, -.035, .115, .06)

def kedip(m, v=0):
    m.malas(-.16, -.05, .16, .10, 0, -1, 1)
    m.alis(-.17, -.29, .17, -8, .13)
    m.pejam(.58, -.05, .15, -1)
    with m.bibir(0.18):
        m.mulut(".02,.24! .22,.31 .44,.26 .62,.12! .60,.34 .44,.46 .22,.44", (".22,.50 .30,.37 .48,.33 .62,.40 .5,.56",))
        m.garis(".585,.085 .64,.11 .68,.095", .026)

def mohon(m, v=0):
    m.binar(-.20, -.06, .20)
    m.binar(.60, -.07, .175)
    m.alis(-.20, -.40, .15, -22, .05)
    m.alis(.62, -.40, .13, 22, .05)
    m.keringat(-.42, .24, .7)
    with m.bibir(0.2):
        m.garis(".12,.30 .19,.255 .25,.295 .31,.255 .38,.30", .032)

def licik(m, v=0):
    m.malas(-.16, -.06, .17, .085, 14, -1, 1)
    m.malas(.58, -.06, .15, .08, -14, 1, 1)
    m.garis(".04,-.10 -.10,-.17 -.40,-.27", .040, "b")
    m.garis(".40,-.10 .54,-.17 .78,-.25", .040, "b")
    with m.bibir(0.18):
        m.garis("-.04,.26 .22,.345 .50,.27 .70,.10", .036, "a")
        m.garis(".66,.065 .715,.095 .755,.075", .026)
        m.garis(".18,.42 .28,.435 .38,.415", .018)

def jijik(m, v=0):
    m.malas(-.16, -.06, .17, .07, 10, -1, 2)
    m.garis(".40,-.07 .56,-.045 .74,-.10", .05)
    m.alis(-.18, -.25, .19, 12, -.02, .034)
    m.alis(.58, -.27, .15, -4, .12)
    m.kerut(.17, -.10, -1)
    m.kerut(.28, -.10, 1)
    with m.bibir(0.2):
        m.mulut(".02,.36! .20,.225 .42,.215 .62,.33! .44,.325 .20,.335", l=.034)
        m.arsir(.18, .44, 3, -.03, .09, .06)

def lega(m, v=0):
    m.senang(-.16, -.05, .17)
    m.senang(.58, -.06, .15)
    m.alis(-.17, -.29, .15, -6, .09, .024)
    m.alis(.59, -.29, .13, 6, .09, .024)
    with m.bibir(0.24):
        m.garis(".08,.21 .22,.275 .38,.215", .036)


def senyum(m, v=0):
    """Senyum kecil dari samping. Ujung mulut dan kelopak berbeda tinggi."""
    m.bulat(-.36, .075, .122, .05, -11)
    m.bulat(.66, -.055, .103, .047, 7)
    m.garis("-.42,.17 -.33,.15 -.24,.11", .019)
    m.garis(".54,-.008 .61,.02 .71,.02", .017)
    m.garis("-.51,.16 -.56,.17 -.59,.19", .011)
    m.garis("-.51,.18 -.55,.21 -.57,.24", .012)
    m.garis(".75,-.03 .81,-.05 .84,-.045", .012)
    m.garis(".75,.00 .81,.005 .84,.017", .013)
    m.garis("-.11,-.28 -.02,-.31 .13,-.325", .012)
    m.garis("-.16,-.21 -.03,-.25 .15,-.27", .015)
    if m.warna_kumis:
        kumis(m, .05, .92)
        m.garis("-.12,.44 .04,.51 .31,.50 .49,.42", .030)
    else:
        m.garis("-.19,.23 -.10,.28 .09,.28 .31,.22 .49,.13 .48,.09", .034, "")
        m.garis("-.26,.25 -.24,.28 -.22,.33", .026, "b")
        m.garis(".56,.11 .57,.14 .56,.19", .021, "b")


# ---------- reaksi yang letaknya mendekati tepi kepala atau disertai warna ----------
def syok(m, v=0):
    """Melihat bencana: bayang ungu turun dari dahi, mata kosong, mulut bergerigi menganga."""
    d = .05 * v; m.bayang_dahi(); m.kosong(-.26, -.08, .17, .155, -10, kantung=2); m.kosong(.62, -.12, .14, .135, 12, kantung=2)
    m.alis_resah(-.30, -.37, .16, -16, .028); m.alis_resah(.66, -.39, .13, 14, .026)
    with m.bibir(.10):
        m.mulut(f".04,.24! .20,.20 .34,.25 .48,.20! .58,.42 .56,{.70+d}! .40,{.66+d} .24,{.73+d} .02,{.69+d}! -.06,.46", (f"-.02,{.76+d} .12,{.58+d} .30,{.54+d} .48,{.60+d} .60,{.8+d}",), gelap="-.1,.2! .10,.2! .05,.45 .12,.8! -.1,.8!", l=.036)
    m.keringat(-.60, .14, .85)


def haru(m, v=0):
    """Terharu: alis bergelombang, mata sayu, pipi merona, bibir menahan tangis."""
    m.rona(-.44, .16, .115); m.rona(.74, .14, .10); m.sipit(-.24, -.04, .15, .105, -8, .3); m.sipit(.60, -.06, .13, .095, 8, -.3)
    m.alis_resah(-.26, -.30, .18, -18); m.alis_resah(.62, -.31, .15, 18)
    with m.bibir(.20):
        q = f".00,.25! .16,.20 .30,.24 .44,.20! .47,{.31+.02*v} .30,.33 .16,.29 .01,.35!"; m.mulut(q, None, q, l=.030); m.garis(".16,.215 .165,.285", .015, ""); m.garis(".31,.245 .31,.32", .015, "")


def cibir(m, v=0):
    """Meremehkan: satu alis naik, tatapan turun, satu sudut bibir tertarik."""
    m.malas(-.14, -.07, .17, .085, 6, -1, 2); m.malas(.62, -.09, .14, .075, -4, 1, 1); m.garis("-.40,-.22 -.16,-.21 .03,-.15", .036); m.alis(.64, -.38, .16, 8, .13, .032)
    with m.bibir(.20): m.garis(".02,.33 .20,.34 .42,.29 .60,.15", .036, "a"); m.garis(".57,.10 .64,.14 .66,.21", .026); m.garis(".66,.06 .73,.12 .74,.20", .015); m.garis(".18,.43 .28,.44 .36,.42", .016)


def cemas(m, v=0):
    """Menunggu kabar buruk: pupil kecil, bibir bergelombang, keringat."""
    d = .02 * (1 if v else -1); m.kosong(-.22, -.07, .165, .14, -6, kantung=2); m.kosong(.60, -.09, .14, .125, 6, kantung=2)
    for x, y in ((-.17, -.05), (.62, -.07)): m.pupil(x + d, y, .040, .044)
    m.alis_resah(-.24, -.33, .17, -20); m.alis_resah(.62, -.35, .14, 20)
    with m.bibir(.20): m.garis(f".00,.30 .09,{.25+d} .18,{.31-d} .28,{.25+d} .37,{.31-d} .47,.27", .032, "")
    m.keringat(-.56, .02, .9); m.keringat(.90, .10, .7); m.arsir(-.46, .30, 3, .04, .09, .055)


def tunduk(m, v=0):
    """Menunduk sambil tersenyum: wajah turun ke dekat dagu dan mata terpejam ke bawah."""
    for x, y, l in ((-.20, .20, .16), (.56, .17, .14)): m.garis(f"{x-l},{y-.04} {x},{y+.05} {x+l},{y-.04}", .044); m.garis(f"{x-l*.5},{y+.10} {x},{y+.125} {x+l*.5},{y+.10}", .014)
    m.alis(-.20, .00, .15, -8, .06, .024); m.alis(.56, -.03, .13, 8, .06, .024)
    with m.bibir(.14): m.garis(".02,.46 .17,.535 .36,.52 .48,.43", .036); m.garis(".45,.40 .50,.42 .53,.46", .02)
    kumis(m, .27, .80, .60)


def angkuh(m, v=0):
    """Mendongak: wajah naik ke dahi, kelopak tertutup, bibir terangkat. Dagu menjadi bidang kosong."""
    for x, y, l in ((-.10, -.34, .16), (.60, -.38, .13)): m.garis(f"{x-l},{y} {x},{y+.055} {x+l},{y-.01}", .046); m.garis(f"{x+l*.8},{y+.02} {x+l*1.25},{y+.05}", .02, "b")
    m.alis(-.12, -.57, .17, -4, .12, .030); m.alis(.60, -.60, .14, 6, .12, .030)
    with m.bibir(.16): m.garis(".14,-.06 .28,-.10 .42,-.05", .036); m.garis(".20,.03 .29,.045 .37,.03", .016)
    kumis(m, -.24, .80, .60)


def curiga(m, v=0):
    """Melirik jauh ke samping: wajah merapat ke tepi kepala, satu kelopak lebih sempit."""
    m.sipit(.02, -.08, .16, .11, 4, 1); m.sipit(.70, -.12, .11, .075, -4, 1); m.garis("-.20,-.27 .02,-.24 .20,-.17", .038, "a"); m.garis(".50,-.22 .66,-.30 .84,-.30", .034, "b"); m.kerut(.34, -.17, -1)
    with m.bibir(.20): m.garis(".30,.27 .44,.24 .58,.27 .66,.24", .032); m.garis(".40,.36 .47,.37 .53,.355", .015)
    kumis(m, .05, .84, dx=.26)


def pasrah(m, v=0):
    """Menyerah: kelopak berat, tatapan kosong ke depan, embusan napas kecil."""
    m.sipit(-.18, -.02, .165, .10, -9, 0); m.sipit(.60, -.04, .14, .09, 9, 0); m.alis(-.20, -.24, .16, -17, .02, .028); m.alis(.62, -.26, .13, 17, .02, .028)
    with m.bibir(.22): m.garis(".04,.32 .20,.265 .40,.31", .034)
    m.arsir(-.40, .22, 3, .03, .08, .05)
    if v:
        with m.bibir(.22): q = m.j(".50,.38 .62,.33 .72,.38 .82,.44 .72,.50 .60,.47"); m.tepi(q, .05); m.c.drawPath(q, cat("#eef3f7"))


EKSPRESI = {"senyum": "menahan senang", "datar": "keadaan biasa, bosan", "bicara": "menjelaskan", "bisik": "curiga, menyindir", "murka": "menuding, melarang", "panik": "ketahuan, gugup", "melotot": "bencana, terkejut", "melongo": "tidak percaya, rahang jatuh", "girang": "tertawa lepas", "gila": "terlalu bersemangat",
            "ngeden": "mengerahkan tenaga", "gigil": "kedinginan, takut", "kedip": "bercanda ke penonton", "mohon": "meminta, terharu", "licik": "punya rencana", "jijik": "bau, tidak suka", "lega": "berhasil, damai", "tumbang": "kalah, habis tenaga",
            "syok": "melihat bencana", "haru": "terharu, malu", "cibir": "meremehkan", "cemas": "menunggu kabar buruk", "tunduk": "malu, bersyukur", "angkuh": "sombong, mendongak", "curiga": "melirik ke samping", "pasrah": "menyerah"}


def cari(nama):
    """Fungsi ekspresi menurut nama. Ekspresi di gambar/wajah_baru.py didahulukan."""
    e = lokasi.episode("wajah_baru")
    if e and hasattr(e, nama): return getattr(e, nama)
    if nama not in EKSPRESI: sys.exit(f"Ekspresi tidak dikenal: {nama}. Pilihan: {', '.join(EKSPRESI)}")
    return globals()[nama]


def lukis(nama, m, v=0):
    """Ekspresi `nama` pada kepala `m`. Kumis ditambahkan jika ekspresinya belum mengatur letaknya sendiri."""
    cari(nama)(m, v)
    if not m.berkumis: kumis(m)


def siluet(x, y, r):
    """Proyeksi depan dari koordinat lokal yang dipakai tokoh Blender."""
    titik_tepi = []
    for i in range(96):
        a = i * math.pi / 48
        u, _, z = bentuk_kepala(math.sin(a), 0, math.cos(a))
        titik_tepi.append((x - r * u, y - r * z))
    return jalur(titik_tepi)


def lembar():
    """Setiap ekspresi tanpa kumis (atas) dan berkumis (bawah)."""
    from kain import tulis
    kolom, w, h, r = 6, 428, 432, 150
    baris = 2 * math.ceil(len(EKSPRESI) / kolom)
    sf = skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(w * kolom, h * baris))
    c = sf.getCanvas()
    c.clear(warna("#efdfc5"))
    for i, nama in enumerate(EKSPRESI):
        for b, wk in enumerate((None, ("#51352b", "#a56c4a"))):
            x = (i % kolom + .5) * w
            y = (i // kolom * 2 + b) * h + 197
            q = siluet(x, y, r)
            c.drawPath(ubah(q, matriks(2, 3)), cat(T, garis=21))
            c.drawPath(q, cat("#fffefd"))
            c.save()
            c.clipPath(q, skia.ClipOp.kIntersect, True)
            c.drawPath(kurang(q, ubah(q, matriks(-10, -34))), cat(UNGU))
            c.drawPath(kurang(q, ubah(q, matriks(-3, -7))), cat("#f6e3db", .62))
            c.restore()
            lukis(nama, Muka(c, x, y, r, 4, warna_kumis=wk))
            tulis(c, nama, x, y + 203, 31, "#38231d")
    sf.makeImageSnapshot().save(f"{lokasi.GAMBAR}/ekspresi.png", skia.kPNG)


if __name__ == "__main__":
    lembar()
