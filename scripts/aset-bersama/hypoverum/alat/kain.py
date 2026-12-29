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


def seragam():
    """Seragam lapangan: kerah lebar, dua saku bertutup, deret kancing, dan sabuk."""
    k = Kain("seragam", 2048, 2048, "#5c6343"); G, B = "#3d4330", "#7d8558"
    k.isi(".40,-.05! .60,-.05! .50,.13!", "#e9dfc2"); k.tinta(".50,.13 .505,.40 .50,.70", 15, "")
    for s in (-1, 1):
        q = f"{.5+s*.10},-.04! {.5+s*.19},-.03! {.5+s*.185},.12! {.5+s*.10},.20! {.5+s*.005},.13!"; k.isi(q, B).tinta(q + f" {.5+s*.10},-.04!", 16, "")
        x = .5 + s * .135; k.isi(f"{x-.062},.32! {x+.062},.32! {x+.058},.50! {x-.058},.50!", B).tinta(f"{x-.062},.32! {x-.058},.50! {x+.058},.50! {x+.062},.32!", 11, "")
        q = f"{x-.068},.30! {x+.068},.30! {x+.064},.355! {x},.385! {x-.064},.355!"; k.isi(q, "#6c7450").tinta(q + f" {x-.068},.30!", 13, ""); k.bayang(f"{x-.06},.39! {x},.40! {x+.06},.36! {x+.06},.40! {x-.06},.41!")
        k.c.drawPath(lingkar(x * 2048, .362 * 2048, 13), cat("#d2a94f"))
    for y in (.20, .30, .40, .50, .60): k.c.drawPath(lingkar(.522 * 2048, y * 2048, 20), cat(T)); k.c.drawPath(lingkar(.520 * 2048, y * 2048 - 3, 13), cat("#d2a94f"))
    k.isi("-.1,.665! 1.1,.665! 1.1,.755! -.1,.755!", "#4a332a").tinta("-.05,.665! 1.05,.665!", 13, "").tinta("-.05,.755! 1.05,.755!", 13, "")
    k.isi(".455,.650! .545,.650! .545,.770! .455,.770!", "#d2a94f").tinta(".455,.650! .545,.650! .545,.770! .455,.770! .455,.650!", 13, ""); k.isi(".478,.682! .522,.682! .522,.738! .478,.738!", "#4a332a")
    k.lipat(".27,.55 .33,.60 .40,.625", 13, 30); k.lipat(".72,.57 .66,.61 .60,.63", 13, 30); k.lipat(".33,.80 .36,.88 .34,.97", 12, 32); k.lipat(".65,.79 .63,.88 .66,.98", 12, 32); k.simpan()


def lab():
    """Jas lab terbuka di atas kemeja biru, dengan pena di saku dada."""
    k = Kain("lab", 2048, 2048, "#e9e4da"); k.isi(".41,-.05! .59,-.05! .565,.5 .57,1.05! .43,1.05! .435,.5", "#6d8fa3"); k.tinta(".5,.10 .502,.5 .5,1.02", 10, "")
    k.isi(".472,.03! .528,.03! .518,.10! .535,.42! .5,.50! .465,.42! .482,.10!", "#8c3a3f").tinta(".472,.03! .482,.10! .465,.42! .5,.50! .535,.42! .518,.10! .528,.03!", 12, "")
    for s in (-1, 1):
        q = f"{.5+s*.09},-.04! {.5+s*.20},-.04! {.5+s*.185},.17! {.5+s*.15},.18! {.5+s*.165},.23! {.5+s*.068},.47!"; k.isi(q, "#fffdf6").tinta(q, 15, ""); k.tinta(f"{.5+s*.068},.47 {.5+s*.063},.75 {.5+s*.07},1.02", 17, "")
        k.bayang(f"{.5+s*.066},.46! {.5+s*.04},.52 {.5+s*.036},.8 {.5+s*.04},1.05! {.5+s*.07},1.05!")
        x = .5 + s * .155; k.isi(f"{x-.055},.68! {x+.055},.67! {x+.055},.86! {x-.055},.87!", "#f6f1e6").tinta(f"{x-.055},.68! {x-.055},.87! {x+.055},.86! {x+.055},.67!", 11, ""); k.tinta(f"{x-.058},.685 {x+.058},.675", 15, "")
    k.isi(".595,.36! .685,.36! .68,.47! .60,.47!", "#f6f1e6").tinta(".595,.36! .60,.47! .68,.47! .685,.36! .595,.36!", 10, "")
    for x, w in ((.62, "#a8322f"), (.645, "#2f4f7a")): k.isi(f"{x-.006},.31! {x+.006},.31! {x+.006},.38! {x-.006},.38!", w).tinta(f"{x-.006},.38! {x-.006},.31! {x+.006},.31! {x+.006},.38!", 7, "")
    k.lipat(".30,.50 .34,.56 .40,.58", 13, 34); k.lipat(".74,.54 .68,.59 .62,.60", 13, 34); k.simpan()


def jubah():
    """Kain panjang yang disampirkan: lipatan memancar dari bahu kanan layar ke pinggang kiri."""
    k = Kain("jubah", 2048, 2048, "#a33b34"); D = "#efe4cb"; k.isi("-.1,-.1! .72,-.1! .60,.10 .42,.36 .24,.58 -.1,.72!", D)
    k.tinta(".72,-.06 .60,.10 .42,.36 .24,.58 .02,.69", 21, ""); k.bayang(".70,-.04 .60,.12 .42,.385 .24,.61 .24,.66 .45,.44 .64,.18 .76,-.02")
    k.isi("-.1,.60! .24,.51 .42,.29 .58,.04 .64,-.1! .72,-.1! .60,.10 .42,.36 .24,.58 -.1,.72!", "#d9a94b").tinta(".64,-.06 .58,.04 .42,.29 .24,.51 .0,.615", 13, "")
    for a, b, w in ((.10, .03, 13), (.22, .10, 15), (.34, .16, 12)): k.lipat(f"{.66-a*.3},{.04+a*.4} {.60-a*.35},{.20+a*.55} {.46-a*.4},{.44+a*.6} {.30-a*.3},{.66+a*.45}" if a > .3 else f"{.52-a},{.0} {.44-a},{.16} {.33-a*.7},{.32}", w, 36, .025)
    for x0, x1, w in ((.70, .30, 15), (.75, .42, 18), (.79, .56, 15), (.84, .72, 13)): k.lipat(f"{x0},.02 {(x0+x1)/2+.05},.38 {x1+.03},.70 {x1},1.02", w, 46, .012)
    k.isi("-.1,.955! 1.1,.955! 1.1,1.1! -.1,1.1!", "#d9a94b").tinta("-.05,.955! 1.05,.955!", 13, ""); k.simpan()


def kaki_polos():
    """Kaki putih tanpa celana, untuk jubah atau celana pendek."""
    k = Kain("kaki_polos", 1024, 1024, "#fffdf8"); k.bayang(".62,-.1! .65,.43 .61,1.1! .95,1.1! .92,-.1!"); k.simpan()


KERJA = {"celana_jas": (celana_jas,), "seragam": (seragam,), "lab": (lab,), "jubah": (jubah,), "kaki_polos": (kaki_polos,),
         "lengan_seragam": (lengan, "lengan_seragam", "#5c6343", "#7d8558", None), "lengan_lab": (lengan, "lengan_lab", "#e9e4da", "#fffdf6", None), "lengan_jubah": (lengan, "lengan_jubah", "#efe4cb", "#fff9e6", None)}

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
