"""Tepi kuas, penyederhanaan bentuk, raster titik, dan tangga warna.

Bidang cat di acuan Inverium berisi warna rata. Kesan tangan datang dari tepinya:
butir kertas 2 sampai 4 piksel memotong pinggir bentuk, dan lebar potongan itu berubah
mengikuti tekanan. Modul ini tidak menyimpan kanvas, jadi bisa dipakai semua pelukis."""
import math
from functools import lru_cache

import cv2
import numpy as np
import skia

UBIN = 1024


@lru_cache(maxsize=64)
def _ubin(ukuran, panjang, arah, benih):
    """Ubin butir kertas 0..1 dengan sebaran seragam. `panjang` > 1 memberi serat searah."""
    rng = np.random.default_rng(benih * 7919 + 11)
    a = rng.standard_normal((UBIN, UBIN)).astype(np.float32)
    s = ukuran / 2.4
    if panjang > 1:
        n = int(ukuran * panjang) | 1
        k = np.zeros((n, n), np.float32)
        r, c = math.radians(arah), n // 2
        d = np.array([math.cos(r), math.sin(r)]) * c
        cv2.line(k, tuple(np.rint(c - d).astype(int).tolist()), tuple(np.rint(c + d).astype(int).tolist()), 1., 1)
        a = cv2.filter2D(np.pad(a, n, mode="wrap"), -1, k / k.sum())[n:-n, n:-n]
        s *= .6
    p = int(s * 6) + 2
    a = np.pad(a, p, mode="wrap")
    a = (cv2.GaussianBlur(a, (0, 0), max(.3, s)) - .6 * cv2.GaussianBlur(a, (0, 0), max(.4, s * 2.6)))[p:-p, p:-p]
    urut = np.empty(a.size, np.float32)
    urut[np.argsort(a, axis=None)] = np.linspace(0, 1, a.size, dtype=np.float32)
    return urut.reshape(a.shape)


def butir(h, w, ukuran=2.6, panjang=1, arah=0, geser=(0, 0), benih=1):
    """Butir kertas untuk bidang h × w. `geser` mengunci butir ke koordinat kanvas."""
    u = _ubin(round(ukuran, 1), panjang, round(arah / 5) * 5 % 180, benih)
    y = (np.arange(h) + int(geser[0])) % UBIN
    x = (np.arange(w) + int(geser[1])) % UBIN
    return u[y][:, x]


def halus(a, b, x):
    t = np.clip((x - a) / (b - a + 1e-6), 0, 1)
    return t * t * (3 - 2 * t)


def kotak(m, pinggir=0, batas=.003):
    ys, xs = np.where(m.max(1) > batas)[0], np.where(m.max(0) > batas)[0]
    if not len(ys):
        return None
    h, w = m.shape
    return (slice(max(0, ys[0] - pinggir), min(h, ys[-1] + 1 + pinggir)),
            slice(max(0, xs[0] - pinggir), min(w, xs[-1] + 1 + pinggir)))


def tekanan(h, w, skala, geser=(0, 0), benih=1):
    """Tekanan tangan 0..1 yang berubah pelan di sepanjang garis."""
    u = _ubin_halus(benih)
    y = ((np.arange(h) + geser[0]) / skala * 8 % UBIN).astype(np.float32)
    x = ((np.arange(w) + geser[1]) / skala * 8 % UBIN).astype(np.float32)
    return cv2.remap(u, *np.meshgrid(x, y), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)


@lru_cache(maxsize=8)
def _ubin_halus(benih):
    return _ubin(19.2, 1, 0, benih + 500)


def tepi(m, lebar=1.6, kering=.5, goyang=.8, benih=1, arah=None):
    """Ubah topeng mulus menjadi topeng berserat.

    lebar   setengah lebar pinggir berbutir saat tekanan penuh, dalam piksel
    kering  0 memberi pinggir rapi, 1 membiarkan sebagian pinggir pecah lebar
    goyang  simpangan garis tangan, dalam piksel
    """
    q = kotak(m, int(lebar * 5 + goyang * 2) + 4)
    if q is None:
        return m
    c = np.pad((m[q] > .5).astype(np.uint8), 1, mode="edge")
    if c.all():
        return m
    d = cv2.distanceTransform(c, cv2.DIST_L2, 5) - cv2.distanceTransform(1 - c, cv2.DIST_L2, 5)
    d = d[1:-1, 1:-1]
    # Nilai antialias memulihkan letak tepi di bawah satu piksel.
    tipis = np.abs(d) < 1.6
    d = np.where(tipis, m[q] * 2 - 1, d)
    h, w = d.shape
    g0 = (q[0].start, q[1].start)
    p = tekanan(h, w, 90, g0, benih)
    l = lebar * (.45 + kering * 3.2 * halus(.55, .95, p))
    g = butir(h, w, 2.8, *((7, arah) if arah is not None else (1, 0)), g0, benih)
    gy = (tekanan(h, w, 34, g0, benih + 1) - .5) * 2 * goyang
    o = np.zeros_like(m)
    o[q] = np.clip(.5 + (d + gy + (g - .5) * 2 * l) / 1.5, 0, 1)
    return o


def sederhana(m, toleransi, luas_min=0., sudut=48):
    """Gambar ulang topeng dengan titik sesedikit mungkin, seperti satu sapuan yang diputuskan.

    Belokan di atas `sudut` derajat tetap menjadi pojok. Sisanya menjadi lengkung."""
    b = (m > .5).astype(np.uint8)
    o = np.zeros_like(b)
    K, induk = cv2.findContours(b, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    if not K:
        return o.astype(np.float32)
    jalur = skia.Path()
    jalur.setFillType(skia.PathFillType.kEvenOdd)
    h, w = b.shape
    for k, hi in zip(K, induk[0]):
        # Lubang kecil lebih mengganggu daripada pulau kecil.
        if cv2.contourArea(k) < luas_min * (1.6 if hi[3] >= 0 else 1):
            continue
        p = cv2.approxPolyDP(k, toleransi, True)[:, 0].astype(float)
        n = len(p)
        if n < 3:
            continue
        v = np.roll(p, -1, 0) - p
        a = np.degrees(np.arctan2(v[:, 1], v[:, 0]))
        belok = np.abs((a - np.roll(a, 1) + 180) % 360 - 180)
        # Pinggir kanvas tetap lurus supaya gambar tidak menyusut.
        pinggir = (p[:, 0] < 2) | (p[:, 1] < 2) | (p[:, 0] > w - 3) | (p[:, 1] > h - 3)
        # Bercak kecil dengan sedikit titik akan menjadi kotak bila semua pojoknya dipertahankan.
        kecil = n < 6 and cv2.contourArea(k) < max(luas_min, toleransi ** 2) * 8
        pojok = ((belok > sudut) & (not kecil)) | pinggir
        p = p + .5
        jalur.moveTo(*p[0])
        for i in range(n):
            p0, p1, p2, p3 = p[i - 1], p[i], p[(i + 1) % n], p[(i + 2) % n]
            l = np.linalg.norm(p2 - p1)
            def singgung(x, y, pjk):
                if pjk:
                    return np.zeros(2)
                t = y - x
                return t / (np.linalg.norm(t) + 1e-6) * l * .33
            c1 = p1 + singgung(p0, p2, pojok[i])
            c2 = p2 - singgung(p1, p3, pojok[(i + 1) % n])
            jalur.cubicTo(*c1, *c2, *p2)
        jalur.close()
    sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(w, h), o := np.zeros((h, w), np.uint8), w)
    sf.getCanvas().drawPath(jalur, skia.Paint(AntiAlias=True))
    del sf
    return o.astype(np.float32) / 255


def raster(nilai, jarak, sudut=45):
    """Titik cetak. `nilai` 0..1 menentukan besar titik; `jarak` dalam piksel."""
    h, w = nilai.shape
    y, x = np.mgrid[:h, :w].astype(np.float32)
    r = math.radians(sudut)
    a, b = (x * math.cos(r) + y * math.sin(r)) / jarak, (y * math.cos(r) - x * math.sin(r)) / jarak
    d = np.hypot(a - np.rint(a), b - np.rint(b)) * jarak
    return np.clip(np.sqrt(np.clip(nilai, 0, 1)) * jarak * .62 - d + .5, 0, 1) * (nilai > .01)


# ---- warna
def _oklab(c):
    if isinstance(c, str):
        c = [int(c.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = np.asarray(c, float)
    l = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    m = l @ np.array([[.4122214708, .2119034982, .0883024619], [.5363325363, .6806995451, .2817188376],
                      [.0514459929, .1073969566, .6299787005]])
    return np.cbrt(m) @ np.array([[.2104542553, 1.9779984951, .0259040371], [.793617785, -2.428592205, .7827717662],
                                  [-.0040720468, .4505937099, -.808675766]])


def _srgb(o):
    m = (o @ np.array([[1, 1, 1], [.3963377774, -.1055613458, -.0894841775],
                       [.2158037573, -.0638541728, -1.291485548]])) ** 3
    l = np.clip(m @ np.array([[4.0767416621, -1.2684380046, -.0041960863], [-3.3077115913, 2.6097574011, -.7034186147],
                              [.2309699292, -.3413193965, 1.7076147010]]), 0, 1)
    return np.where(l <= .0031308, l * 12.92, 1.055 * l ** (1 / 2.4) - .055).astype(np.float32)


def tangga(dasar, teduh, hangat, langkah=(.86, .66), terang=1.11, tarik=.16, silau=.08):
    """Empat nada dari satu warna: terang, dasar, teduh, gelap.

    Nada gelap turun di OKLab lalu ditarik ke rona `teduh`. Kejenuhannya dijaga supaya
    bayangan kulit memerah dan bayangan kain tetap berwarna, bukan menjadi abu-abu."""
    o, t, a = _oklab(dasar), _oklab(teduh), _oklab(hangat)
    hasil = []
    l = o * [1, 1.02, 1.02]
    l[0] = min(.97, o[0] * terang + .015)
    l[1:] += (a[1:] - o[1:]) * silau
    hasil += [_srgb(l), _srgb(o)]
    for i, k in enumerate(langkah):
        b = o.copy()
        b[0] *= k
        b[1:] = b[1:] * (1.1 - .14 * i) + (t[1:] - b[1:]) * tarik * (i + 1)
        hasil.append(_srgb(b))
    return hasil
