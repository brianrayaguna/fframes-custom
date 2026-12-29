"""Benda dan latar jauh. benda.py [nama ...] menulis ke film/. Tanpa nama, dikerjakan `BENDA` pada daftar.py."""
import math
import numpy as np, skia
import lokasi
from alam import *
from kain import tulis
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


KERJA = {
    "efek": (efek,),
    "lentera": (lentera,),
    "bukit_malam": (bukit, "bukit_malam", True),
    "bukit_siang": (bukit, "bukit_siang", False),
    "pohon_jauh": (kecil,),
}

if __name__ == "__main__":
    tambahan = lokasi.episode("benda_baru")
    if tambahan:
        KERJA.update(tambahan.KERJA)
    lokasi.gambar(KERJA, "Benda")
