"""Gaya tinta: garis kuas kering, bidang hitam, arsiran, titik cetak dan basuhan longgar.

Umpan memberi tempat garis. Modul ini mengubahnya menjadi sapuan dengan awal, tekanan dan
akhir. Garis tipis di sisi terang dan tebal di sisi teduh, lalu lewat sedikit di pertemuan."""
import math

import cv2
import numpy as np

from kuas import S, rgb
from serat import butir, halus, raster, sederhana, tekanan, tepi


def tulang(m):
    """Tipiskan topeng menjadi garis satu piksel (Zhang dan Suen, 1984)."""
    a = np.pad((m > 0).astype(np.uint8), 1)
    while True:
        berubah = False
        for langkah in (0, 1):
            n = [np.roll(a, g, (0, 1)) for g in ((1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1), (0, 1), (1, 1))]
            b = sum(n)
            naik = sum((n[i] == 0) & (n[(i + 1) % 8] == 1) for i in range(8))
            u, r, d, l = n[0], n[2], n[4], n[6]
            syarat = (u * r * d == 0) & (r * d * l == 0) if langkah == 0 else (u * r * l == 0) & (u * d * l == 0)
            hapus = (a == 1) & (b >= 2) & (b <= 6) & (naik == 1) & syarat
            if hapus.any():
                a[hapus] = 0
                berubah = True
        if not berubah:
            return a[1:-1, 1:-1]


def telusur(t, panjang_min):
    """Ubah garis satu piksel menjadi daftar lintasan (x, y), dipecah di persimpangan."""
    titik = set(zip(*np.nonzero(t)[::-1]))
    TETANGGA = ((1, 0), (0, 1), (-1, 0), (0, -1), (1, 1), (-1, 1), (-1, -1), (1, -1))
    sebelah = lambda p: [q for dx, dy in TETANGGA if (q := (p[0] + dx, p[1] + dy)) in titik]
    hasil = []
    ujung = [p for p in titik if len(sebelah(p)) == 1]
    for awal in (*ujung, *list(titik)):
        if awal not in titik:
            continue
        p, jalan = awal, [awal]
        titik.discard(p)
        arah = None
        while q := sebelah(p):
            if arah is not None:
                q.sort(key=lambda s: -((s[0] - p[0]) * arah[0] + (s[1] - p[1]) * arah[1]))
            p = q[0]
            jalan.append(p)
            titik.discard(p)
            if len(jalan) > 6:
                arah = (p[0] - jalan[-7][0], p[1] - jalan[-7][1])
        if len(jalan) >= panjang_min:
            hasil.append(np.array(jalan, float))
    return hasil


def pecah(p, toleransi, sudut=50):
    """Sederhanakan lintasan dan putuskan di belokan tajam. Satu potong adalah satu sapuan."""
    q = cv2.approxPolyDP(p.astype(np.float32).reshape(-1, 1, 2), toleransi, False)[:, 0].astype(float)
    hasil, kini = [], [q[0]]
    for i in range(1, len(q)):
        kini.append(q[i])
        if i < len(q) - 1:
            a, b = q[i] - q[i - 1], q[i + 1] - q[i]
            c = a @ b / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-6)
            if c < math.cos(math.radians(sudut)):
                hasil.append(np.array(kini))
                kini = [q[i]]
    hasil.append(np.array(kini))
    return [h for h in hasil if len(h) > 1]


def garis(k, lintasan, lebar, matahari, rng, warna="#15100f", lewat=.5, putus=.12, klip=None, bn=1, tol=2.5, luar=None):
    """Gambar lintasan sebagai sapuan. `matahari` adalah arah layar (kanan, atas).

    `luar(x, y)` memberi arah keluar bentuk supaya sisi teduh lebih tebal."""
    L = []
    for p in lintasan:
        for q in pecah(p, tol):
            pj = np.linalg.norm(np.diff(q, axis=0), axis=1).sum()
            if pj < 3 or (pj < lebar * 12 and rng.random() < putus):
                continue
            tengah = q[len(q) // 2]
            n = luar(*tengah) if luar else None
            sisi = .5 - .5 * (n @ matahari) if n is not None else .5
            b = lebar * (.5 + 1.15 * sisi ** 1.5) * rng.uniform(.8, 1.25)
            # Sapuan masuk dan keluar sedikit melewati ujung bentuk.
            for uj, dl in ((0, 1), (-1, -2)):
                v = q[uj] - q[dl]
                v = v / (np.linalg.norm(v) + 1e-6)
                q[uj] = q[uj] + v * lebar * lewat * rng.uniform(0, 2.2)
            f, puncak = rng.uniform(0, 6), rng.uniform(.25, .6)
            if rng.random() < .5:
                q = q[::-1]
            def tekan(t, b=b, f=f, puncak=puncak, pj=pj):
                bentuk = math.sin(math.pi * t ** (math.log(.5) / math.log(puncak))) ** .55
                return b / S * (.22 + .78 * bentuk) * (1 + .16 * math.sin(t * pj / lebar * .35 + f))
            L.append(([tuple(x) for x in q / S], tekan, warna))
    k.goresan(L, klip, kering=.35, benih=bn)


def arsir(k, m, sudut, jarak, lebar, rng, warna="#15100f", panjang=(.6, 1.4), bn=1):
    """Arsiran sejajar di dalam topeng. Garis tidak sama panjang dan berhenti sebelum tepi."""
    ys, xs = np.nonzero(m > .5)
    if not len(ys):
        return
    a = math.radians(sudut)
    d, n = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    T = np.stack([xs, ys], 1)
    s, t = T @ n, T @ d
    L = []
    for v in np.arange(s.min(), s.max(), jarak):
        pilih = np.abs(s - v) < .8
        if pilih.sum() < 4:
            continue
        r = np.sort(t[pilih])
        for bagian in np.split(r, np.nonzero(np.diff(r) > 3)[0] + 1):
            if len(bagian) < lebar * 2:
                continue
            x0, x1 = bagian[0] - rng.uniform(0, .5) * jarak, bagian[-1] + rng.uniform(-.8, .9) * jarak
            p = [n * (v + rng.normal(0, jarak * .1)) + d * x for x in (x0, (x0 + x1) / 2, x1)]
            p[1] += n * rng.normal(0, jarak * .12)
            L.append(([tuple(x / S) for x in p], lebar / S * rng.uniform(.7, 1.3), warna))
    k.goresan(L, None, kering=.5, benih=bn)


def basuh(k, m, warna, u, bn, geser=(0, 0), kuat=.85, klip=None):
    """Basuhan cat air. Pigmen menumpuk di tepi, pudar di tengah, dan tidak tepat pada garis."""
    h, w = m.shape
    q = cv2.warpAffine(m, np.float32([[1, 0, geser[0]], [0, 1, geser[1]]]), (w, h))
    b = cv2.GaussianBlur(q, (0, 0), u * .035) + (tekanan(h, w, u * .16, benih=bn) - .5) * .5 * (cv2.GaussianBlur(q, (0, 0), u * .06) > .03)
    b += (butir(h, w, 5., benih=bn) - .5) * .12
    isi = halus(.40, .5, b)
    dalam = cv2.GaussianBlur(isi, (0, 0), u * .025)
    kolam = np.clip(isi - dalam, 0, 1) * 1.1
    p = isi * np.clip(.62 + .42 * (tekanan(h, w, u * .5, benih=bn + 1) - .35) + kolam + (butir(h, w, 2.6, benih=bn) - .5) * .05, 0, 1) * kuat
    if klip is not None:
        p = p * klip
    # Cat air menggelapkan kertas, jadi kalikan warnanya alih-alih menimpanya.
    a = k.a
    kali = 1 - p[..., None] * (1 - rgb(warna))
    a[..., :3] = a[..., :3] * kali * (a[..., 3:] > 0) + rgb(warna) * np.clip(p[..., None] - a[..., 3:], 0, 1)
    a[..., 3] = np.maximum(a[..., 3], p)


def sapuan_basah(k, x0, y0, x1, y1, rng, n=7, miring=-6):
    """Topeng beberapa tarikan kuas lebar yang tidak bertemu rapi. Pakai untuk `basuh` di belakang tokoh."""
    im = np.zeros((k.h, k.w), np.uint8)
    t = (y1 - y0) / n
    for i in range(n):
        y = y0 + t * (i + .5)
        a, b = x0 + rng.uniform(-.02, .2) * (x1 - x0), x1 - rng.uniform(-.02, .2) * (x1 - x0)
        dy = math.tan(math.radians(miring + rng.normal(0, 1.5))) * (b - a) / 2
        x = np.linspace(a, b, 24)
        u = np.linspace(-1, 1, 24)
        r = t * rng.uniform(.5, .68) * (1 - .55 * np.abs(u) ** 5)
        yy = y + u * dy + rng.normal(0, t * .02, 24).cumsum() * .3
        p = np.vstack([np.stack([x, yy - r], 1), np.stack([x, yy + r], 1)[::-1]]) * S
        cv2.fillPoly(im, [np.rint(p).astype(np.int32)], 255, cv2.LINE_AA)
    return im.astype(np.float32) / 255


def _ruang_mata(U):
    """Kosongkan arsiran di sekitar mata dan mulut supaya ekspresi tetap terbaca."""
    o, g = np.ones((U.h, U.w), np.float32), U.data.get("garis") or {}
    for n in ("mataL", "mataR", "bibir_bawah"):
        p = np.float32(g.get(n, []))
        if len(p) > 2 and (n == "bibir_bawah" or g.get("tampak" + n[-1])):
            (x, y), r = p.mean(0), np.ptp(p, 0) * [.75, .8] + U.u * .05
            cv2.ellipse(o, (round(float(x)), round(float(y))), (round(float(r[0])), round(float(r[1]))), 0, 0, 360, 0, -1)
    return o


def lukis_tinta(k, U, c, bn, wajah):
    from lukis_tokoh import NO, _nada, gambar_wajah, satuan
    u, q = U.u, max(.8, U.u / 260)
    rng = np.random.default_rng(bn)
    sun = satuan(c.cahaya) if c.cahaya is not None else satuan(U.data.get("matahari", (.55, .6, .55)))
    m2 = satuan(np.array([sun[0], -sun[1]]) + 1e-6)
    hitam = c.garis
    siluet = tepi(sederhana(U.ada, u * .004, 30), 1.2 * q, .35, .5 * q, bn)
    k.isi_rata(siluet, c.kertas)
    # Warna hanya pada bahan yang dipilih. Yang lain tetap kertas atau hitam.
    kul = U.topeng("kulit", "bibir", "mulut", "gigi", "lidah", "mata")
    for i, (nama, w) in enumerate(c.basuh.items()):
        m = kul if nama == "kulit" else U.topeng(nama)
        basuh(k, m, w, u, bn + 20 + i, rng.normal(0, u * .022, 2))
    # Bayangan: inti hitam pekat, lalu arsiran atau titik sebagai nada tengah.
    for i, nama in enumerate(("kulit", "atasan", "bawahan", "sabuk", "penutup", "kerah", "benda", "benda2")):
        m = kul if nama == "kulit" else U.topeng(nama)
        if m.sum() < 60:
            continue
        T, G, _ = _nada(U, m, c, nama == "kulit", c.rinci)
        pekat = T if c.hitam and nama != "kulit" else G
        k.isi_rata(tepi(pekat, 2. * q, .7, .8 * q, bn + 30 + i) * siluet, hitam)
        sisa = T * (1 - cv2.dilate(pekat, np.ones((5, 5))))
        if nama == "kulit":
            sisa = sisa * _ruang_mata(U)
        if c.titik:
            k.isi_rata(raster(cv2.GaussianBlur(sisa, (0, 0), u * .012) * .7 * c.titik, 5.5 * q) * siluet, hitam)
        else:
            arsir(k, sisa, 62 if nama == "kulit" else 48 + 14 * i, u * .03, u * .010, rng, hitam, bn=bn + 40 + i)
    rambut = U.topeng("rambut", "jenggot")
    if rambut.any():
        k.isi_rata(tepi(cv2.GaussianBlur(rambut, (0, 0), u * .018) > .5, 2.2 * q, .8, .8 * q, bn + 50) * siluet, hitam)
        kilap = sederhana(((U.nl > .6) & (rambut > 0)).astype(np.float32), u * .008, (u * .05) ** 2)
        arsir(k, kilap, 20, u * .035, u * .012, rng, c.kertas, bn=bn + 51)
    # Garis: siluet, batas bahan, lompatan jarak dan sela jari.
    bahan = np.where(np.isin(U.I, [NO[x] for x in ("bibir", "mulut", "gigi", "lidah", "mata")]), 1, U.I)
    kabur = np.stack([cv2.GaussianBlur((bahan == i).astype(np.float32), (0, 0), max(1, u * .009)) for i in np.unique(bahan)], 0).argmax(0)
    tepi_ = np.zeros_like(kabur, bool)
    tepi_[:-1] |= kabur[:-1] != kabur[1:]
    tepi_[:, :-1] |= kabur[:, :-1] != kabur[:, 1:]
    lompat = cv2.morphologyEx(U.lompat(.10), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    jarak = cv2.dilate(tepi_.astype(np.uint8), np.ones((9, 9)))
    peta = tepi_.astype(np.uint8) | (lompat & (1 - jarak)) | (U.sela_jari() > .5).astype(np.uint8)
    lin = telusur(tulang(peta), u * .05)
    halus_ada = cv2.GaussianBlur(np.where(U.I > 0, 24 - np.clip(U.Z, 0, 24) + 8, 0).astype(np.float32), (0, 0), u * .02)
    gx, gy = cv2.Sobel(halus_ada, cv2.CV_32F, 1, 0), cv2.Sobel(halus_ada, cv2.CV_32F, 0, 1)
    def luar(x, y):
        v = -np.array([gx[int(y), int(x)], gy[int(y), int(x)]])
        return v / (np.linalg.norm(v) + 1e-6)
    garis(k, lin, u * .024, m2, rng, hitam, bn=bn + 60, tol=u * .007, luar=luar)
    if wajah and U.data["garis"]:
        gambar_wajah(k, U, c, siluet, bn)
