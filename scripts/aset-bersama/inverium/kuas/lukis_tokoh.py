"""Umpan `blender/manusia.py` menjadi tokoh gouache atau tinta.

Umpan memberi bentuk, sudut pandang, sendi dan jari yang benar. Modul ini memutuskan apa yang
tersisa: tiga sampai empat nada rata per bahan, batas nada yang disederhanakan menjadi bidang
bersudut, lalu tepi berbutir. Mata, alis, mulut dan janggut digambar 2D di atas garis wajah."""
import argparse
import json
import math
from dataclasses import dataclass, field
from pathlib import Path

import cv2
import numpy as np

import kuas
from kuas import Kanvas, S, campur, rgb
from serat import butir, halus, kotak, raster, sederhana, tangga, tekanan, tepi

BAHAN = ["kosong", "kulit", "mulut", "gigi", "lidah", "mata", "rambut", "atasan", "bawahan", "sabuk",
         "penutup", "benda", "bibir", "kerah", "benda2", "jenggot"]
NO = {n: i for i, n in enumerate(BAHAN)}
KAIN = ("atasan", "bawahan", "sabuk", "penutup", "kerah")
DALAM = ("mulut", "gigi", "lidah", "mata")


@dataclass
class Cat:
    """Warna tokoh dan cahaya adegan."""
    kulit: str = "#d98a52"
    rambut: str = "#2a1a1c"
    atasan: str = "#2f7d78"
    bawahan: str = "#3b3f6b"
    sabuk: str = "#d99a3a"
    penutup: str = "#3a2b55"
    benda: str = "#8a5a34"
    kerah: str = "#efe3cf"
    benda2: str = "#b9b4e6"
    iris: str = "#3a1c12"
    gaya: str = "gouache"
    teduh: str = "#4a1238"       # rona yang menarik bayangan
    hangat: str = "#ffd089"      # rona yang menarik cahaya
    tepi: str | None = None      # cahaya belakang; None mematikannya
    garis: str = "#15100f"
    cahaya: tuple | None = None  # arah menuju sumber di layar (kanan, atas, ke kamera); None memakai matahari umpan
    batas: tuple = (-.5, .2, .82)  # N·L untuk gelap, teduh, terang
    hitam: bool = False          # sisi teduh menjadi satu massa hampir hitam
    titik: float = 0.            # titik cetak di batas teduh, 0..1
    langkah: tuple = (.86, .66)  # terang nada teduh dan gelap kulit; kain turun lebih jauh
    rinci: float = 1.            # di bawah .6 lipatan kecil dan kerut hilang
    uban: float = 0.
    alis: float = 1.
    kumis: float = 0.            # 0 tidak ada, .6 tipis, 1.4 lebat dan melewati sudut mulut
    mata: float = 1.18
    kerut: float = 1.
    rona: float = .5             # darah di hidung, pipi, telinga dan ujung jari
    kertas: str = "#fdf8ec"
    basuh: dict = field(default_factory=dict)  # tinta: warna basuhan per bahan


def _baca(folder, nama, jenis, ukuran):
    path = Path(folder) / f"{nama}_{jenis}.png"
    if not path.is_file():
        raise FileNotFoundError(path)
    a = cv2.imread(str(path), cv2.IMREAD_UNCHANGED)
    w, h = ukuran
    if a is None or a.dtype != np.uint16 or a.shape != (h, w, 4):
        raise ValueError(f"{path} harus RGBA 16 bit, {w} × {h}")
    return cv2.cvtColor(a, cv2.COLOR_BGRA2RGBA).astype(np.float32) / 65535


def muat(p, n):
    """Baca empat keluaran mentah Blender. PNG menyimpan warna tanpa perkalian alfa."""
    with (Path(p) / (n + ".json")).open(encoding="utf-8") as f:
        data = json.load(f)
    ukuran = data["ukuran"]
    im = _baca(p, n, "id", ukuran)
    i = np.where(im[..., 3] > .5, np.rint(im[..., 0] * 20), 0).astype(int)
    del im
    normal = _baca(p, n, "normal", ukuran)[..., :3] * 2 - 1
    # Ruang kamera Cycles berarah z menjauh. Balik supaya z positif menghadap penonton.
    normal[..., 2] *= -1
    cahaya = _baca(p, n, "cahaya", ukuran)[..., 0].copy()
    jarak = _baca(p, n, "jarak", ukuran)[..., 0]
    z = np.where(i > 0, jarak * 24, 99.).astype(np.float32)
    return i, normal, cahaya, z, data


def _potong(d, x, y):
    """Geser semua titik layar di data umpan ke kanvas yang dipotong."""
    g = lambda q: [[a - x, b - y] for a, b in q]
    o = {**d, "kuku": {n: g(v) for n, v in d.get("kuku", {}).items()}, "garis": {}}
    o["sendi2d"] = {n: g([v])[0] for n, v in d.get("sendi2d", {}).items()}
    for n, v in d.get("garis", {}).items():
        if n.startswith("bola"):
            o["garis"][n] = [v[0] - x, v[1] - y, v[2]]
        elif isinstance(v, list) and v and isinstance(v[0], list):
            o["garis"][n] = g(v)
        elif n in ("kepala", "leher", "pusat_hidung"):
            o["garis"][n] = [v[0] - x, v[1] - y]
        else:
            o["garis"][n] = v
    return o


def satuan(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def _geser(a, dx, dy, batas=cv2.BORDER_REPLICATE):
    h, w = a.shape
    return cv2.warpAffine(a, np.float32([[1, 0, dx], [0, 1, dy]]), (w, h), borderMode=batas)


class Umpan:
    """Umpan yang sudah dibaca sebagai cahaya, teduh dan celah. Semua ukuran dalam piksel."""

    def __init__(s, folder, nama, c, potong=False):
        s.I, N, L, s.Z, s.data = muat(folder, nama)
        s.asal = (0, 0)
        if potong and (q := kotak((s.I > 0).astype(np.float32), 24)) is not None:
            s.I, N, L, s.Z = s.I[q], N[q], L[q], s.Z[q]
            s.asal = (q[1].start, q[0].start)
            s.data = _potong(s.data, *s.asal)
        s.h, s.w = s.I.shape
        s.u = s.data.get("u", 200)
        s.ada = (s.I > 0).astype(np.float32)
        m = satuan(s.data.get("matahari", (.55, .6, .55)))
        arah = satuan(c.cahaya) if c.cahaya is not None else m
        kulit = np.isin(s.I, [NO["kulit"], NO["bibir"], *[NO[x] for x in DALAM]])
        # Haluskan normal di dalam bahannya sendiri supaya kerut kecil tidak menjadi bintik teduh.
        s.N = np.zeros_like(N)
        for topeng, r in ((kulit, .010), (~kulit & (s.I > 0), .016)):
            t = topeng.astype(np.float32)
            b = cv2.GaussianBlur(N * t[..., None], (0, 0), s.u * r)
            b /= np.linalg.norm(b, axis=2, keepdims=True) + 1e-6
            s.N[topeng] = b[topeng]
        s.nl = s.N @ arah.astype(np.float32)
        # Bayangan jatuh: permukaan menghadap matahari tetapi tidak menerima cahaya.
        hadap = N @ m.astype(np.float32)
        jatuh = ((hadap > .12) & (L < hadap * .45)).astype(np.float32)
        jatuh = cv2.GaussianBlur(jatuh, (0, 0), s.u * .007) > .5
        s.jatuh = jatuh & (s.I > 0) if c.cahaya is None else np.zeros_like(jatuh)
        s.celah = s._celah()

    def _celah(s):
        """Kedalaman celah terhadap sekitarnya: ketiak, bawah dagu, sela lipatan."""
        r = s.u * .07
        b = s.ada
        z = np.where(s.I > 0, s.Z, 0)
        rata = cv2.GaussianBlur(z * b, (0, 0), r) / np.maximum(cv2.GaussianBlur(b, (0, 0), r), .02)
        return np.clip(z - rata, 0, 1) * b

    def sela_jari(s):
        """Garis sempit di antara jari dan di bawah ruas yang terlipat."""
        o = np.zeros((s.h, s.w), np.uint8)
        for n, (x, y) in s.data.get("sendi2d", {}).items():
            if n.startswith("finger") and abs(x) < 1e5 and abs(y) < 1e5:
                cv2.circle(o, (round(x), round(y)), round(s.u * .13), 1, -1)
        q = kotak(o.astype(np.float32), 8)
        m = np.zeros((s.h, s.w), np.float32)
        if q is None:
            return m
        kulit = (s.I[q] == NO["kulit"]).astype(np.float32)
        z = np.where(kulit > 0, s.Z[q], 0)
        r = s.u * .02
        dekat = z - cv2.GaussianBlur(z, (0, 0), r) / np.maximum(cv2.GaussianBlur(kulit, (0, 0), r), .05)
        m[q] = sederhana(((dekat > .022) & (kulit > 0) & (o[q] > 0)).astype(np.float32), s.u * .005, (s.u * .018) ** 2)
        return m

    def topeng(s, *bahan):
        return np.isin(s.I, [NO[x] for x in bahan]).astype(np.float32)

    def lompat(s, batas):
        """Piksel depan pada lompatan jarak, misalnya tepi lengan di depan badan."""
        o = np.zeros_like(s.Z)
        for dx, dy in ((2, 0), (-2, 0), (0, 2), (0, -2)):
            maju = np.roll(s.Z, (dy, dx), (0, 1)) - s.Z
            miring = np.clip(s.Z - np.roll(s.Z, (-dy, -dx), (0, 1)), 0, 9)
            o = np.maximum(o, maju - miring)
        o[:3] = o[-3:] = 0
        o[:, :3] = o[:, -3:] = 0
        return ((o > batas) & (s.I > 0)).astype(np.uint8)


def _nada(U, m, c, kulit, rinci):
    """Topeng teduh, gelap dan terang untuk satu bahan, sudah disederhanakan."""
    u = U.u
    a, b, t = c.batas
    tol = u * (.011 if kulit else .015) / max(.5, rinci)
    luas = (u * (.05 if kulit else .075)) ** 2 / max(.4, rinci) ** 2
    nl = np.where(U.jatuh, -.2, U.nl)
    potong = lambda x: sederhana(x.astype(np.float32) * m, tol, luas) * m
    teduh = potong(nl < b)
    # Celah kecil di bidang terang terbaca sebagai lubang, jadi syarat luasnya lebih besar.
    celah = sederhana(((U.celah > (.11 if kulit else .16)) & (nl < b + .1)).astype(np.float32) * m, tol, luas * 3)
    gelap = potong((nl < a) | (celah > .5))
    terang = potong((nl > t) & ~U.jatuh)
    return teduh, gelap, terang


def lukis(p, n, c=Cat(), benih_=7, wajah=True, potong=False):
    """Lukis satu umpan. Ukuran kanvas = ukuran umpan / S. Memberi (kanvas, data umpan).

    `potong` memangkas kanvas ke siluet dan menulis letaknya di `k.asal` (piksel). Pakai untuk
    satu gambar tetap. Untuk rangkaian pose biarkan False supaya butir cat tidak bergeser."""
    kuas.benih(benih_)
    U = Umpan(p, n, c, potong)
    k = Kanvas(U.w / S, U.h / S)
    k.h, k.w = U.h, U.w
    k.asal = U.asal
    k.a = np.zeros((U.h, U.w, 4), np.float32)
    if c.gaya == "tinta":
        from tinta import lukis_tinta
        lukis_tinta(k, U, c, benih_, wajah)
    else:
        _gouache(k, U, c, benih_, wajah)
    return k, U.data


def _gouache(k, U, c, bn, wajah):
    u, q = U.u, max(.8, U.u / 260)
    cat = lambda m, w, alfa=1.: k.isi_rata(m, w, alfa)
    serat = lambda m, l=1.5, kering=.45, no=0, arah=None: tepi(m, l * q, kering, .7 * q, bn + no, arah)
    uban = "#d6cfca"
    warna = {"kulit": c.kulit, "atasan": c.atasan, "bawahan": c.bawahan, "sabuk": c.sabuk, "kerah": c.kerah, "rambut": campur(c.rambut, uban, c.uban), "jenggot": campur(c.rambut, uban, c.uban),
             **{x: getattr(c, x) for x in (*KAIN, "benda", "benda2")}}
    siluet = serat(sederhana(U.ada, u * .004, 30), 1.6, .5)
    kul = U.topeng("kulit", "bibir", *DALAM)
    # Alas menurut id mentah. Pelenturan batas bahan di bawah tidak boleh membuka lubang.
    for nama, w in warna.items():
        m = kul if nama == "kulit" else U.topeng(nama)
        if m.any():
            cat(cv2.dilate(m, np.ones((5, 5))) * siluet, tangga(w, c.teduh, c.hangat, c.langkah)[2])
    for nama, w in warna.items():
        m = kul if nama == "kulit" else U.topeng(nama)
        if m.sum() < 40:
            continue
        kulit, bulu = nama == "kulit", nama in ("rambut", "jenggot")
        if not kulit:
            # Pinggir kain dan garis rambut mengikuti muka jala. Lenturkan menjadi satu lengkung.
            r = u * {"kerah": .03, "rambut": .03, "jenggot": .035}.get(nama, .016)
            m = halus(.46, .54, cv2.GaussianBlur(m, (0, 0), r)) * U.ada
        # Lebarkan tiap bahan sedikit supaya tidak ada celah, lalu batasi pada siluet.
        penuh = serat(cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3))), (0, 0), .8), 1.1, .25, 3) * siluet
        langkah = c.langkah if kulit else tuple(x * .9 for x in c.langkah)
        terang, dasar, teduh, gelap = tangga(w, c.teduh, c.hangat, langkah, tarik=.10 if kulit else .16, silau=.2 if kulit else .05)
        if c.hitam:
            # Kulit menyisakan sedikit warna supaya ekspresi di sisi gelap tetap terbaca.
            teduh, gelap = campur(teduh, "#07040a", .45 if kulit else .86), campur(gelap, "#050307", .72 if kulit else 1)
        cat(penuh, dasar)
        T, G, H = _nada(U, m, c, kulit, c.rinci)
        if bulu:
            G = G * 0
        cat(serat(H, 1.9, .7, 5) * penuh, terang, .95 if not bulu else .55)
        cat(serat(T, 1.5 if kulit else 2., .55, 7) * penuh, teduh)
        cat(serat(G, 1.5, .5, 9) * penuh, gelap)
        if c.titik:
            pinggir = cv2.GaussianBlur(T, (0, 0), u * .05) * (1 - T)
            cat(raster(pinggir * 1.5 * c.titik, 4.2 * q) * penuh, teduh)
        if kulit and c.rona:
            _rona(k, U, c, penuh, dasar, T)
            cat(serat(U.sela_jari(), .9, .3, 15) * penuh, gelap, .9)
            _kuku(k, U, c, penuh, terang)
        if not kulit and not bulu and not c.hitam:
            _gosok(k, U, m * penuh, T, terang, teduh, bn, q)
    # Bagian depan memberi bayangan rapat ke bagian di belakangnya.
    _tindih(k, U, c, siluet, serat)
    if c.tepi:
        _cahaya_belakang(k, U, c, siluet, serat)
    for nama in ("jenggot", "rambut"):
        _helai(k, U, c, nama, warna[nama], siluet, bn)
    if wajah and U.data["garis"]:
        gambar_wajah(k, U, c, siluet, bn)


def _gosok(k, U, m, T, terang, teduh, bn, q):
    """Sapuan kering tipis di tengah bidang kain. Bidang besar tidak sepenuhnya kosong."""
    t = cv2.GaussianBlur(T, (0, 0), U.u * .03)
    g = butir(U.h, U.w, 2.8 * q, 6, 75, benih=bn + 30)
    p = tekanan(U.h, U.w, U.u * .8, benih=bn + 31)
    k.isi_rata(m * (1 - T) * (g < .8 * halus(.62, .95, p) * (1 - t)), terang, .5)
    k.isi_rata(m * (1 - T) * (g > 1 - .55 * halus(.02, .3, t) * halus(.35, .7, p)), teduh, .8)


def _rona(k, U, c, penuh, dasar, T):
    """Darah di ujung hidung, pipi, telinga, buku jari. Tepinya lunak dan berbutir."""
    u, d = U.u, U.data
    o = np.zeros((U.h, U.w), np.float32)
    g = d.get("garis") or {}
    titik = []
    if g:
        x, y = g["pusat_hidung"]
        titik.append((x, y, .085, 1.))
        for s in "LR":
            if g.get("tampak" + s) and g.get("pipi" + s):
                titik.append((*np.mean(g["pipi" + s], 0), .11, .55))
    for n, (x, y) in d.get("sendi2d", {}).items():
        if n.startswith("finger") and "-3" in n:
            titik.append((x, y, .05, .8))
    for x, y, r, a in titik:
        if 0 <= x < U.w and 0 <= y < U.h:
            e = np.zeros_like(o)
            cv2.circle(e, (round(x), round(y)), round(r * u), a, -1, cv2.LINE_AA)
            o = np.maximum(o, cv2.GaussianBlur(e, (0, 0), r * u * .42))
    o = np.clip(o * 1.2 + (butir(U.h, U.w, 2.6) - .5) * .3 * (o > .04), 0, 1)
    k.isi_rata(o * penuh, campur(dasar, "#d23c22", .55), .6 * c.rona)


def _kuku(k, U, c, penuh, terang):
    """Satu bidang pucat di ujung jari yang punggungnya menghadap kamera."""
    d = U.data
    for n, v in d.get("kuku", {}).items():
        r = np.array(v, float)
        if np.ptp(r[:, 0]) + np.ptp(r[:, 1]) < 6 or cv2.contourArea(np.float32(r)) < 12:
            continue
        m = k.topeng_halus([tuple(x) for x in r / S])
        k.isi_rata(tepi(m, .8, .2, .3) * penuh, campur(terang, "#ffd9c4", .45), .9)


def _tindih(k, U, c, siluet, serat):
    u = U.u
    sun = satuan(c.cahaya) if c.cahaya is not None else satuan(U.data.get("matahari", (.55, .6, .55)))
    dx, dy = -sun[0], sun[1]
    r = u * .035
    # Permukaan di belakang: ada sesuatu yang lebih dekat bila bergerak menuju sumber cahaya.
    o = np.zeros_like(U.Z)
    for t in (.35, .7, 1.):
        z = _geser(U.Z, dx * r * t, dy * r * t)
        o = np.maximum(o, ((U.Z - z > .22) & (U.Z - z < 30) & (U.I > 0)).astype(np.float32))
    o = sederhana(o, u * .006, (u * .03) ** 2)
    bahan = k.a[..., :3] / np.maximum(k.a[..., 3:], .01)
    gelap = bahan * np.array([.62, .5, .58], np.float32) + rgb(c.teduh) * .1
    m = (serat(o, 1.2, .4, 11) * siluet * .85)[..., None]
    k.a[..., :3] = gelap * m * k.a[..., 3:] + k.a[..., :3] * (1 - m)


def _cahaya_belakang(k, U, c, siluet, serat):
    """Pita cahaya di pinggir siluet pada sisi sumber. Lebarnya berubah menurut arah bentuk."""
    sun = satuan(c.cahaya) if c.cahaya is not None else satuan(U.data.get("matahari", (.55, .6, .55)))
    a = math.atan2(-sun[1], sun[0])
    r = U.u * .03
    luar = np.clip(U.ada - _geser(U.ada, -math.cos(a) * r, -math.sin(a) * r, cv2.BORDER_CONSTANT), 0, 1)
    m = sederhana(luar, U.u * .004, (U.u * .03) ** 2)
    k.isi_rata(serat(m, 1.3, .5, 13) * siluet, c.tepi, .96)


def _helai(k, U, c, nama, warna, siluet, bn):
    """Sapuan rambut mengikuti lengkung tengkorak; janggut jatuh menurut rahang."""
    m = U.topeng(nama)
    if m.sum() < (U.u * .08) ** 2:
        return
    u, g = U.u, U.data.get("garis") or {}
    cx, cy = g.get("kepala", (U.w / 2, U.h / 2))
    ys, xs = np.where(m > .5)
    rng = np.random.default_rng(bn + (3 if nama == "rambut" else 4))
    n = int(len(ys) / (u * u) * (150 if nama == "rambut" else 320))
    terang, dasar, teduh, gelap = tangga((warna), c.teduh, "#a9b4e8", (.8, .55), 1.35)
    garis = []
    for i in rng.integers(0, len(ys), n):
        x, y = float(xs[i]), float(ys[i])
        if nama == "rambut":
            a = math.atan2(y - cy + u * .2, x - cx) + math.pi / 2
        else:
            a = math.radians(90) + (x - cx) / u * -.9
        a += rng.normal(0, .12)
        l = u * rng.uniform(.06, .16)
        dx, dy, b = math.cos(a) * l, math.sin(a) * l, rng.uniform(-.12, .12)
        nl = U.nl[int(y), int(x)]
        w = terang if nl > .55 and rng.random() < .55 else (gelap if rng.random() < .6 else dasar)
        p = [((x - dx) / S, (y - dy) / S), ((x - dy * b) / S, (y + dx * b) / S), ((x + dx) / S, (y + dy) / S)]
        garis.append((p, rng.uniform(.014, .034) * u / S, w))
    klip = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=max(1, int(u * .008))), (0, 0), 1)
    k.goresan(garis, klip, kering=.55, benih=bn)


def _pita(titik, lebar):
    """Bidang runcing mengelilingi garis. `lebar(t)` adalah tebal penuh."""
    p = np.asarray(titik, float)
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    t = np.linspace(0, 1, 15)
    q = np.stack([np.interp(t * d[-1], d, p[:, i]) for i in (0, 1)], 1)
    q[1:-1] = (q[:-2] + 2 * q[1:-1] + q[2:]) / 4
    v = np.gradient(q, axis=0)
    v /= np.linalg.norm(v, axis=1, keepdims=True) + 1e-6
    n = np.stack([-v[:, 1], v[:, 0]], 1) * np.array([lebar(x) for x in t])[:, None] / 2
    return [tuple(x) for x in np.vstack([q + n, (q - n)[::-1]])]


def gambar_wajah(k, U, c, siluet, bn):
    """Ciri wajah dari garis jala, jadi perspektif kepala ikut. Koordinat diubah ke satuan kanvas."""
    g, u, tn = U.data["garis"], U.u / S, c.gaya == "tinta"
    P = lambda q: np.asarray(q, float).reshape(-1, 2) / S
    halang = cv2.GaussianBlur(U.topeng("benda", "benda2", "penutup") + (U.I == 0), (0, 0), 1.2)
    ok = np.clip(1 - halang * 2, 0, 1)
    terang, dasar, teduh, gelap = tangga((c.kulit), c.teduh, c.hangat, c.langkah, tarik=.10)
    hitam = rgb(c.garis) if tn else campur(c.teduh, "#120609", .8)
    merah = campur(teduh, "#a32c20", .35)
    bulu = campur(campur(c.rambut, "#d6cfca", c.uban), hitam, .25 if not tn else 1)
    def bid(titik, warna, alfa=1., l=.6, klip=None, kering=.2):
        m = k.topeng_halus(titik)
        m = tepi(m, l * max(1, u / 260), kering, .3, bn + 41) * (ok if klip is None else klip)
        k.isi_rata(m, warna, alfa)
        return m
    # Kedua mata memakai benih yang sama supaya kedipan tidak menggeser cat di tempat lain.
    for s in "LR":
        if not g.get("tampak" + s):
            continue
        V = P(g["mata" + s])
        pusat = V.mean(0)
        V = pusat + (V - pusat) * [1 + (c.mata - 1) * .7, c.mata]
        if U.data.get("kedip", 0) >= .9:
            # Kelopak jala berhenti di tengah iris. Turunkan garis atas sampai bertemu garis bawah.
            n_ = len(V) // 2
            ujung = np.linspace(0, 1, len(V) - n_)[:, None]
            turun = V[n_] * (1 - ujung) + V[0] * ujung + [0, 1] * np.sin(math.pi * ujung) * np.ptp(V[:, 1]) * .32
            kulit_ = (c.basuh or {}).get("kulit")
            tutup = campur(dasar, teduh, .12) if not tn else campur(c.kertas, kulit_, .5) if kulit_ else c.kertas
            bid([tuple(v) for v in pusat + (V - pusat) * 1.12], tutup, 1., .5)
            V = np.vstack([turun[::-1], turun[1:-1]])
        lebar, tinggi = np.ptp(V[:, 0]), np.ptp(V[:, 1])
        d = len(V) // 2
        bawah, atas = V[:d + 1], V[d:]
        luar, dalam = V[d], V[0]
        ke = np.sign(luar[0] - dalam[0]) or 1
        buka = tinggi / max(1e-3, lebar)
        alis = P([a for a, v in zip(g["alis" + s], g["alis_tampak" + s]) if v]) if any(g["alis_tampak" + s]) else []
        if not tn:
            # Rongga antara alis dan kelopak, lalu kantung di bawah mata.
            if len(alis) > 2:
                r = [*(alis * .55 + atas.mean(0) * .45)[::(1 if alis[0][0] * ke < alis[-1][0] * ke else -1)]]
                bid([*map(tuple, r), tuple(luar + [ke * lebar * .06, 0]), *map(tuple, atas[1:-1]), tuple(dalam)],
                    campur(dasar, teduh, .75), .8, 1.)
            kt = bawah[1:-1] + [0, tinggi * .5]
            if len(kt) > 2:
                bid(_pita(kt, lambda t: lebar * .12 * math.sin(math.pi * t)), teduh, .55 * c.kerut, 1.)
        if buka > .17:
            m = bid([tuple(v) for v in V], campur("#f6e9d6", teduh, .12) if not tn else c.kertas, 1., .3)
            x, y, r = np.array(g["bola" + s]) / S
            x, y = pusat + (np.array([x, y]) - pusat) * 1.05
            r *= .47 * c.mata
            lingkar = lambda X, Y, R: [(X + math.cos(a) * R, Y + math.sin(a) * R) for a in np.linspace(0, math.tau, 12, False)]
            bid(lingkar(x, y, r), rgb(c.iris) if not tn else hitam, 1., .3, m)
            bid(lingkar(x, y, r * .5), campur(c.iris, "#050203", .8), 1., .2, m)
            # Kelopak menjatuhkan bayangan ke bola mata.
            bid([*map(tuple, atas), *map(tuple, atas[::-1] + [0, tinggi * .2])], campur(teduh, "#5a3a52", .4), .45 * (not tn), .3, m)
            sx = np.sign((c.cahaya or U.data.get("matahari", (1, 1, 1)))[0]) or 1
            bid(lingkar(x + sx * r * .36, y - r * .38, r * .2), "#fffaf0", 1., .2, m)
            bid(_pita(bawah, lambda t: u * .009), merah if not tn else hitam, .8, .4)
        # Garis kelopak atas paling tebal di sepertiga luar dan melewati sudut mata.
        g_atas = [tuple(luar + [ke * lebar * .1, -tinggi * .02]), *map(tuple, atas), ]
        bid(_pita(g_atas, lambda t: u * .027 * min(1, t * 5 + .15) * (1 - .55 * t)), hitam, 1., .6)
        if buka > .17:
            lp = atas[1:-1] - [0, tinggi * .42]
            if len(lp) > 2:
                bid(_pita(lp, lambda t: u * .012 * math.sin(.3 + 2.6 * t)), teduh if not tn else hitam, .9, .6)
        if len(alis) > 2:
            dal = alis if abs(alis[0][0] - dalam[0]) < abs(alis[-1][0] - dalam[0]) else alis[::-1]
            naik = [0, -tinggi * .5 * (c.mata - 1)]
            bid(_pita(dal + naik, lambda t: u * .062 * c.alis * min(1, t * 9 + .45) * (1 - .78 * t ** 1.5)), bulu, 1., 1.5, None, .8)
    # Dinding dalam pipi dapat menembus kulit pada pandangan samping. Batasi pada bibir yang terlihat.
    bibir = [p for b in ("atas", "bawah") for p, v in zip(g["bibir_" + b], g["bibir_tampak_" + b]) if v]
    rongga = np.zeros((U.h, U.w), np.uint8)
    if len(bibir) > 3:
        cv2.fillConvexPoly(rongga, cv2.convexHull(np.float32(bibir)).astype(np.int32), 1)
        rongga = cv2.dilate(rongga, np.ones((3, 3), np.uint8), iterations=max(1, round(U.u * .004)))
    for nama, w in (("mulut", "#3a0d12"), ("lidah", "#b8473c"), ("gigi", "#f4e6cf")):
        m = U.topeng(nama) * rongga
        if m.sum() > 20:
            k.isi_rata(tepi(cv2.GaussianBlur(m, (0, 0), .8), .6, .2, .3, bn) * ok, rgb(w) if not tn or nama != "lidah" else campur(w, c.kertas, .6))
    _hidung(U, P, bid, u, c, tn, hitam if tn else gelap, teduh)
    _mulut(U, P, bid, u, c, tn, hitam, dasar, teduh, gelap, terang)
    if c.kumis:
        _kumis(k, U, P, c, ok, bn, hitam)
    kuat = {"senyum": .8, "marah": 1., "takut": .7, "sedih": .6, "bicara": .35}.get(g.get("ekspresi"), .25) * c.kerut
    for s in "LR":
        q = P(g.get("pipi" + s, []))
        if len(q) > 2 and kuat > .1:
            bid(_pita(q[:4], lambda t: u * .02 * math.sin(.15 + 2.9 * t)), teduh if not tn else hitam, min(1, kuat), .8)


def _hidung(U, P, bid, u, c, tn, gelap, teduh):
    """Sisi batang hidung yang membelakangi cahaya, bidang bawah, lalu lubang hidung."""
    g = U.data["garis"]
    sayap = {s: P(g.get("hidung" + s, [])) for s in "LR"}
    ujung = P(g["pusat_hidung"])[0]
    sx = (c.cahaya or U.data.get("matahari", (1, 1, 1)))[0]
    for s, q in sayap.items():
        if len(q) < 2 or not g.get("tampak" + s):
            continue
        mata = P(g["mata" + s])
        pusat = mata.mean(0)
        # Sisi teduh: sayap hidung berada di seberang arah cahaya dari ujung hidung.
        if (q[0][0] - ujung[0]) * sx > 0:
            continue
        pangkal = mata[0] * .72 + ujung * .28 + (mata[0] - pusat) * [.1, 0]
        if tn:
            bid(_pita([pangkal * .45 + ujung * .55, ujung * .85 + q[0] * .15, ujung + [0, u * .02]], lambda t: u * (.006 + .014 * t)), gelap, 1., .6)
        else:
            bid([(*pangkal, 1), tuple(pangkal * .4 + ujung * .6 - [0, u * .01]), (*(ujung + [0, u * .005]), 1), tuple(q[-1]), tuple(q[0] + [0, u * .01]), tuple(q[0] * .7 + pangkal * .3)], teduh, .85, 1.)
    if not tn:
        bawah = [tuple(x) for q in (sayap["R"], sayap["L"][::-1]) for x in q]
        if len(bawah) > 3:
            bid([*bawah, tuple(ujung + [0, u * .035])], teduh, .8, .8)
    for q in sayap.values():
        if len(q) > 2:
            bid(_pita(q, lambda t: u * (.006 + .026 * math.sin(math.pi * t))), gelap, 1., .6)


def _kumis(k, U, P, c, ok, bn, hitam):
    """Helai dari bawah hidung ke luar dan ke bawah, mengikuti garis bibir atas yang terlihat."""
    g, u = U.data["garis"], U.u / S
    at = P([p for p, v in zip(g["bibir_atas"], g["bibir_tampak_atas"]) if v])
    if len(at) < 3:
        return
    hd = P(g["pusat_hidung"])[0]
    tengah = at[np.abs(at[:, 0] - at[:, 0].mean()).argmin()]
    akar = tengah * .72 + np.array([hd[0], hd[1] + u * .05]) * .28
    terang, dasar, teduh, gelap = tangga(campur(c.rambut, "#d6cfca", c.uban), c.teduh, "#a9b4e8", (.8, .55), 1.35)
    rng, garis = np.random.default_rng(bn + 71), []
    for ujung in (at[0], at[-1]):
        d = ujung - akar
        for i in range(15):
            t = i / 14
            a = akar + d * t * .55 + [0, -u * .012 + rng.normal(0, .005) * u]
            z = akar + d * (.5 + .75 * t) * [1., 1] + [0, u * (.015 + .07 * t * c.kumis)]
            m = (a + z) / 2 + [0, -u * .028]
            w = hitam if c.gaya == "tinta" else terang if i % 4 == 2 else (gelap if i % 3 == 0 else dasar)
            garis.append(([tuple(a), tuple(m), tuple(z)], u * .034 * c.kumis, w))
    k.goresan(garis, ok, .35, bn + 72)


def _mulut(U, P, bid, u, c, tn, hitam, dasar, teduh, gelap, terang):
    g = U.data["garis"]
    ambil = lambda n: P([p for p, v in zip(g["bibir_" + n], g["bibir_tampak_" + n]) if v])
    at, bw = ambil("atas"), ambil("bawah")
    terbuka = U.topeng("mulut", "gigi", "lidah").sum() > (U.u * .07) ** 2
    if len(at) < 3:
        return
    bibir = campur(dasar, "#a5342c", .42)
    if not tn:
        ps = at[1:-1]
        if len(ps) > 2:
            bid([*map(tuple, ps - [0, u * .035]), *map(tuple, at[::-1])], campur(bibir, teduh, .5), .9, .8)
        if len(bw) > 4:
            ps = bw[1:-1]
            t = np.sin(np.linspace(.25, math.pi - .25, len(ps)))[:, None] * [0, 1]
            bid([*map(tuple, ps), *map(tuple, (ps + t * u * .065)[::-1])], bibir, .9, .8)
            bid(_pita(ps[len(ps) // 4:-(len(ps) // 4) or None] + [0, u * .1], lambda x: u * .03 * math.sin(math.pi * x)), teduh, .8, .9)
    bid(_pita(at, lambda t: u * (.012 + .012 * math.sin(math.pi * t))), hitam if tn else campur(gelap, hitam, .6), 1., .6)


def ganti_wajah(dasar, baru, umpan, bagian=("mata", "alis", "bibir")):
    """Pertahankan lukisan `dasar` dan ambil hanya mata, alis serta bibir dari `baru`.

    Kain disimulasikan ulang dan arsiran bergeser walau pose badannya sama. Pakai ini untuk kedipan,
    lirikan dan raut pada satu pose. Kedua masukan adalah larik kanvas penuh; `umpan` berisi data JSON
    kedua pose, sehingga bekas mata lama ikut tertutup."""
    m = np.zeros(dasar.shape[:2], np.uint8)
    for data in umpan:
        g, u = data["garis"], data["u"]
        for n in [x + s for x in ("mata", "alis") if x in bagian for s in "LR"] + (["bibir"] if "bibir" in bagian else []):
            p = g.get("bibir_atas", []) + g.get("bibir_bawah", []) if n == "bibir" else g.get(n, [])
            if len(p) < 3 or n[:-1] == "mata" and not g.get("tampak" + n[-1]):
                continue
            h = np.zeros_like(m)
            cv2.fillConvexPoly(h, cv2.convexHull(np.float32(p)).astype(np.int32), 1)
            r = max(3, round(u * .05))
            m |= cv2.dilate(h, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
    w = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)[..., None]
    return dasar * (1 - w) + baru * w


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("umpan", type=Path)
    p.add_argument("keluar", type=Path)
    p.add_argument("pose", nargs="+", help="Nama pose tanpa akhiran .json")
    p.add_argument("--cat", type=Path, help="JSON berisi pilihan warna dan gaya Cat")
    p.add_argument("--benih", type=int, default=7)
    args = p.parse_args()
    cat = Cat(**json.loads(args.cat.read_text(encoding="utf-8"))) if args.cat else Cat()
    if cat.gaya not in ("gouache", "tinta"):
        p.error("Pilih gaya gouache atau tinta")
    args.keluar.mkdir(parents=True, exist_ok=True)
    kuas.OUT = str(args.keluar)
    for nama in args.pose:
        gambar, _ = lukis(args.umpan, nama, cat, benih_=args.benih)
        gambar.simpan("tokoh_" + nama)
