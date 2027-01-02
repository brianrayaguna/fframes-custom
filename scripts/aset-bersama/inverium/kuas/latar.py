"""Latar dalam ruang: bangunan, pasar, kapal, langit dan orang kecil memakai kamera tokoh.

Satuan dan sumbu sama dengan `blender/manusia.py`: y ke atas, z ke kamera semula, tinggi orang
sekitar 16,5 dan telapak kaki di y = LANTAI. Setiap bidang mendapat satu nada dari arah matahari,
tepi berbutir, lalu gosokan kering. Urutan panggilan adalah urutan lukis: jauh dahulu."""
import math

import cv2
import numpy as np
import skia

from kuas import Kanvas, S, campur, jalur, rgb
from serat import butir, halus, kotak, raster, tangga, tekanan, tepi

LANTAI = -8.3


def satuan(v):
    v = np.asarray(v, float)
    return v / (np.linalg.norm(v) + 1e-9)


class Kamera:
    """Kamera yang sama untuk latar dan tokoh. `skala` dalam piksel kanvas per satuan di titik tuju."""

    def __init__(s, tuju=(0, 3, 0), skala=60, jarak=45, dongak=4, ukuran=(1920, 1080)):
        s.tuju, s.skala, s.jarak, s.dongak, s.ukuran = np.array(tuju, float), skala, jarak, dongak, ukuran
        e = math.radians(dongak)
        s.pos = s.tuju + np.array([0, math.sin(e), math.cos(e)]) * jarak
        s.depan = -satuan(s.pos - s.tuju)
        s.kanan = satuan(np.cross(s.depan, (0, 1, 0)))
        s.atas = np.cross(s.kanan, s.depan)

    def titik(s, v):
        """Titik dunia ke kanvas."""
        d = np.atleast_2d(np.asarray(v, float)) - s.pos
        z = np.maximum(d @ s.depan, .5)
        w, h = s.ukuran
        return np.stack([w / 2 + d @ s.kanan / z * s.jarak * s.skala, h / 2 - d @ s.atas / z * s.jarak * s.skala], 1)

    def dalam(s, v):
        return float((np.mean(np.atleast_2d(v), 0) - s.pos) @ s.depan)

    def besar(s, v):
        """Piksel kanvas per satuan pada titik dunia `v`."""
        return s.skala * s.jarak / max(.5, s.dalam(v))

    @property
    def cakrawala(s):
        """Tinggi garis mata di kanvas."""
        return s.ukuran[1] / 2 + math.tan(math.radians(-s.dongak)) * s.jarak * s.skala

    def bidikan(s, nama, tokoh, letak=(0, 0, 0), **k):
        """Masukan `manusia.py` untuk tokoh yang berdiri di `letak`. Perspektifnya sama dengan latar."""
        return dict(nama=nama, tokoh=tokoh, ukuran=[round(x * S) for x in s.ukuran], skala=s.skala * S,
                    jarak=s.jarak, dongak=s.dongak, tuju=(s.tuju - np.array(letak, float)).tolist(), **k)


class Latar:
    def __init__(s, kamera, matahari=(.6, .7, .4), teduh="#3a1640", hangat="#ffd089", udara=None, kabut=(40, 160), benih=3, warna=None):
        """`udara` adalah warna jarak jauh; `kabut` adalah jarak mulai dan jarak penuh."""
        s.kam, s.sun, s.teduh, s.hangat, s.udara, s.kabut = kamera, satuan(matahari), teduh, hangat, udara, kabut
        s.k = Kanvas(*kamera.ukuran, latar=warna)
        s.rng, s.bn = np.random.default_rng(benih), benih
        s.no = 0

    # ---- dasar
    def nada(s, warna, n, z):
        """Warna bidang menurut arah matahari, lalu dipudarkan menurut jarak. Memberi (isi, gosok)."""
        t = tangga(warna, s.teduh, s.hangat, (.8, .58))
        d = satuan(n) @ s.sun
        i = 0 if d > .72 else 1 if d > .25 else 2 if d > -.25 else 3
        isi, sisir = t[i], t[max(0, i - 1)] if i else campur(t[0], s.hangat, .35)
        if s.udara is not None:
            f = float(np.clip((z - s.kabut[0]) / (s.kabut[1] - s.kabut[0]), 0, 1)) * .88
            isi, sisir = campur(isi, s.udara, f), campur(sisir, s.udara, f)
        return isi, sisir

    def topeng(s, poligon, lengkung=False):
        """Satu topeng dari banyak poligon kanvas. `lengkung` melewatkan kurva pada semua titik."""
        pa = s._jalur(poligon, lengkung)
        return s.k.topeng_halus(pa)

    def _jalur(s, poligon, lengkung):
        pa = skia.Path()
        for p in poligon:
            if lengkung:
                pa.addPath(jalur([tuple(map(float, q)) for q in p]))
                continue
            pa.addPoly([skia.Point(float(x) * S, float(y) * S) for x, y in p], True)
        pa.setFillType(skia.PathFillType.kWinding)
        return pa

    def isi(s, poligon, warna, sisir=None, arah=None, kering=.5, lebar=1.6, kuat=1., alfa=1., klip=None, lengkung=False):
        """Bidang layar: warna rata, tepi berbutir, gosokan kering searah `arah`. Memberi topengnya."""
        s.no += 1
        # Raster dan tepi dihitung hanya di kotak bentuk. Adegan padat berisi ratusan bidang.
        if not len(poligon):
            return np.zeros((s.k.h, s.k.w), np.float32)
        pa = s._jalur(poligon, lengkung)
        r, pg = pa.getBounds(), math.ceil(lebar * 4) + 6
        x0, y0 = max(0, math.floor(r.left()) - pg), max(0, math.floor(r.top()) - pg)
        x1, y1 = min(s.k.w, math.ceil(r.right()) + pg), min(s.k.h, math.ceil(r.bottom()) + pg)
        m = np.zeros((s.k.h, s.k.w), np.float32)
        if x1 <= x0 or y1 <= y0:
            return m
        im = np.zeros((y1 - y0, x1 - x0), np.uint8)
        sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(x1 - x0, y1 - y0), im, x1 - x0)
        c = sf.getCanvas()
        c.translate(-x0, -y0)
        c.drawPath(pa, skia.Paint(AntiAlias=True))
        del c, sf
        t = tepi(im.astype(np.float32) / 255, lebar, kering, .8, s.bn + s.no % 23)
        q = (slice(y0, y1), slice(x0, x1))
        if klip is not None:
            t *= klip[q]
        m[q] = t
        a, d = t[..., None] * alfa, s.k.a[q]
        d *= 1 - a
        d[..., :3] += rgb(warna) * a
        d[..., 3:] += a
        if sisir is not None:
            s.gosok(m, sisir, arah, kuat * alfa)
        return m

    def gosok(s, m, warna, arah=None, kuat=1., skala=170):
        """Krayon kering: pigmen tertinggal di puncak serat dan berkumpul dalam sapuan besar."""
        q = kotak(m)
        if q is None:
            return
        h, w = m[q].shape
        geser = (q[0].start, q[1].start)
        g = butir(h, w, 3.2, 7 if arah is not None else 1, arah or 0, geser, s.bn + s.no % 7)
        p = tekanan(h, w, skala, geser, s.bn + s.no % 11)
        o = np.zeros_like(m)
        o[q] = m[q] * halus(0, .12, .62 * kuat * halus(.66, .98, p) - g)
        # Acuan hampir rata di bidang besar: gosokan hanya selisih nada kecil dan berkumpul di sebagian tempat.
        s.k.isi_rata(o, warna, .5)

    def _arah(s, a, b):
        p = s.kam.titik([a, b])
        return math.degrees(math.atan2(*(p[1] - p[0])[::-1]))

    # ---- bidang dunia
    def bidang(s, titik, warna, n=None, serat=None, **k):
        """Poligon dunia. Normal dihitung dari titik; `serat` adalah arah dunia untuk gosokan."""
        v = np.array(titik, float)
        if n is None:
            n = satuan(np.cross(v[1] - v[0], v[2] - v[0]))
        if n @ (s.kam.pos - v.mean(0)) < 0:
            n = -n
        isi, sisir = s.nada(warna, n, s.kam.dalam(v))
        a = s._arah(v.mean(0), v.mean(0) + np.array(serat, float)) if serat is not None else s._arah(v[0], v[1])
        return s.isi([s.kam.titik(v)], isi, sisir, a, **k)

    def balok(s, pusat, ukuran, warna, hadap=0., papan=0, garis=None):
        """Balok dengan hanya sisi yang terlihat. `papan` membagi sisi tegak menjadi papan mendatar."""
        a = math.radians(hadap)
        R = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
        c, u = np.array(pusat, float), np.array(ukuran, float) / 2
        sisi = []
        for i in range(3):
            for t in (-1, 1):
                n = np.zeros(3)
                n[i] = t
                j, l = (i + 1) % 3, (i + 2) % 3
                P = []
                for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                    q = n * u
                    q[j], q[l] = x * u[j], y * u[l]
                    P.append(c + R @ q)
                sisi.append((R @ n, np.array(P)))
        for n, P in sisi:
            if n @ (s.kam.pos - P.mean(0)) <= 0:
                continue
            s.bidang(P, warna, n, serat=R @ ((1, 0, 0) if abs(n @ (R @ (1, 0, 0))) < .5 else (0, 0, 1)))
            if papan and abs(n[1]) < .5:
                s._alur(P, papan, warna, n, garis)

    def _alur(s, P, jumlah, warna, n, garis):
        """Sela papan: garis tipis gelap dengan beberapa bagian terputus."""
        y0, y1 = P[:, 1].min(), P[:, 1].max()
        kiri, kanan = P[np.argmin(s.kam.titik(P)[:, 0])], P[np.argmax(s.kam.titik(P)[:, 0])]
        w = s.nada(warna, n, s.kam.dalam(P))[0] * .55 + rgb(s.teduh) * .1 if garis is None else rgb(garis)
        L = []
        for i in range(1, jumlah):
            y = y0 + (y1 - y0) * i / jumlah
            a, b = np.array([kiri[0], y, kiri[2]]), np.array([kanan[0], y, kanan[2]])
            t0 = s.rng.uniform(0, .12)
            p = s.kam.titik([a + (b - a) * t for t in (t0, .5, 1 - s.rng.uniform(0, .12))])
            L.append(([tuple(x) for x in p], max(1.1, s.kam.besar(P) * .1), w))
        s.k.goresan(L, None, .4, s.bn)

    def putaran(s, pusat, profil, warna, n=20):
        """Guci, tong, tiang: profil (jari-jari, tinggi) diputar; nadanya tiga pita tegak."""
        c = np.array(pusat, float)
        mata = math.atan2(*(s.kam.pos - c)[[2, 0]])
        sisi = mata - math.pi / 2, mata + math.pi / 2
        garis = lambda a: s.kam.titik([c + [r * math.cos(a), y, r * math.sin(a)] for r, y in profil])
        luar = np.vstack([garis(sisi[0]), garis(sisi[1])[::-1]])
        t = tangga(warna, s.teduh, s.hangat, (.8, .58))
        z = s.kam.dalam(c)
        w = lambda x: campur(x, s.udara, float(np.clip((z - s.kabut[0]) / (s.kabut[1] - s.kabut[0]), 0, 1)) * .88) if s.udara is not None else x
        m = s.isi([luar], w(t[1]))
        d = math.atan2(s.sun[2], s.sun[0])
        for a, b, x in ((.95, 3.2, 2), (1.75, 3.2, 3), (-.35, .3, 0)):
            # Batas pita adalah sudut dari matahari, dipotong pada sisi yang terlihat.
            for arah in (1, -1) if a > 0 else (1,):
                u0, u1 = sorted((d + a * arah, d + b * arah))
                for putar in (-math.tau, 0, math.tau):
                    p, q = max(u0 + putar, sisi[0]), min(u1 + putar, sisi[1])
                    if q - p > .08:
                        s.isi([np.vstack([garis(p), garis(q)[::-1]])], w(t[x]), klip=m, kering=.8)
        # Mulut wadah terlihat bila kamera lebih tinggi.
        r, y = profil[-1]
        if r > .1 and s.kam.pos[1] > c[1] + y:
            s.isi([s.kam.titik([c + [r * .86 * math.cos(a), y, r * .86 * math.sin(a)] for a in np.linspace(0, math.tau, n, False)])], w(t[3]))

    def bayangan(s, titik, tinggi, alfa=.72, warna=None):
        """Bayangan jatuh di lantai dari tapak (x, z) setinggi `tinggi`."""
        g = -s.sun / max(.18, s.sun[1])
        a = np.array([[x, LANTAI, z] for x, z in titik], float)
        b = a + g * tinggi
        b[:, 1] = LANTAI
        m = cv2.convexHull(np.float32(s.kam.titik(np.vstack([a, b]))))[:, 0]
        s.isi([m], warna if warna is not None else campur(s.teduh, "#100818", .35), alfa=alfa, kering=.9)

    # ---- bagian bangunan
    def rumah(s, pusat, ukuran, warna, atap=None, hadap=0., jendela=(3, 2), bata=.0, kusen="#4a2b2a", lampu=0., cahaya="#ffc45e"):
        """Dinding, kosen, jendela dan atap pelana. `pusat` adalah tengah tapak; `lampu` adalah bagian jendela yang menyala."""
        x, _, z = pusat
        w, h, d = ukuran
        y0 = pusat[1]
        a = math.radians(hadap)
        kn, dp = np.array([math.cos(a), 0, -math.sin(a)]), np.array([math.sin(a), 0, math.cos(a)])
        c = np.array([x, y0, z], float)
        s.balok(c + [0, h / 2, 0], (w, h, d), warna, hadap)
        muka = [(dp, kn, w, d / 2)]
        for t in (1, -1):
            if (kn * t) @ (s.kam.pos - (c + kn * t * w / 2)) > 0:
                muka.append((kn * t, -dp * t, d, w / 2))
        for n, r, lebar, maju in muka:
            if n @ (s.kam.pos - (c + n * maju)) <= 0:
                continue
            P = lambda u, v, l=.0: c + n * (maju + l) + r * u + np.array([0, v, 0])
            if bata:
                B = []
                for v in np.arange(.4, h - .4, bata):
                    for u in np.arange(-lebar / 2 + .5, lebar / 2 - 1.2, bata * 2.3):
                        if s.rng.random() < .07:
                            u += s.rng.uniform(0, .5)
                            B.append(s.kam.titik([P(u, v), P(u + bata * 1.7, v), P(u + bata * 1.7, v + bata * .72), P(u, v + bata * .72)]))
                if B:
                    isi, sisir = s.nada(warna, n, s.kam.dalam(c))
                    s.isi(B, campur(isi, s.teduh, .28))
            nx, ny = jendela
            nx = max(1, round(nx * lebar / w))
            dalam, _ = s.nada("#2a2038", (0, -1, 0), s.kam.dalam(c))
            kus, _ = s.nada(kusen, n, s.kam.dalam(c))
            terang, _ = s.nada(warna, s.sun, s.kam.dalam(c))
            gelap, bingkai_, ambang, teduh = [], [], [], []
            lw, lh = min(lebar / nx * .42, 2.6), min(h / (ny + .3) * .5, 3.6)
            for j in range(ny):
                for i in range(nx):
                    u, v = (i + .5) / nx * lebar - lebar / 2, h * (j + .62) / (ny + .25)
                    K = lambda e, b=0., t=0.: s.kam.titik([P(u - lw / 2 - e, v - lh / 2 - e - b), P(u + lw / 2 + e, v - lh / 2 - e - b), P(u + lw / 2 + e, v + lh / 2 + e + t), P(u - lw / 2 - e, v + lh / 2 + e + t)])
                    bingkai_.append(K(.22))
                    gelap.append(K(0))
                    ambang.append(s.kam.titik([P(u - lw / 2 - .5, v - lh / 2 - .5, .3), P(u + lw / 2 + .5, v - lh / 2 - .5, .3), P(u + lw / 2 + .5, v - lh / 2 - .15, .3), P(u - lw / 2 - .5, v - lh / 2 - .15, .3)]))
                    g = s.sun - n * (s.sun @ n)
                    g = np.array([g @ r, g[1]]) * -.9
                    teduh.append(s.kam.titik([P(u - lw / 2, v + lh / 2), P(u + lw / 2, v + lh / 2), P(u + lw / 2 + g[0], v - lh / 2 - 1.3), P(u - lw / 2 + g[0], v - lh / 2 - 1.3)]) if g[1] < 0 and n @ s.sun > .1 else None)
            isi, _ = s.nada(warna, n, s.kam.dalam(c))
            td = [t for t in teduh if t is not None]
            if td:
                s.isi(td, campur(isi, s.teduh, .38), kering=.8)
            s.isi(bingkai_, kus)
            nyala = s.rng.random(len(gelap)) < lampu
            s.isi([p for p, y in zip(gelap, nyala) if not y], dalam)
            for p in (p for p, y in zip(gelap, nyala) if y):
                # Cahaya paling terang di bawah; palang dan tirai memberi skala.
                m = s.isi([p], cahaya, campur(cahaya, "#fffbe0", .6), 90, kering=.3)
                (xa, ya), (xb, _), (_, yc) = p[0], p[1], p[2]
                s.isi([[(xa, yc), ((xa + xb) / 2, yc), (xa + (xb - xa) * .2, yc + (ya - yc) * .55), (xa, ya)]], campur(cahaya, "#a8431f", .55), klip=m)
                s.isi([[(xa, (ya + yc) / 2 - 1.5), (xb, (ya + yc) / 2 - 1.5), (xb, (ya + yc) / 2 + 1.5), (xa, (ya + yc) / 2 + 1.5)]], kus, klip=m)
            s.isi(ambang, terang)
        if atap:
            s.atap(c + [0, h, 0], (w + 1.4, d + 1.4), h * .32, atap, kn, dp)

    def atap(s, c, ukuran, tinggi, warna, kn, dp, baris=5):
        """Atap pelana dengan baris genteng; bubungan sejajar `kn`."""
        w, d = ukuran[0] / 2, ukuran[1] / 2
        y = np.array([0, tinggi, 0])
        for t in (1, -1):
            # Segitiga samping.
            n = kn * t
            if n @ (s.kam.pos - (c + n * w)) > 0:
                s.bidang([c + n * w - dp * d, c + n * w + dp * d, c + n * w + y], warna, n)
        for t in (-1, 1):
            A, B = c - kn * w + dp * d * t, c + kn * w + dp * d * t
            n = satuan(np.array([0, d, 0]) + dp * t * tinggi)
            if n @ (s.kam.pos - (A + B) / 2) <= 0:
                continue
            C, D_ = c + kn * w + y, c - kn * w + y
            s.bidang([A, B, C, D_], warna, n, serat=D_ - A)
            isi, _ = s.nada(warna, n, s.kam.dalam(c))
            gelap, L, ub = campur(isi, s.teduh, .42), [], max(1.2, s.kam.besar(c) * .13)
            for i in range(baris + 1):
                f = i / baris
                a, b = A + (D_ - A) * f, B + (C - B) * f
                p = s.kam.titik([a + (b - a) * u + [0, s.rng.normal(0, .07), 0] for u in np.linspace(0, 1, 9)])
                L.append(([tuple(x) for x in p], lambda _, l=ub * (1.5 if i == 0 else 1): l, gelap))
                if i < baris:
                    for u in np.arange(s.rng.uniform(0, .03), 1, .9 / max(1, 2 * w) * 1.4):
                        if s.rng.random() < .55:
                            q0, q1 = a + (b - a) * u, a + (b - a) * u + (D_ - A) / baris * s.rng.uniform(.5, .95)
                            p = s.kam.titik([q0, (q0 + q1) / 2, q1])
                            L.append(([tuple(x) for x in p], ub * .7, gelap))
            s.k.goresan(L, None, .3, s.bn)

    def tenda(s, pusat, lebar, dalam, tinggi, warna, warna2="#efe2c4", lajur=6, hadap=0., turun=1.6, isi=None):
        """Lapak: tiang, meja, atap kain bergaris yang melendut dan rumbai depan."""
        a = math.radians(hadap)
        kn, dp = np.array([math.cos(a), 0, -math.sin(a)]), np.array([math.sin(a), 0, math.cos(a)])
        c, y = np.array(pusat, float), np.array([0, 1., 0])
        P = lambda u, v, t: c + kn * u * lebar / 2 + dp * v * dalam / 2 + y * t
        for u in (-1, 1):
            s.balok(P(u, -1, tinggi / 2 + turun / 2), (.45, tinggi + turun, .45), "#6a4630", hadap)
        s.balok(c + y * 1.9, (lebar * .96, 3.8, dalam * .8), "#7a5236", hadap, papan=4)
        if isi:
            isi(s, lambda u, v: P(u * .9, v * .7, 3.8))
        for u in (-1, 1):
            s.balok(P(u, 1, tinggi / 2), (.45, tinggi, .45), "#8a5d3c", hadap)
        for i in range(lajur):
            u0, u1 = -1.08 + 2.16 * i / lajur, -1.08 + 2.16 * (i + 1) / lajur
            w = warna if i % 2 == 0 else warna2
            v = np.linspace(-1.05, 1.22, 7)
            lend = lambda t: tinggi + turun * (1 - (t + 1.05) / 2.27) - .55 * math.sin(math.pi * (t + 1.05) / 2.27)
            pg = [P(u0, t, lend(t)) for t in v] + [P(u1, t, lend(t)) for t in v[::-1]]
            n = satuan(y * 1.6 + dp * .7)
            warna_i, sisir = s.nada(w, n if n @ (s.kam.pos - c - y * tinggi) > 0 else -n, s.kam.dalam(c))
            s.isi([s.kam.titik(pg)], warna_i, sisir, s._arah(pg[0], pg[6]))
            um = (u0 + u1) / 2
            bw, _ = s.nada(w, dp, s.kam.dalam(c))
            t0 = lend(1.22)
            s.isi([s.kam.titik([P(u0, 1.22, t0), P(u1, 1.22, t0), P(u1, 1.24, t0 - .8), P(um + (u1 - um) * .5, 1.24, t0 - 1.15), P(um, 1.24, t0 - 1.25), P(um - (u1 - um) * .5, 1.24, t0 - 1.15), P(u0, 1.24, t0 - .8)])], campur(bw, s.teduh, .15))

    def lantai(s, warna, z0=-120, z1=30, x=120, batu=0, gelap=None):
        """Tanah dengan sapuan mendatar dan batu yang mengecil menurut perspektif."""
        p = s.kam.titik([(-x, LANTAI, z0), (x, LANTAI, z0), (x, LANTAI, min(z1, s.kam.pos[2] - 2)), (-x, LANTAI, min(z1, s.kam.pos[2] - 2))])
        p[2:, 1] = np.maximum(p[2:, 1], s.kam.ukuran[1] + 20)
        t = tangga(warna, s.teduh, s.hangat, (.8, .58))
        m = s.isi([p], t[1], t[0], 0, kuat=1.1)
        s.gosok(m, t[2], 0, 1.1, 260)
        K = []
        for _ in range(batu):
            z = s.kam.pos[2] - 6 - 90 * s.rng.random() ** 1.6
            u, r = s.rng.uniform(-45, 45), s.rng.uniform(.3, 1.1)
            K.append(s.kam.titik([(u + math.cos(a) * r * s.rng.uniform(.75, 1.1), LANTAI, z + math.sin(a) * r * s.rng.uniform(.6, .9)) for a in np.linspace(0, math.tau, 7, False)]))
        if K:
            s.isi(K[::2], gelap if gelap is not None else t[2])
            s.isi(K[1::2], t[0])
        return m

    def kapal(s, pusat, panjang, warna="#5b3a34", layar="#e9d8b4", hadap=0., tiang=3):
        """Kapal layar dari samping: lambung, tiang, layar menggembung dan tali."""
        a = math.radians(hadap)
        kn, y = np.array([math.cos(a), 0, -math.sin(a)]), np.array([0, 1., 0])
        c, l = np.array(pusat, float), panjang
        P = lambda u, v: c + kn * u * l / 2 + y * v * l
        n = satuan(np.cross(kn, y))
        s.bidang([P(-1, .17), P(-.8, .1), P(0, .07), P(.75, .1), P(1.1, .16), P(.86, -.02), P(-.86, -.03)], warna, n)
        isi, _ = s.nada(warna, n, s.kam.dalam(c))
        b = s.kam.besar(c)
        s.k.goresan([([tuple(x) for x in s.kam.titik([P(-.93, v), P(0, v - .035), P(.95, v)])], max(1.2, b * .16), campur(isi, s.teduh, .5)) for v in (.045, .075, .11)], None, .3, s.bn)
        L = []
        for i in range(tiang):
            u = -.55 + 1.1 * i / max(1, tiang - 1)
            t = .62 if i == tiang // 2 else .5
            L.append(([tuple(x) for x in s.kam.titik([P(u, .05), P(u, t / 2), P(u, t)])], lambda _, l=max(1.6, b * .28): l, campur(isi, s.teduh, .3)))
            for j, (v0, v1, w) in enumerate(((.12, .32, .24), (.34, .48, .19))):
                if v1 > t:
                    continue
                g = .05
                pg = [P(u - w, v0), P(u - w * .9 + g, (v0 + v1) / 2), P(u - w * .8, v1), P(u + w * .8, v1), P(u + w * .9 + g * 1.6, (v0 + v1) / 2), P(u + w, v0), P(u + g, v0 + .035)]
                m = s.bidang(pg, layar, satuan(n + y * .2), serat=y)
                td, _ = s.nada(layar, -s.sun, s.kam.dalam(c))
                s.isi([s.kam.titik([P(u - w, v0), P(u - w * .9 + g, (v0 + v1) / 2), P(u - w * .8, v1), P(u - w * .25, v1), P(u - w * .35 + g, (v0 + v1) / 2), P(u - w * .1, v0)])], td, klip=m, alfa=.8, kering=.9)
            L += [([tuple(x) for x in s.kam.titik([P(u, t), P((u + q) / 2, t * .52), P(q, .09)])], lambda _, l=max(1., b * .06): l, campur(isi, s.teduh, .4)) for q in (u - .42, u + .42)]
        s.k.goresan(L, None, .1, s.bn)

    # ---- alam
    def langit(s, atas, bawah, lapis=6):
        """Pita warna yang saling menggigit, bukan gradien halus."""
        H, W = s.kam.ukuran[1], s.kam.ukuran[0]
        hz = min(H, max(H * .25, s.kam.cakrawala + 30))
        s.isi([[(-9, -9), (W + 9, -9), (W + 9, H + 9), (-9, H + 9)]], atas)
        for i in range(1, lapis):
            y = hz * i / lapis
            p = [(x, y + math.sin(x / W * 5 + i * 1.7) * hz * .05 + s.rng.normal(0, hz * .012)) for x in np.linspace(-20, W + 20, 9)]
            m = s.isi([[*p, (W + 20, H + 9), (-20, H + 9)]], campur(atas, bawah, i / (lapis - 1)), lebar=9, kering=1.)
            s.gosok(m, campur(atas, bawah, max(0, i - 1) / (lapis - 1)), 4, .8, 320)

    def awan(s, x, y, w, h, terang="#fff1d6", dasar="#f0c9a8", teduh="#b98a9c", n=9):
        """Gumpalan bertumpuk: bayangan dahulu, lalu badan, lalu puncak ke arah matahari."""
        sx = np.sign(s.sun[0]) or 1
        L = []
        for i in range(n):
            t = (i + .5) / n * 2 - 1
            r = h * (.32 + .5 * (1 - t * t)) * s.rng.uniform(.75, 1.15)
            L.append((x + t * w * .5, y - r * .55, r * s.rng.uniform(1., 1.35), r))
        gumpal = lambda dx, dy, f: [[(a + dx * r + math.cos(q) * r * f, b + dy * r2 + math.sin(q) * r2 * f) for q in np.linspace(0, math.tau, 18, False)] for a, b, r, r2 in L]
        alas = [[(x - w * .62, y + h * .06), (x - w * .3, y - h * .12), (x + w * .3, y - h * .12), (x + w * .62, y + h * .06), (x, y + h * .12)]]
        m = s.isi(gumpal(0, 0, 1) + alas, teduh, lebar=3, kering=1.)
        m2 = s.isi(gumpal(sx * .12, -.16, .93), dasar, lebar=3, kering=1., klip=m)
        s.isi(gumpal(sx * .3, -.34, .66), terang, lebar=3, kering=1., klip=m2)

    def laut(s, warna, kilau="#ffe3a8", z0=-400, z1=-30):
        """Air dengan pita pantulan yang makin rapat ke cakrawala."""
        H, W = s.kam.ukuran[1], s.kam.ukuran[0]
        y0 = s.kam.cakrawala
        y1 = float(s.kam.titik([(0, LANTAI, z1)])[0, 1])
        t = tangga(warna, s.teduh, s.hangat, (.84, .66))
        m = s.isi([[(-9, y0), (W + 9, y0), (W + 9, y1), (-9, y1)]], t[1], t[0], 0)
        L = []
        sx = W * (.5 + .35 * s.sun[0])
        for _ in range(170):
            f = s.rng.random() ** 1.5
            y = y0 + (y1 - y0) * f
            dekat = s.rng.random() < .5
            x = s.rng.normal(sx, W * (.05 + .1 * f)) if dekat else s.rng.uniform(0, W)
            l = (10 + 90 * f) * s.rng.uniform(.5, 1.3)
            L.append(([(x - l, y), (x, y + s.rng.normal(0, 1 + 2 * f)), (x + l, y)], 1.5 + 6 * f, kilau if dekat else t[2]))
        s.k.goresan(L, m, .5, s.bn)

    def palem(s, pusat, tinggi, warna="#2f5a44", batang="#6b4632", miring=1.5):
        """Nyiur: batang melengkung dan daun yang helaiannya terpisah di ujung."""
        c = np.array(pusat, float)
        p = s.kam.titik([c + [miring * t * t, tinggi * t, 0] for t in np.linspace(0, 1, 5)])
        b = s.kam.besar(c)
        bt, _ = s.nada(batang, (s.sun[0], 0, .6), s.kam.dalam(c))
        s.k.goresan([([tuple(x) for x in p], lambda t: b * (.75 - .35 * t), bt)], None, .05, s.bn)
        ujung, D, T = p[-1], [], []
        daun, terang = s.nada(warna, (0, 0, 1), s.kam.dalam(c))
        for i, a in enumerate(np.linspace(-.25, math.pi + .25, 9)):
            r = b * tinggi * s.rng.uniform(.3, .42)
            d = np.array([math.cos(a), -math.sin(a) * .7])
            tulang = [ujung + d * r * t + [0, r * .62 * t * t] for t in np.linspace(0, 1, 7)]
            atas, bawah = [], []
            for j, q in enumerate(tulang):
                l = r * .17 * math.sin(.35 + 2.5 * j / 6)
                atas.append(q - [0, l * .45])
                bawah += [q + [d[0] * l * .3, l * s.rng.uniform(.8, 1.3)], q + [d[0] * l * .5, l * .2]]
            (T if d[0] * s.sun[0] > .2 else D).append([*atas, *bawah[::-1]])
        s.isi(D, daun)
        s.isi(T, terang)

    # ---- pengisi
    def orang(s, letak, warna, kepala="#2a1a24", kulit="#b9713f", tinggi=16., hadap=1, gaya=0, sabuk=None):
        """Orang kecil untuk kerumunan: pakaian, dua lengan, kepala dan tutup kepala.

        `hadap` -1 kiri atau 1 kanan. `gaya` memilih tutup kepala (sisa bagi 4) dan sikap lengan
        (hasil bagi 4, sisa bagi 4): bersedekap, menunjuk, memikul, bertolak pinggang."""
        c = np.array([letak[0], LANTAI, letak[1]], float)
        b, (x, y) = s.kam.besar(c), s.kam.titik([c])[0]
        z, h, sx = s.kam.dalam(c), tinggi * b, np.sign(s.sun[0]) or 1
        lb, cd = h * s.rng.uniform(.105, .15), h * s.rng.uniform(-.015, .035) * hadap
        P = lambda u, v: (x + u * lb + cd * v * v, y - v * h)
        def dua(w):
            return s.nada(w, (sx, .5, .6), z)[0], s.nada(w, (-sx, -.3, .2), z)[0]
        isi, gelap = dua(warna)
        kl, kg = dua(kulit)
        kp, kt = s.nada(kepala, (0, .6, .6), z)
        teduh = lambda m: s.isi([[P(-sx * 2.6, -.1), P(-sx * 2.6, 1.), P(-sx * .1, .9), P(-sx * .3, .7), P(sx * .1, .5), P(-sx * .3, .3), P(0, -.1)]], gelap, klip=m, lengkung=True)
        pendek = s.rng.random() < .45
        if pendek:
            for u in (-.5, .5):
                s.isi([[P(u - .2, .2), P(u - .16, .02), P(u + hadap * .55, 0), P(u + .2, .05), P(u + .24, .2)]], kl if u * sx > 0 else kg, lengkung=True)
            ck, cg = dua(campur(warna, "#3a3050", .7))
            m = s.isi([[P(-.85, .45), P(-1., .15), P(-.15, .14), P(0, .3), P(.15, .14), P(1., .15), P(.85, .45)]], ck)
            s.isi([[P(-sx * 1.5, .1), P(-sx * 1.5, .5), P(0, .5), P(-sx * .35, .1)]], cg, klip=m)
        r = s.rng.uniform(.9, 1.3)
        bawah = .36 if pendek else .015
        L = s.isi([[P(-r, bawah), P(-.86, .5), P(-1., .72), P(-.72, .815), P(-.2, .85), P(.2, .85), P(.72, .815), P(1., .72), P(.86, .5), P(r, bawah), P(r * .3, bawah - .012), P(-r * .4, bawah + .008)]], isi, lengkung=True)
        teduh(L)
        if not pendek:
            s.k.goresan([([P(u * .5, .48), P(u * .75, .25), P(u, .03)], h * .008, gelap) for u in (-.55, -.1, .35, .7)], L, .3, s.bn)
        if sabuk or s.rng.random() < .5:
            v, w = s.rng.uniform(.47, .53), sabuk or campur(warna, ("#e0b060", "#2a1a30", "#a83a34")[int(s.rng.integers(3))], .75)
            s.isi([[P(-.95, v), P(.95, v - .008), P(.95, v + .026), P(-.95, v + .034)]], dua(w)[0], klip=L)
        R = h * .062
        kx, ky = P(0, .9)
        kx += hadap * R * .15
        ling = lambda X, Y, rx, ry, a0=0, a1=math.tau, n=12: [(X + math.cos(a) * rx, Y + math.sin(a) * ry) for a in np.linspace(a0, a1, n, a1 - a0 < math.tau)]
        s.isi([[P(-.22, .8), P(-.2, .88), P(.2, .88), P(.22, .8)]], kg)
        # Kepala tiga perempat: dahi, hidung, dagu.
        mk = s.isi([[(kx - hadap * R * .8, ky - R * .5), (kx, ky - R * 1.15), (kx + hadap * R * .78, ky - R * .5), (kx + hadap * R * 1.05, ky + R * .12), (kx + hadap * R * .72, ky + R * .3), (kx + hadap * R * .5, ky + R * 1.05), (kx - hadap * R * .2, ky + R * .95), (kx - hadap * R * .75, ky + R * .3)]], kl, lengkung=True)
        s.isi([ling(kx - sx * R * .95, ky + R * .1, R * .95, R * 1.5)], kg, klip=mk)
        if R > 9:
            s.k.goresan([([(kx + hadap * R * .28, ky - R * .2), (kx + hadap * R * .5, ky - R * .26), (kx + hadap * R * .74, ky - R * .16)], R * .17, s.teduh)], mk, .1, s.bn)
        g = gaya % 4
        if g == 0:
            s.isi([ling(kx, ky - R * .78, R * 1.3, R * .62), ling(kx - hadap * R * .2, ky - R * 1.2, R * .95, R * .6)], kt)
            s.k.goresan([([(kx - R * 1.1, ky - R * .5), (kx, ky - R * .95), (kx + R * 1.1, ky - R * 1.)], R * .14, kp)], None, .1, s.bn)
        elif g == 1:
            m = s.isi([[(kx - R * 2.3, ky - R * .3, 1), (kx - R * .9, ky - R * 1.3), (kx, ky - R * 2., 1), (kx + R * .9, ky - R * 1.3), (kx + R * 2.3, ky - R * .3, 1), (kx, ky - R * .08)]], kt, lengkung=True)
            s.isi([[(kx, ky - R * 2.1), (kx - sx * R * .5, ky), (kx - sx * R * 2.6, ky)]], s.nada(kepala, (-sx, -.3, .2), z)[0], klip=m)
        elif g == 2:
            s.isi([[(kx + hadap * R * .75, ky - R * .8), (kx, ky - R * 1.4), (kx - hadap * R * 1.05, ky - R * .7), (kx - hadap * R * 1.2, ky + R * .9), P(-hadap * .9, .72), P(0, .7), (kx - hadap * R * .1, ky + R * .9), (kx - hadap * R * .2, ky - R * .3)]], kt, lengkung=True)
        else:
            s.isi([[(kx + hadap * R * .8, ky - R * .55), (kx + hadap * R * .2, ky - R * 1.35), (kx - hadap * R * .9, ky - R * .9), (kx - hadap * R * .95, ky + R * .4), (kx - hadap * R * .4, ky + R * .25), (kx - hadap * R * .2, ky - R * .5)]], kp, lengkung=True)
        d = hadap
        sikap = {0: [[(d * .8, .76), (d * 1.15, .6), (d * .1, .6)], [(-d * .8, .76), (-d * 1.1, .6), (d * .3, .57)]],
                 1: [[(d * .7, .76), (d * 1.5, .72), (d * 2.5, .79)], [(-d * .85, .76), (-d * 1.2, .58), (-d * 1.05, .43)]],
                 2: [[(d * .8, .77), (d * 1.45, .72), (d * .85, .92)], [(-d * .8, .77), (-d * 1.45, .74), (-d * .75, .94)]],
                 3: [[(d * .85, .77), (d * 1.7, .62), (d * .9, .5)], [(-d * .85, .77), (-d * 1.65, .6), (-d * .85, .49)]]}[gaya // 4 % 4]
        if gaya // 4 % 4 == 2:
            s.isi([ling(kx, ky - R * 1.75, R * 2., R * .75)], dua("#b98a4f")[0])
        for i, p in enumerate(sikap[::-1]):
            s.k.goresan([([P(*q) for q in p], lambda t: h * (.064 - .02 * t), isi if p[1][0] * sx > 0 else gelap)], None, .03, s.bn)
            s.isi([ling(*P(*p[-1]), h * .02, h * .018, n=8)], kl, lengkung=True)

    def siluet(s, poligon, warna="#0c0710", tepi_cahaya=None):
        """Bentuk latar depan hampir hitam yang membingkai gambar. Koordinat kanvas."""
        return s._hitamkan(tepi(s.topeng(poligon), 2.4, .9, .8, s.bn), warna, tepi_cahaya)

    def depan(s, gambar, warna="#0c0710", tepi_cahaya=None):
        """Jalankan `gambar(latar)` lalu pakai hanya bentuk luarnya. Peti, guci, tenda dan orang
        menjadi pembingkai gelap tanpa perlu digambar ulang."""
        L = Latar(s.kam, s.sun, s.teduh, s.hangat, benih=s.bn + 1)
        gambar(L)
        return s._hitamkan(L.k.a[..., 3], warna, tepi_cahaya)

    def _hitamkan(s, m, warna, tepi_cahaya):
        s.k.isi_rata(m, warna)
        if tepi_cahaya:
            a = np.array([s.sun[0], -s.sun[1]]) * 5 * S
            g = cv2.warpAffine(m, np.float32([[1, 0, -a[0]], [0, 1, -a[1]]]), (s.k.w, s.k.h), borderMode=cv2.BORDER_REPLICATE)
            s.k.isi_rata(tepi(np.clip(m - g, 0, 1), 1.6, .8, .5, s.bn), tepi_cahaya)
        return m

    def berkas(s, asal, sasaran, warna="#ffe2a0", alfa=.28, n=4):
        """Berkas cahaya: kipas poligon dari `asal` ke deretan titik `sasaran` di kanvas."""
        (x0, y0), (xa, ya), (xb, yb) = asal, *sasaran
        t = np.sort(s.rng.uniform(0, 1, n * 2))
        pg = [[(x0 - 8, y0), (x0 + 8, y0), (xa + (xb - xa) * v, ya + (yb - ya) * v), (xa + (xb - xa) * u, ya + (yb - ya) * u)] for u, v in t.reshape(-1, 2)]
        m = tepi(s.topeng(pg), 5, 1., 2., s.bn)
        d = np.linspace(1, .35, s.k.h, dtype=np.float32)[:, None]
        s.k.isi_rata(m * d * (.75 + .25 * tekanan(s.k.h, s.k.w, 200, benih=s.bn)), warna, alfa)

    def tempel(s, gambar, bayang=None):
        """Letakkan kanvas tokoh. Bidikan dari `Kamera.bidikan` sudah pas tanpa digeser."""
        x, y = getattr(gambar, "asal", (0, 0))
        h, w = gambar.a.shape[:2]
        d = s.k.a[y:y + h, x:x + w]
        q = gambar.a[:d.shape[0], :d.shape[1]]
        d[:] = q + d * (1 - q[..., 3:])
