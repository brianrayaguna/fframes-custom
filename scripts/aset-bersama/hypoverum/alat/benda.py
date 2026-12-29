"""Benda dan latar jauh. benda.py [nama ...] menulis ke film/. Tanpa nama, dikerjakan `BENDA` pada daftar.py."""
import math
import numpy as np, skia
import lokasi
from alam import *
from kain import tulis
from ruang import T, isi, serat
W1, W2 = "#fff6d8", "#1a100b"


def pita_nama(nama, isi, w, dasar, tinta_="#5a1f18"):
    k = Kertas(nama, w + 420, 420); c = k.c; m = (w + 420) / 2
    for s in (-1, 1): q = segi((m + s * w * .40, 150), (m + s * (w * .5 + 170), 150), (m + s * (w * .5 + 95), 240), (m + s * (w * .5 + 170), 330), (m + s * w * .40, 330)); c.drawPath(q, cat(W2, 1, garis=34)); c.drawPath(q, cat(kali(dasar, (.66, .52, .56))))
    q = jalur([(m - w / 2, 90, True), (m, 66), (m + w / 2, 90, True), (m + w / 2, 286, True), (m, 262), (m - w / 2, 286, True)]); c.drawPath(ubah(q, matriks(-12, 16)), cat(W2)); c.drawPath(q, cat(W2, 1, garis=38)); c.drawPath(q, cat(dasar))
    with klip(c, q): c.drawPath(kurang(q, ubah(q, matriks(0, -40))), cat(kali(dasar, (.80, .68, .66)))); c.drawPath(kurang(q, ubah(q, matriks(0, 13))), cat("#ffffff", .85))
    tulis(c, isi, m, 176, 158, W1, luar=34); tulis(c, isi, m, 176, 158, W1); k.simpan()


def efek():
    g = np.random.default_rng(2); w, h = 2900, 1700; k = Kertas("amarah", w, h); c = k.c; c.drawRect(skia.Rect(0, 0, w, h), pancar((w / 2, h * .46), 1700, [(0, "#ffb04a", 1), (.35, "#ee5a34", 1), (.75, "#8e1f3c", 1), (1, "#3c0f34", 1)]))
    for i in range(150): a = 2 * math.pi * i / 150 + A(g, -.03, .03); d, r0 = A(g, .004, .021), A(g, 520, 980); c.drawPath(segi((w / 2 + math.cos(a) * r0, h * .46 + math.sin(a) * r0 * .7), (w / 2 + math.cos(a - d) * 2400, h * .46 + math.sin(a - d) * 2400), (w / 2 + math.cos(a + d) * 2400, h * .46 + math.sin(a + d) * 2400)), cat(("#1c0714", "#ffd77a", "#4a1030")[i % 3], A(g, .5, .95)))
    for x in range(0, w, 34):
        for y in range(0, h, 34): e = math.hypot(x - w / 2, y - h * .46); r = max(0, min(13, (e - 700) / 60)); c.drawCircle(x + (y // 34 % 2) * 17, y, r, cat("#2a0820", .35)) if r > 1 else None
    k.simpan(True)
    for v in range(4):  # kepulan debu benturan, makin melebar
        k = Kertas(f"debu{v}", 1800, 700); c = k.c; u = v / 3; L = [(900 + (i / 10 - 1) * (380 + 430 * u) + A(g, -20, 20), 560 - (1 - abs(i / 10 - 1)) * 60 - A(g, 0, 60 + 100 * u), A(g, 60, 120) * (1.1 - .55 * u) * (.6 + .5 * abs(i / 10 - 1))) for i in range(21)]
        for x, y, r in L: c.drawPath(lingkar(x, y, r), cat("#0c0a18", 1, garis=26))
        for x, y, r in L: q = lingkar(x, y, r); c.drawPath(q, cat("#8d9cc4")); c.drawPath(ubah(q, matriks(x * .08 + 6, y * .08 - 6, 0, .92)), cat("#dfe9fa"))
        k.simpan()
    k = Kertas("bintang_pukul", 1300, 1300); c = k.c
    for r1, r2, w_ in ((640, 370, W2), (590, 340, "#fff6d8"), (520, 300, "#ffc93c"), (400, 230, "#f3732b"), (270, 150, "#fff6d8")): c.drawPath(segi(*[(650 + math.cos(i * math.pi / 13) * (r1 if i % 2 == 0 else r2) * (1 + .10 * math.sin(i * 2.7)), 650 + math.sin(i * math.pi / 13) * (r1 if i % 2 == 0 else r2) * (1 + .10 * math.sin(i * 2.7))) for i in range(26)]), cat(w_))
    k.simpan()


def lentera():
    k = Kertas("lentera", 760, 2000); c = k.c; T = "#0c0a18"; g = np.random.default_rng(1); q = jalur("330,1960! 340,900 350,170! 426,170! 430,900 438,1960!"); c.drawPath(q, cat(T, 1, garis=36)); _papan(c, q, "#5d5678", g, 9); c.drawPath(goresan([(380, 230), (480, 190), (590, 240)], 50, ""), cat(T)); c.drawPath(goresan([(380, 230), (480, 190), (590, 240)], 22, ""), cat("#8b93b4")); c.drawPath(goresan([(590, 240), (590, 320)], 18, ""), cat(T))
    for q, w in ((jalur("480,440! 590,330 700,440!"), "#b8683a"), (kotak(486, 440, 208, 250, 34), "#ffd76a"), (kotak(470, 690, 240, 70, 18), "#b8683a")): c.drawPath(q, cat(T, 1, garis=34)); c.drawPath(q, cat(w)); c.drawPath(kurang(q, ubah(q, matriks(-10, 12))), cat("#fff3c0"))
    c.drawPath(jalur("590,470! 640,580 620,660 590,676 556,656 546,590"), cat("#ff8a2c")); c.drawPath(jalur("592,540! 616,610 604,662 590,668 572,650 572,610"), cat("#fffbe0"))
    for x in (530, 650): c.drawPath(goresan([(x, 446), (x, 690)], 13, ""), cat(T))
    k.simpan()


def bukit(nama, malam):
    """Cakrawala: tiga lapis bukit dan kabut. Garis tanah di y = 560."""
    w = 5200; k = Kertas(nama, w, 640); c = k.c; g = np.random.default_rng(5); N = ("#6f9cc0", "#4f7ba6", "#355c88", "#1c3558") if malam else ("#b9cf8c", "#93bb62", "#6da04a", "#2f5a2c")
    for i, (y, t) in enumerate(((330, 130), (410, 90), (490, 60))):
        p = [(x, y - t * (.5 + .5 * math.sin(x / (430 - i * 70) + i * 2.1)) - t * .4 * math.sin(x / 170 + i)) for x in range(-100, w + 200, 130)]; q = jalur([(-100, 700, True), *p, (w + 100, 700, True)]); c.drawPath(q, cat(N[i])); c.drawPath(kurang(q, ubah(q, matriks(-6, 10 + i * 3))), cat("#e9fbff" if malam else "#fff8c0", .75))
        for _ in range(90): x = A(g, 0, w); yy = y + A(g, 0, 120); c.drawPath(goresan([(x, yy), (x + A(g, 60, 260), yy + A(g, -8, 8))], A(g, 5, 16)), cat(N[min(i + 1, 3)], .35))
    c.drawRect(skia.Rect(0, 300, w, 640), gradien((0, 470), (0, 600), [(0, "#cfe9ee" if malam else "#fff3b0", 0), (.7, "#cfe9ee" if malam else "#fff3b0", .55), (1, "#8fb6c4" if malam else "#d9d978", 0)])); k.simpan()


def kecil():
    """Salinan pohon berukuran kecil untuk barisan jauh, diberi kabut supaya mundur."""
    import daftar

    for n, w in (("hijau", "#5f93b4"), ("rimbun", "#e9e08a")):
        if f"pohon_{n}" not in getattr(daftar, "ALAM", ()):
            continue
        im = skia.Image.open(f"{lokasi.FILM}/pohon_{n}.png"); s = skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(700, 717)); c = s.getCanvas(); c.drawImageRect(im, skia.Rect(0, 0, 700, 717), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); c.drawRect(skia.Rect(0, 0, 700, 717), cat(w, .30, skia.BlendMode.kSrcATop)); s.makeImageSnapshot().save(f"{lokasi.FILM}/pohon_{n}_k.png", skia.kPNG)


# ---------- perabot dan benda kecil ----------
def meja():
    """Meja kerja 1,3 T x 0,42 T dilihat dari depan. Permukaannya terlihat sedikit, jadi benda bisa berdiri di atasnya."""
    k = Kertas("meja", 2000, 760); c = k.c; g = np.random.default_rng(4); W, W3 = "#6b4335", "#a56c4b"
    q = kotak(120, 170, 1760, 540); isi(c, q, W, 17, W3, "#472c2a")
    for x in (170, 1330):
        for y, h in ((210, 140), (370, 140), (530, 150)): q = kotak(x, y, 500, h, 6); isi(c, q, campur(W, W3, .22), 9, W3, "#54352e"); serat(c, q, x, y, 500, h, "#472c2a", g, 5); isi(c, kotak(x + 200, y + h / 2 - 14, 100, 26, 12), "#d9a94b", 8, "#ffe59c")
    q = kotak(690, 210, 620, 500); isi(c, q, "#2a1a1e", 9)
    q = segi((130, 40), (1870, 40), (1980, 170), (20, 170)); isi(c, q, "#8a5a42", 17); serat(c, q, 20, 40, 1960, 130, "#5c3a30", g, 14); isi(c, kotak(20, 150, 1960, 46, 8), "#a56c4b", 13, "#e3aa78"); k.simpan()


def kursi():
    """Kursi bersandaran tinggi 0,95 T. Letakkan di belakang tokoh yang duduk."""
    k = Kertas("kursi", 1000, 1250); c = k.c
    for s in (0, 1): q = jalur([(60 + s * 880, 640), (60 + s * 880 + (90 - 180 * s), 610), (150 + s * 700, 760), (150 + s * 700, 1000, True), (60 + s * 880, 1000, True)]); isi(c, q, "#39485f", 15, "#7389a5")
    q = jalur("150,1160! 140,300 200,90 500,50 800,90 860,300 850,1160!"); isi(c, q, "#2f3d55", 19, "#7389a5", "#1c2438")
    q = jalur("230,1100! 220,340 270,180 500,150 730,180 780,340 770,1100!"); isi(c, q, "#3f506c", 9, "#7389a5")
    for x, y in ((370, 380), (630, 380), (500, 560), (370, 740), (630, 740)):
        for a in (.6, 2.5, 3.8, 5.6): c.drawPath(goresan([(x, y), (x + math.cos(a) * 74, y + math.sin(a) * 58)], 12, "b"), cat("#1c2438"))
        c.drawPath(lingkar(x, y, 18), cat(T)); c.drawPath(lingkar(x - 3, y - 4, 9), cat("#a9bdd3"))
    k.simpan()


def buku():
    """Buku tebal yang rebah, tiga perempat dari atas."""
    k = Kertas("buku", 900, 620); c = k.c; h = segi((90, 330), (560, 120), (820, 280), (350, 510)); b = segi((90, 330), (350, 510), (350, 590), (90, 410)); d = segi((350, 510), (820, 280), (820, 360), (350, 590))
    c.drawPath(gabung(h, b, d), cat(T, 1, garis=38)); c.drawPath(b, cat("#efe2bf")); c.drawPath(d, cat("#6d2529"))
    for i in range(1, 6): c.drawPath(goresan([(90, 330 + i * 14), (350, 510 + i * 14)], 5, ""), cat("#8d7a5b"))
    c.drawPath(h, cat("#a13b3a")); c.drawPath(kurang(h, ubah(h, matriks(-10, 12))), cat("#d9695c")); c.drawPath(segi((250, 330), (550, 196), (670, 270), (365, 410)), cat("#e2b45a", 1, garis=9)); c.drawPath(goresan([(90, 330), (350, 510, True), (820, 280)], 13, ""), cat(T)); c.drawPath(segi((640, 368), (700, 340), (700, 418), (640, 446)), cat("#d9a94b")); k.simpan()


def surat():
    """Amplop dengan segel lilin dan tepi kertas yang menyembul."""
    k = Kertas("surat", 820, 600); c = k.c; c.translate(410, 300); c.rotate(-9); q = kotak(-300, -190, 600, 380, 8); p = kotak(-250, -235, 500, 200, 4); isi(c, p, "#ffffff", 14)
    for i in range(3): c.drawPath(goresan([(-210, -214 + i * 13), (150 - i * 60, -214 + i * 13)], 5, ""), cat("#8b8290"))
    isi(c, q, "#efe0bd", 16, "#fffaf0", "#c3a985"); c.drawPath(goresan([(-300, 190), (-40, 0), (40, 0), (300, 190)], 9, ""), cat("#7a5e4c")); f = segi((-300, -186), (300, -186), (0, 60)); isi(c, f, "#f7ebcd", 9, None, "#d9c39c"); isi(c, jalur([(math.cos(a) * 52 * (1 + .1 * (i % 2)), 50 + math.sin(a) * 50 * (1 + .1 * (i % 2))) for i, a in enumerate(np.linspace(0, 6.28, 13)[:-1])]), "#a52f33", 10, "#e2705f"); c.drawPath(lingkar(0, 50, 26), cat("#6f1c25", 1, garis=7)); k.simpan()


def gulungan():
    """Peta setengah terbuka: dua ujungnya masih menggulung."""
    k = Kertas("gulungan", 1300, 800); c = k.c; q = segi((130, 130), (1170, 90), (1200, 650), (110, 700)); isi(c, q, "#dcc08a", 17, "#fbe8b8", "#a88557")
    with klip(c, q):
        p = jalur("230,320 380,210 560,250 640,360 540,470 330,480"); r = jalur("760,300 900,200 1080,250 1090,420 940,520 800,460")
        for z, w in ((p, "#94a268"), (r, "#b9764c")): c.drawPath(z, cat("#5a3b30", 1, garis=12)); c.drawPath(z, cat(w))
        for i in range(9): x = 420 + i * 58; c.drawPath(goresan([(x, 560 - 70 * math.sin(i / 3)), (x + 32, 560 - 70 * math.sin((i + .5) / 3))], 13, ""), cat("#9d2f2a"))
        c.drawPath(goresan([(930, 300), (1000, 390)], 20, ""), cat("#9d2f2a")); c.drawPath(goresan([(1000, 300), (930, 390)], 20, ""), cat("#9d2f2a"))
    for x, a in ((110, 2), (1185, -2)): c.save(); c.translate(x, 400); c.rotate(a); q = kotak(-56, -350, 112, 700, 50); isi(c, q, "#c9a86e", 17, "#fbe8b8", "#8d6a45"); c.drawPath(goresan([(10, -290), (18, 0), (8, 290)], 10), cat("#8d6a45")); c.restore()
    k.simpan()


def globe():
    k = Kertas("globe", 800, 1080); c = k.c; isi(c, jalur("210,1030! 230,950 360,920 370,850! 430,850! 440,920 570,950 590,1030!"), "#7a4b35", 17, "#c98d5c"); c.drawPath(goresan([(610, 110), (740, 330), (700, 620), (520, 810), (400, 860)], 62, ""), cat(T)); c.drawPath(goresan([(610, 110), (740, 330), (700, 620), (520, 810), (400, 860)], 32, ""), cat("#d9a94b")); q = lingkar(380, 460, 300); isi(c, q, "#5f93a4", 18, None, "#33566f")
    with klip(c, q):
        for p, w in (("180,250 330,200 420,290 360,410 420,520 330,640 250,520 190,400", "#a3ad66"), ("500,280 650,260 700,420 610,560 520,480 470,380", "#c08a52")): z = jalur(p); c.drawPath(z, cat(T, 1, garis=14)); c.drawPath(z, cat(w)); c.drawPath(kurang(z, ubah(z, matriks(-12, 12))), cat("#eedc9a"))
        for r in (110, 215): c.drawPath(lingkar(380, 460, r, 300), cat(T, .3, garis=6))
        c.drawPath(kurang(q, ubah(q, matriks(-20, 24))), cat("#d9f0ee", .85)); c.drawPath(kurang(q, ubah(q, matriks(70, -70))), cat("#1d2740", .42))
    k.simpan()


def papan_nama(nama, isi_, w=900):
    """Papan kuningan di meja. Daftarkan tulisan episode di benda_baru.py: `(papan_nama, "papan_manajer", "MANAJER")`."""
    h = skia.Font(skia.Typeface.MakeFromFile(lokasi.HURUF), 130); w = max(w, int(h.measureText(isi_)) + 220); k = Kertas(nama, w + 80, 330); c = k.c; q = segi((90, 40), (w - 10, 40), (w + 40, 290), (40, 290)); isi(c, q, "#c9973f", 17, "#ffe39a", "#8a5c2c"); c.drawPath(ubah(q, matriks((w + 80) * .04, 14, 0, .92, .90)), cat("#6b421f", 1, garis=9)); tulis(c, isi_, (w + 80) / 2, 172, 130, "#3a2015"); k.simpan()


def api():
    """Empat gambar api. Ganti setiap 5 sampai 7 frame pada 60 fps."""
    for v in range(4):
        k = Kertas(f"api{v}", 900, 1100); c = k.c; g = np.random.default_rng(40 + v)
        for s, w, a in ((1, "#c9402b", 0), (.76, "#f07a2c", 1), (.52, "#ffc044", 2), (.28, "#fff1b0", 3)):
            u = lambda z: z * s + A(g, -22, 22) * s; x = lambda z: 450 + u(z); y = lambda z: 1040 - (1040 - z) * s * (1 - .02 * a) + A(g, -20, 20) * s
            q = jalur([(x(-300), 1040), (x(-370), y(780)), (x(-250), y(560)), (x(-265), y(330), 1), (x(-120), y(520)), (x(-40), y(260)), (x(20 + 50 * math.sin(v * 1.7)), y(50), 1), (x(110), y(330)), (x(150), y(520)), (x(260), y(400), 1), (x(330), y(640)), (x(340), y(850)), (x(260), 1040), (450, 1060)])
            if not a: c.drawPath(q, cat("#3a0f14", 1, garis=36))
            c.drawPath(q, cat(w))
        for _ in range(6): px, py = A(g, 110, 790), A(g, 40, 420); isi(c, jalur([(px, py - 24, 1), (px + 13, py), (px, py + 16), (px - 13, py)]), "#ffb03c", 5)
        k.simpan()


def asap():
    """Empat gumpalan asap dengan siluet berbeda, untuk kebakaran dan peralihan `asap`."""
    for v in range(4):
        k = Kertas(f"asap{v}", 1400, 1400); c = k.c; g = np.random.default_rng(60 + v); L = [(700 + math.cos(a) * 350 * A(g, .8, 1.1), 700 + math.sin(a) * 330 * A(g, .8, 1.1), A(g, 185, 270)) for a in np.linspace(0, 6.28, 9)[:-1] + v] + [(700, 700, 380)]
        for x, y, r in L: c.drawPath(lingkar(x, y, r), cat("#1c1a26", 1, garis=36))
        for x, y, r in L: c.drawPath(lingkar(x, y, r), cat("#6f6b7c"))
        for i, (x, y, r) in enumerate(sorted(L, key=lambda q: q[1])):
            q = lingkar(x, y, r * .96)
            with klip(c, q): c.drawPath(kurang(q, ubah(q, matriks(-r * .20, r * .24))), cat(("#a9a5b2", "#bcb7c0")[i % 2]))
            c.drawPath(goresan([(x - r * .6, y + r * .3), (x - r * .2, y + r * .62), (x + r * .35, y + r * .55)], 17), cat("#3b3848", .9))
        k.simpan()


def mata_goyang():
    """Bidang putih, pupil, dan kelopak terpisah. Pakai dengan ekspresi `nama:tanpa_mata`. Jari-jari mata 200 px."""
    k = Kertas("mata_putih", 480, 480); c = k.c; q = lingkar(240, 240, 200, 194); c.drawPath(q, cat(T, 1, garis=44)); c.drawPath(ubah(q, matriks(3, 5)), cat(T, 1, garis=44)); c.drawPath(q, cat("#ffffff")); c.drawPath(kurang(q, ubah(q, matriks(-8, -26))), cat("#cdbcbd")); k.simpan()
    k = Kertas("mata_pupil", 260, 260); c = k.c; c.drawPath(lingkar(130, 130, 110), cat(T)); c.drawPath(lingkar(96, 88, 32), cat("#ffffff")); c.drawPath(lingkar(166, 172, 14), cat("#ffffff", .75)); k.simpan()
    k = Kertas("mata_pejam", 480, 200); c = k.c; c.drawPath(goresan([(24, 70), (240, 128), (456, 70)], 48), cat(T))
    k.simpan()


KERJA = {
    "efek": (efek,),
    "lentera": (lentera,),
    "bukit_malam": (bukit, "bukit_malam", True),
    "bukit_siang": (bukit, "bukit_siang", False),
    "pohon_jauh": (kecil,),
    "meja": (meja,), "kursi": (kursi,), "buku": (buku,), "surat": (surat,), "gulungan": (gulungan,), "globe": (globe,),
    "papan_nama": (papan_nama, "papan_nama", "KEPALA"), "api": (api,), "asap": (asap,), "mata_goyang": (mata_goyang,),
}

if __name__ == "__main__":
    tambahan = lokasi.episode("benda_baru")
    if tambahan:
        KERJA.update(tambahan.KERJA)
    lokasi.gambar(KERJA, "Benda")
