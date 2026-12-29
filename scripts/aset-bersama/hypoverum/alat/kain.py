"""Tekstur pakaian. kain.py [nama ...] menulis ke gambar/kain.

Digambar datar, lalu Blender membungkusnya ke bentuk 3D. Tiap tekstur punya pasangan `_b`: bidang
putih selalu berada dalam bayangan. Sumbu x keliling badan: 0,25 kiri layar, 0,5 depan, 0,75 kanan
layar. Sumbu y dari leher ke bawah.
"""
import math
import skia
import lokasi
from tinta import *

T = "#0d0605"


class Kain:
    def __init__(s, nama, w, h, dasar):
        s.nama, s.w, s.h = nama, w, h
        s.f, s.g = (skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(w, h)) for _ in "ab")
        s.c, s.b = s.f.getCanvas(), s.g.getCanvas()
        s.c.clear(warna(dasar) if dasar else 0); s.b.clear(warna("#000000"))

    def t(s, spec):
        return [(x * s.w, y * s.h, *r) for x, y, *r in titik(spec)]

    def isi(s, spec, w, a=1.0):
        s.c.drawPath(jalur(s.t(spec)), cat(w, a)); return s

    def bayang(s, spec):
        s.b.drawPath(jalur(s.t(spec)), cat("#ffffff")); return s

    def tinta(s, spec, w, l="ab", kilap=None):
        """Garis lipatan. `kilap` menambah garis terang tipis di sisi yang terkena cahaya."""
        if kilap:
            q = goresan(s.t(spec), w * 0.9, "ab")
            s.c.save(); s.c.translate(w * 0.75, -w * 0.55); s.c.drawPath(q, cat(kilap)); s.c.restore()
        s.c.drawPath(goresan(s.t(spec), w, l), cat(T)); return s

    def lipat(s, spec, w=22, baji=0, turun=.018, l="ab"):
        """Satu lipatan panjang: goresan meruncing dengan baji bayangan di bawahnya."""
        q = s.t(spec)
        if baji:
            m = len(q) - 1; b = [(x, y + turun * s.h * math.sin(math.pi * (.1 + .8 * i / m)), *r) for i, (x, y, *r) in enumerate(q)]
            s.b.drawPath(gabung(goresan(b, baji), goresan(q, w)), cat("#ffffff"))
        s.c.drawPath(goresan(q, w, l), cat(T)); return s

    def jahit(s, spec, w, tebal=6, isi=26, sela=20):
        """Jahitan putus-putus."""
        p = cat(w, .9, garis=tebal); p.setPathEffect(skia.DashPathEffect.Make([isi, sela], 0)); s.c.drawPath(jalur(s.t(spec), False), p); return s

    def simpan(s):
        s.f.makeImageSnapshot().save(f"{lokasi.KAIN}/{s.nama}.png", skia.kPNG)
        s.g.makeImageSnapshot().save(f"{lokasi.KAIN}/{s.nama}_b.png", skia.kPNG)


def jas(nama, dasar, lapis, gelap, dasi):
    """Kerah dan kelepak mengikuti dua sisi kancing. Lipatan kain berbeda di tiap sisi."""
    k = Kain(f"jas_{nama}", 2048, 2048, dasar)
    k.isi("0.26,-.05! .74,-.05! .50,.39!", "#fff6e4")
    k.isi(".438,.038! .557,.038! .523,.134! .541,.31! .5,.41! .461,.31! .478,.134!", dasi)
    k.tinta(".438,.038! .478,.134! .46,.31", 14, "")
    k.tinta(".56,.038! .523,.134! .54,.31", 14, "")
    k.tinta(".475,.132 .5,.134 .529,.132", 16, "")

    for sisi in (-1, 1):
        def garis(*titik):
            return " ".join(f"{.5 + sisi * x},{y}!" for x, y in titik)

        kelepak = garis((.22, -.03), (.185, .138), (.132, .134), (.16, .174),
                        (0, .46), (.112, .114), (.157, -.03))
        k.isi(kelepak, lapis).tinta(kelepak, 19, "")
        k.tinta(garis((.16, .174), (.045, .34), (0, .46)), 15, "")
        k.bayang(garis((.16, .174), (.139, .247), (0, .46)))
        kerah = garis((0, .025), (.077, .155), (.183, -.024))
        k.isi(kerah, "#fff9e6").tinta(kerah, 15, "")
        k.tinta(garis((.12, .23), (.085, .30), (.05, .357)), 8)

    k.isi(".24,.62! .50,.45! .78,.68! .50,.47!", gelap)
    k.tinta(".50,.458 .49,.61 .518,.955", 17, "")
    k.lipat(".41,.34 .38,.42 .30,.45", 14, 34)
    k.lipat(".62,.49 .55,.55 .30,.56", 15, 30)
    k.simpan()


def lengan(nama, w, terang, manset, l=14):
    k = Kain(nama, 1024, 1024, w)
    # Lipatan siku dibuat di Blender (`lipat_siku`) supaya mengikuti pose.
    if manset:
        k.isi("-0.1,0.90! 1.1,0.90! 1.1,1.1! -0.1,1.1!", manset); k.tinta("-0.05,0.90 0.5,0.90 1.05,0.90", l * 1.1, "")
        k.bayang("-0.1,0.965! 1.1,0.965! 1.1,1.1! -0.1,1.1!")
    k.simpan()


def celana_jas():
    """Lipatan di lutut dan garis setrika yang menyempit ke mata kaki."""
    k = Kain("celana_jas", 1024, 1024, "#49516a")
    k.bayang(".62,-.1! .65,.43 .61,1.1! .95,1.1! .92,-.1!")
    k.tinta(".50,.06 .48,.30 .49,.51", 12, kilap="#717d97")
    k.lipat(".32,.48 .43,.53 .55,.54 .63,.51", 16, 42, .02)
    k.lipat(".68,.60 .57,.65 .47,.65", 12, 32, .018)
    k.tinta(".47,.66 .49,.80 .50,.94", 10, kilap="#717d97")
    k.bayang("-.1,.92! .53,.94 1.1,.92! 1.1,1.1! -.1,1.1!")
    k.simpan()


def tulis(c, isi, x, y, ukuran, w=T, a=1.0, putar=0.0, luar=0):
    """Tulisan di tengah (x, y)."""
    h = skia.Font(skia.Typeface.MakeFromFile(lokasi.HURUF), ukuran); b = skia.TextBlob.MakeFromString(isi, h); l = h.measureText(isi)
    c.save(); c.translate(x, y); c.rotate(putar)
    if luar: c.drawTextBlob(b, -l / 2, ukuran * .36, cat(T, 1, garis=luar))
    c.drawTextBlob(b, -l / 2, ukuran * .36, cat(w, a)); c.restore()


KERJA = {"celana_jas": (celana_jas,)}

for nama, dasar, lapis, gelap, dasi in (
    ("kurir", "#23504e", "#39716a", "#112c33", "#ae4232"),
    ("kepala", "#38334a", "#615472", "#272132", "#d59843"),
):
    KERJA[f"jas_{nama}"] = (jas, nama, dasar, lapis, gelap, dasi)
    KERJA[f"lengan_{nama}"] = (lengan, f"lengan_{nama}", dasar, lapis, "#f8ebd9")


if __name__ == "__main__":
    tambahan = lokasi.episode("kain_baru")
    if tambahan:
        KERJA.update(tambahan.KERJA)
    lokasi.gambar(KERJA, "Kain")
