"""Langit, pepohonan, dedaunan dan tanah dengan cahaya dari kanan atas.

Pilih nama di ALAM pada daftar.py atau berikan nama gambar di baris perintah.
"""
import math
import numpy as np, skia
import lokasi
from tinta import *
A = lambda g, a, b: float(g.uniform(a, b))


class Kertas:
    def __init__(s, nama, w, h, dasar=None):
        s.nama, s.w, s.h = nama, w, h; s.f = skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(w, h)); s.c = s.f.getCanvas(); s.c.clear(warna(dasar) if dasar else 0)

    def simpan(s, jpg=False):
        im = s.f.makeImageSnapshot(); im.save(f"{lokasi.FILM}/{s.nama}.{'jpg' if jpg else 'png'}", skia.kJPEG if jpg else skia.kPNG, *([95] if jpg else []))


class klip:
    def __init__(s, c, q): s.c, s.q = c, q
    def __enter__(s): s.c.save(); s.c.clipPath(s.q, skia.ClipOp.kIntersect, True)
    def __exit__(s, *a): s.c.restore()


# ---------- palet ----------
SIANG_ = dict(tinta="#1a100b", daun=("#2b5136", "#457c3a", "#79ad41", "#c3d95c", "#f4f3a0"), kayu=("#4f3027", "#7d5039", "#a87650", "#e0b27c"))
MALAM_ = dict(tinta="#0a0c1c", daun=("#152f43", "#214e58", "#397868", "#74b394", "#d2f3dc"), kayu=("#232338", "#40384f", "#665570", "#a99bb6"))
DAUN = jalur("0,0! .22,-.17 .55,-.20 1,0! .60,.17 .24,.15")
TULANG = ubah(goresan([(2, 0), (50, -1.5), (94, 0)], 4.2, "b"), matriks(sx=.01))
ATAS = jalur("0,0! .22,-.17 .55,-.20 1,0! .55,-.03 .22,-.01")


def daun(c, x, y, p, sudut, w, atas, tinta, garis=.05, tulang=None):
    """Satu daun: garis luar, separuh terang, tulang daun."""
    m = matriks(x, y, sudut, p); q = ubah(DAUN, m)
    if garis: c.drawPath(q, cat(tinta, 1, garis=p * garis * 2))
    c.drawPath(q, cat(w))
    if atas: c.drawPath(ubah(ATAS, m), cat(atas))
    if tulang: c.drawPath(ubah(TULANG, m), cat(tulang, .85))


def kerangka(benih=4):
    """Gumpalan tajuk: (x, y, r, urutan). Digambar dari belakang ke depan. Pangkal batang di (0, 0), y ke atas negatif."""
    g = np.random.default_rng(benih); b = []
    for i in range(12):
        a = 2 * math.pi * i / 12 + A(g, -.14, .14)
        if math.sin(a) > .55 and abs(math.cos(a)) < .72: continue  # bawah tengah dibiarkan terbuka supaya cabang terlihat
        b.append((math.cos(a) * 800 * A(g, .86, 1.08), -1500 + math.sin(a) * 500 * A(g, .9, 1.08), A(g, 215, 320), math.sin(a) * .3))
    for i in range(7): a = 2 * math.pi * i / 7 + .4; b.append((math.cos(a) * 430, -1560 + math.sin(a) * 270, A(g, 235, 330), 1 + math.sin(a) * .3))
    b += [(-90, -1700, 310, 1.2), (330, -1350, 235, 1.7), (-390, -1290, 240, 1.75), (-10, -1330, 200, 1.6), (700, -1290, 190, 1.4), (-760, -1240, 180, 1.4)]
    return sorted(b, key=lambda q: q[3])


def gumpal(c, x, y, r, P, g, L):
    """Satu gumpalan: rumbai daun di tepi sebagai siluet, isi gelap, lalu daun bernada menurut arah cahaya."""
    D, T = P["daun"], P["tinta"]; n = int(2 * math.pi * r / (L * .40)); tepi = []
    for i in range(n):
        a = 2 * math.pi * i / n + A(g, -.08, .08); k = r * A(g, .80, .93); tepi.append((x + math.cos(a) * k, y + math.sin(a) * k * .94, L * A(g, .85, 1.25), math.degrees(a) + A(g, -38, 38) + 14 * math.cos(a), a))
    for q in tepi: c.drawPath(ubah(DAUN, matriks(q[0], q[1], q[3], q[2])), cat(T, 1, garis=L * .22))
    bulat = lingkar(x, y, r * .93, r * .88); c.drawPath(bulat, cat(T, 1, garis=L * .12))
    for px, py, p, s, a in tepi: t = math.cos(a) * .6 - math.sin(a) * .8; w = 0 if t < -.35 else 1 if t < .35 else 2; daun(c, px, py, p, s, D[w], D[min(w + 1, 3)] if t > -.6 else None, T, 0)
    c.drawPath(bulat, cat(D[0])); c.drawPath(lingkar(x + r * .13, y - r * .14, r * .78, r * .72), cat(campur(D[0], D[1], .6)))
    m = int(150 * (r / 300) ** 2 * (95 / L) ** 2); isi = []
    for _ in range(m):
        a, d = A(g, 0, 6.28), math.sqrt(g.random()) * .90; isi.append((math.cos(a) * d, math.sin(a) * d))
    isi.sort(key=lambda q: q[0] * .6 - q[1] * .8)  # sisi teduh dahulu, daun terang di atasnya
    for u, v in isi:
        t = u * .62 - v * .85 + A(g, -.20, .20); w = 0 if t < -.45 else 1 if t < .05 else 2 if t < .50 else 3; s = math.degrees(math.atan2(v, u)) * .75 + A(g, -45, 45) + 20
        daun(c, x + u * r, y + v * r * .94, L * A(g, .72, 1.12), s, D[w], D[min(w + 1, 4)] if w else None, T if w > 1 else campur(T, D[0], .35), .038 if w else .03, D[0] if w > 1 else None)


def batang(c, P):
    K, T = P["kayu"], P["tinta"]
    q = jalur("-250,22! -130,-40 -84,-170 -78,-380 -112,-560 -210,-720 -400,-860 -640,-960! -625,-1030! -390,-960 -210,-860 -120,-770! -150,-930 -190,-1100! -110,-1130! -60,-960 -20,-830! 20,-960 60,-1130! 140,-1120! 110,-960 90,-790! 190,-880 360,-990 560,-1060! 590,-990! 400,-880 220,-740 110,-570 92,-380 96,-190 140,-50 262,22! 130,4 60,36! 0,6 -80,38! -140,8")
    c.drawPath(q, cat(T, 1, garis=74)); c.drawPath(q, cat(K[1]))
    with klip(c, q):
        c.drawPath(kurang(q, ubah(q, matriks(-70, 0))), cat(K[2])); c.drawPath(kurang(q, ubah(q, matriks(62, 0))), cat(K[0])); g = np.random.default_rng(8)
        for i in range(44):  # kulit kayu: goresan patah yang mengikuti batang
            x, y, l = A(g, -110, 120), A(g, -900, 0), A(g, 70, 260); k = A(g, -9, 9); s = .16 * x
            c.drawPath(goresan([(x + s * .2, y), (x + k, y - l * .5), (x - k * .4, y - l)], A(g, 7, 19)), cat(T if i % 3 else K[0], A(g, .65, 1)))
            if i % 4 == 0: c.drawPath(goresan([(x + 13, y), (x + k + 13, y - l * .5), (x + 11, y - l * .9)], 8), cat(K[3], .8))
        for x, y, r in ((-16, -400, 34), (34, -190, 25)):  # mata kayu
            for j in range(4): c.drawPath(lingkar(x, y, r * (1 - j * .24) * .72, r * (1 - j * .24)), cat(T if j % 2 == 0 else K[1]))
        c.drawPath(kurang(q, ubah(q, matriks(-13, 7))), cat(K[3], .9)); c.drawRect(skia.Rect(-500, -1300, 500, -640), gradien((0, -1060), (0, -640), [(0, T, .85), (.45, T, .55), (1, T, 0)]))


def pohon(jenis="hijau", malam=True, W=2500, H=2560):
    """Pangkal batang berada di (W/2, H-90)."""
    P = MALAM_ if malam else SIANG_; k = Kertas("pohon_" + jenis, W, H); c = k.c; c.translate(W / 2, H - 90); g = np.random.default_rng(17); T = P["tinta"]
    batang(c, P); B = kerangka() if jenis != "ranting" else [(-650, -1010, 165, .2), (590, -1075, 170, .2), (-430, -905, 120, .3), (400, -925, 115, .3), (-150, -1185, 185, 1.1), (120, -1170, 160, 1.2), (-20, -1290, 130, .4)]; L = 92 if jenis != "rimbun" else 98
    if jenis == "rimbun": B = [(x * 1.07, -1500 + (y + 1500) * 1.05, r * 1.10, u) for x, y, r, u in B]
    for x, y, r, u in B:
        if u > .6:  # bayangan jatuh gumpalan depan ke gumpalan di belakangnya
            c.drawPath(lingkar(x - 34, y + 44, r * 1.03, r), cat(T, .42))
        gumpal(c, x, y, r, P, g, L)
    k.simpan()


# ---------- langit ----------
def _puf(X, Y, r, g, n_):
    """Tinggi gumpalan: kubah-kubah berjari-jari acak yang saling menutup, seperti kembang kol."""
    from scipy.spatial import cKDTree
    P = np.c_[g.uniform(X.min() - r, X.max() + r, n_), g.uniform(Y.min() - r, Y.max() + r, n_)]; R = r * g.uniform(.75, 1.25, n_); d, i = cKDTree(P).query(np.c_[X.ravel(), Y.ravel()], k=7, workers=2)
    v = np.sqrt(np.maximum(0, 1 - (d / R[i]) ** 2)); return (np.log(np.exp(v * 11).sum(1) - 6) / 11).reshape(X.shape)  # lipatan lembut, bukan patahan batu


def awan(c, x, y, w, h, N, benih=1, a=1.0, cahaya=(.62, .68, .40), miring=0.0):
    from scipy.ndimage import gaussian_filter
    """Kumulus sebagai medan tinggi: siluet menara bergumpal, cahaya dihitung dari lerengnya, lalu dipecah menjadi lima nada cat."""
    g = np.random.default_rng(benih); q = 1.5; nx, ny = int(w * 1.25 / q), int(h * 1.35 / q); X, Y = np.meshgrid(np.linspace(-w * .625, w * .625, nx), np.linspace(h * 1.2, -h * .15, ny))
    luas = lambda r: int(w * 1.3 * h * 1.4 / (r * r) * 1.05) + 4
    wx = sum(np.sin(X / h * k * 3.1 + g.uniform(0, 6)) * np.cos(Y / h * k * 2.7 + g.uniform(0, 6)) / k for k in (1, 2, 4)) * h * .035; U, V = X + wx, Y + wx * .7
    atas = np.zeros(nx); xs = X[0] / (w * .5)
    for i in range(5): m, l = g.uniform(-.55, .55), g.uniform(.26, .46); atas = np.maximum(atas, g.uniform(.5, 1) * np.clip(1 - np.abs((xs - m) / l / 1.5) ** 2.6, 0, 1))
    atas = (np.maximum(atas, .34 * np.sqrt(np.maximum(0, 1 - xs ** 2))) * np.clip((1.04 - np.abs(xs)) / .25, 0, 1)); atas = np.minimum(atas, .93) * h
    s = (.30, .155, .075, .036); p = [_puf(U, V, h * k, g, luas(h * k)) for k in s]
    f = np.minimum((atas[None] - Y) / (h * .30), 1) + (p[0] - .55) * .55 + (p[1] - .5) * .34 + (p[2] - .5) * .16 + (p[3] - .5) * .07; dasar = np.clip((Y + h * .02 + (p[1] - .5) * h * .05) / (h * .035), -1, 1); f = np.minimum(f, dasar)
    H = (p[0] * .20 + p[1] * .155 * .80 + p[2] * .075 * .22) * h + np.clip(f, 0, 1) * h * .13; H = gaussian_filter(H, h * .009 / q)
    gy, gx = np.gradient(H, q); L = np.array(cahaya) / np.linalg.norm(cahaya); k = 1 / np.sqrt(gx * gx + gy * gy + 1); t = (-gx * L[0] + gy * L[1] + L[2]) * k  # gy positif = naik ke bawah layar
    t = t * .56 + .22 + np.clip(Y / h, 0, 1) * .34 - .22 * np.exp(-(Y / (h * .16)) ** 2) + p[1] * .05; t = (t + np.roll(t, 1, 0) + np.roll(t, 1, 1) + np.roll(t, (1, 1), (0, 1))) / 4
    C = np.array([rgb(v) for v in N], float); o = np.broadcast_to(C[0], (*t.shape, 3)).copy()
    for i, amb in enumerate((.12, .34, .58, .80)): u = np.clip((t - amb) / .12 + .5, 0, 1)[..., None]; o += (C[i + 1] - o) * u
    al = np.clip(f / .030, 0, 1) * a * np.clip((1.22 - np.abs(xs)) / .16, 0, 1)[None]; tepi = np.clip(1 - f / .10, 0, 1) * np.clip((gx * -L[0] + gy * L[1]) * 1.2 + .1, 0, 1); o += (C[4] - o) * (tepi * .8)[..., None]
    im = np.dstack([o * al[..., None], al * 255]).clip(0, 255).astype(np.uint8); im = skia.Image.fromarray(np.ascontiguousarray(im), colorType=skia.kRGBA_8888_ColorType)
    c.save(); c.translate(x, y); c.rotate(miring); c.drawImageRect(im, skia.Rect(-w * .625, -h * 1.2, w * .625, h * .15), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    for i in range(12):  # sapuan kabut memecah alas yang rata
        d = A(g, -.60, .42); l = w * A(g, .08, .30); yy = A(g, -.02, .055) * h; c.drawPath(goresan([(d * w, yy), (d * w + l * .5, yy + A(g, -5, 5)), (d * w + l, yy + A(g, -4, 4))], h * A(g, .010, .034)), cat(N[int(g.integers(0, 3))], A(g, .4, .9) * a))
    c.restore()


def cirus(c, g, n, x0, x1, y0, y1, w, a=(.15, .5), miring=-.05):
    for _ in range(n):
        x, y, l = A(g, x0, x1), A(g, y0, y1), A(g, 180, 900); b = A(g, -26, 26)
        for j in range(int(A(g, 2, 6))): d = A(g, -40, 40); c.drawPath(goresan([(x + d, y + j * 10), (x + l * .5 + d, y + j * 10 + b + l * miring * .5), (x + l + d * 2, y + j * 10 + l * miring)], A(g, 3, 13)), cat(w, A(g, *a)))


LX, LY, UF = 4600, 2700, 1900  # ukuran langit dan letak garis cakrawala


def bintang(c, x, y, r, w="#ffffff", sinar=True):
    c.drawCircle(x, y, r * 5, pancar((x, y), r * 5, [(0, w, .38), (1, w, 0)], skia.BlendMode.kScreen)); c.drawPath(lingkar(x, y, r), cat(w))
    if sinar:
        for a, l in ((0, 5.6), (90, 7.2)): c.drawPath(ubah(goresan([(-r * l, 0), (0, 0), (r * l, 0)], r * .9), matriks(x, y, a)), cat(w, .95))


def langit_malam():
    k = Kertas("langit_malam", LX, LY); c = k.c; g = np.random.default_rng(7)
    c.drawRect(skia.Rect(0, 0, LX, LY), gradien((0, 0), (0, UF), [(0, "#0b1038", 1), (.28, "#16235c", 1), (.55, "#294a8c", 1), (.78, "#4c86b4", 1), (.93, "#a6cfd2", 1), (1, "#f3e3b4", 1)]))
    for i in range(300):  # Bima Sakti: sapuan kuas searah pita, inti terang dan celah gelap
        u = A(g, 0, 1); x, y = 300 + u * 3300, 1500 - u * 1500; d = g.normal() * 150; nx, ny = .41, .91; l = A(g, 160, 620); p = (x + nx * d, y + ny * d); r = math.exp(-(d / 150) ** 2)
        c.drawPath(goresan([p, (p[0] + l * .5, p[1] - l * .23), (p[0] + l, p[1] - l * .455)], A(g, 18, 70)), cat(("#6f8fe0", "#a89be6", "#7fd0e0", "#0d1440")[int(g.choice(4, p=(.35, .28, .22, .15)))], (.05 + .16 * r) * A(g, .5, 1)))
    for i in range(1500):
        x, y = A(g, 0, LX), A(g, 0, 1650) ** 1.0; m = abs((x - 300) / 3300 * 1500 + y - 1500) < 240; r = A(g, 1.2, 3.2) * (1.2 if m else 1); c.drawPath(lingkar(x, y, r), cat(("#ffffff", "#cfe4ff", "#ffe9c4")[i % 3], A(g, .35, 1) * max(.1, 1 - y / 1750)))
    for i in range(34): bintang(c, A(g, 60, LX - 60), A(g, 40, 1150), A(g, 4, 8.5), ("#ffffff", "#d5ebff", "#ffeecb")[i % 3])
    mx, my, r = 3080, 560, 205  # bulan dengan kawah dan lingkar cahaya
    for q, a in ((6.5, .30), (3.4, .34), (1.9, .40)): c.drawCircle(mx, my, r * q, pancar((mx, my), r * q, [(0, "#cfeaff", a), (.35, "#9cc9ff", a * .45), (1, "#7fb0ff", 0)], skia.BlendMode.kScreen))
    q = lingkar(mx, my, r); c.drawPath(q, cat("#fdf8dc"))
    with klip(c, q):
        c.drawPath(kurang(q, lingkar(mx + 40, my - 36, r)), cat("#c9d3df"))
        for x, y, s in ((-70, -40, 46), (40, 60, 62), (86, -78, 30), (-20, 118, 30), (-118, 60, 26), (10, -120, 24), (120, 40, 18), (-40, 30, 16)): b = lingkar(mx + x, my + y, s, s * .92); c.drawPath(b, cat("#dcd9c0")); c.drawPath(kurang(b, ubah(b, matriks(-s * .22, s * .24))), cat("#b3bac4")); c.drawPath(kurang(b, ubah(b, matriks(s * .15, -s * .16))), cat("#ffffff"))
    c.drawPath(lingkar(mx, my, r), cat("#ffffff", .8, garis=7))
    cirus(c, g, 26, 0, LX, 900, 1650, "#dff1ff", (.10, .34)); N = ("#2c4a86", "#4a76ae", "#7fb0d0", "#bfe2ea", "#f4fbf4"); H = ("#3a5f97", "#6d9cc0", "#a9cdd4", "#dcebdc", "#fff6d8")
    for x, y, w, h, b in ((760, 1800, 1300, 330, 3), (2350, 1830, 1500, 300, 5), (3900, 1800, 1300, 420, 8)): awan(c, x, y, w, h, H, b, .95)
    for x, y, w, h, b in ((2050, 1500, 1000, 260, 14), (240, 1500, 2000, 700, 11), (4050, 1460, 2100, 720, 12)): awan(c, x, y, w, h, N, b)
    for i in range(26): y = UF - 140 * g.random() ** 1.6; x = A(g, -300, LX); l = A(g, 500, 1700); c.drawPath(goresan([(x, y), (x + l * .5, y + A(g, -4, 4)), (x + l, y)], A(g, 5, 22)), cat("#fff1c4" if i % 2 else "#7fb2c4", A(g, .25, .6)))
    c.drawRect(skia.Rect(0, UF, LX, LY), cat("#a9c4bd")); k.simpan(True)


def langit_siang():
    k = Kertas("langit_siang", LX, LY); c = k.c; g = np.random.default_rng(9)
    c.drawRect(skia.Rect(0, 0, LX, LY), gradien((0, 0), (0, UF), [(0, "#2f8fae", 1), (.30, "#57b3bd", 1), (.58, "#a4d6c0", 1), (.80, "#f1eab2", 1), (1, "#ffe07e", 1)]))
    sx, sy = 3300, 640
    for i in range(30):  # berkas matahari
        a = 2 * math.pi * i / 30 + A(g, -.07, .07); d = A(g, .018, .055); R = 3600; c.drawPath(segi((sx, sy), (sx + math.cos(a - d) * R, sy + math.sin(a - d) * R), (sx + math.cos(a + d) * R, sy + math.sin(a + d) * R)), pancar((sx, sy), R, [(0, "#fffbd0", .30), (.35, "#fff6b4", .11), (.8, "#fff6b4", 0)], skia.BlendMode.kScreen))
    for r, a in ((1700, .55), (900, .6), (420, .9)): c.drawCircle(sx, sy, r, pancar((sx, sy), r, [(0, "#fffbd6", a), (.3, "#fff0a0", a * .5), (1, "#ffe788", 0)], skia.BlendMode.kScreen))
    c.drawPath(lingkar(sx, sy, 178), cat("#fffef2")); cirus(c, g, 52, 0, LX, 120, 1350, "#ffffff", (.18, .55))
    N = ("#8fb5bf", "#c5d9cf", "#f0edd2", "#fff8e0", "#ffffff"); H = ("#c4c9a4", "#e6dfb0", "#fbeeb9", "#fff7d2", "#fffdf0")
    for x, y, w, h, b in ((500, 1830, 1300, 300, 31), (1750, 1850, 1500, 260, 32), (3100, 1840, 1400, 330, 33), (4300, 1840, 1200, 300, 38)): awan(c, x, y, w, h, H, b, .92)
    for x, y, w, h, b in ((2150, 470, 900, 230, 25), (2420, 1600, 1300, 420, 24), (560, 1560, 2300, 740, 21), (4250, 1580, 1800, 640, 27)): awan(c, x, y, w, h, N, b)
    for x, y, s in ((1750, 900, 1), (1880, 840, .8), (1980, 930, .65), (2700, 1120, .7)): c.drawPath(goresan([(x - 60 * s, y - 22 * s), (x - 26 * s, y - 34 * s), (x, y)], 13 * s, "a"), cat("#2a3d44")); c.drawPath(goresan([(x, y), (x + 26 * s, y - 36 * s), (x + 62 * s, y - 20 * s)], 13 * s, "b"), cat("#2a3d44"))
    c.drawRect(skia.Rect(0, UF, LX, LY), cat("#e3d884")); k.simpan(True)


# ---------- dedaunan dekat kamera ----------
def daun_besar(c, x, y, p, sudut, P, g, terang=1.0):
    """Daun dekat kamera: urat bercabang, tepi bergelombang, sisi terang, dan kilap."""
    D, T = P["daun"], P["tinta"]; m = matriks(x, y, sudut, p); b = A(g, -.04, .04)
    q = ubah(jalur([(0, 0, True), (.12, -.10), (.30, -.205 + b), (.52, -.225), (.76, -.14 + b), (1, .02, True), (.78, .13), (.52, .20 - b), (.28, .17), (.10, .07)]), m); atas = ubah(jalur([(0, 0, True), (.12, -.10), (.30, -.205 + b), (.52, -.225), (.76, -.14 + b), (1, .02, True), (.6, -.015), (.3, -.02)]), m)
    c.drawPath(q, cat(T, 1, garis=p * .062)); c.drawPath(q, cat(D[1])); G = lambda pt, w: ubah(ubah(goresan([(u * 1000, v * 1000) for u, v in pt], w * 1000, "b"), matriks(sx=.001)), m)
    with klip(c, q):
        c.drawPath(atas, cat(D[2] if terang > .5 else campur(D[1], D[2], .5))); c.drawPath(ubah(jalur([(.0, .0), (.35, .055), (.98, .03), (.7, .30), (.2, .30)]), m), cat(D[0], .55))
        for i in range(7):
            u = .10 + i * .115; l = .17 * math.sin(math.pi * min(1, u + .12)) + .05
            for s_ in (-1, 1): r = [(u, -.01), (u + .06, s_ * l * .55), (u + .15, s_ * l * 1.05)]; c.drawPath(G(r, .016), cat(D[0], .9)); c.drawPath(ubah(G(r, .010), matriks(p * .008, -p * .010)), cat(D[3] if s_ < 0 else D[2], .8))
        c.drawPath(G([(0, 0), (.5, -.015), (.98, .02)], .034), cat(D[0])); c.drawPath(ubah(G([(0, 0), (.5, -.015), (.95, .015)], .014), matriks(0, -p * .012)), cat(D[3]))
        if terang > .5: c.drawPath(ubah(jalur([(.30, -.17), (.46, -.19), (.66, -.14), (.56, -.10), (.42, -.12)]), m), cat(D[4], .85))
        c.drawPath(kurang(q, ubah(q, matriks(-p * .010, p * .013))), cat(D[4], .8))


def dahan():
    """Ranting melintang dengan daun di kedua sisi, dilihat dari bawah."""
    k = Kertas("dahan", 3000, 2000)
    c, g, palet = k.c, np.random.default_rng(5), MALAM_
    ruas = (
        (0, 265, 1020, 408, 126),
        (1020, 408, 1940, 365, 100),
        (1940, 365, 3060, 182, 82),
        (430, 345, 755, 890, 58),
        (1300, 400, 1660, 925, 61),
        (2260, 320, 2550, 756, 50),
    )
    for x, y, u, v, lebar in ruas:
        garis = [(x, y), ((x + u) / 2, (y + v) / 2 + 28), (u, v)]
        for ep, warna_ in ((lebar + 32, palet["tinta"]), (lebar, palet["kayu"][1])):
            c.drawPath(goresan(garis, ep, ""), cat(warna_))
        c.drawPath(goresan([(a, b - lebar * .25) for a, b in garis], lebar * .21), cat(palet["kayu"][3]))
    for x, y, u, v, _ in ruas[3:]:
        for t, sudut, p in ((.32, 150, 505), (.55, -12, 590), (.8, 130, 570), (1, 60, 670)):
            daun_besar(c, x + (u - x) * t, y + (v - y) * t, p, sudut, palet, g, t)
    for x, y, sudut in ((100, 306, 65), (480, 365, -50), (990, 410, -102),
                        (1600, 408, -46), (1900, 370, 65), (2410, 317, -25), (2780, 241, 105)):
        daun_besar(c, x, y, 635, sudut, palet, g)
    k.simpan()


def rimbun_depan(nama, malam):
    """Daun gelap besar di tepi gambar sebagai bingkai depan yang kabur."""
    P = MALAM_ if malam else SIANG_; k = Kertas(nama, 1700, 1500); c = k.c; g = np.random.default_rng(12)
    c.drawPath(goresan("-60,-40 420,260 900,420 1420,430", 74, "b"), cat(P["tinta"]))
    for x, y, p, s, t in ((80, 60, 760, 70, .3), (300, 200, 760, 96, .3), (120, 0, 900, 30, 1), (520, 300, 720, 60, .3), (560, 300, 720, 5, 1), (840, 410, 640, 78, .3), (900, 410, 620, -22, 1), (1180, 430, 460, 40, 1), (330, 120, 700, -8, 1)): daun_besar(c, x, y, p, s, P, g, t)
    k.simpan()


# ---------- tanah, dilihat dari atas ----------
def tanah(nama, dasar, sapu, rumput, embun=None, bunga=False, benih=3):
    """Tekstur tanah berulang 3 T x 3 T. Dibengkokkan ke perspektif oleh shader di fframes."""
    n = 3000; k = Kertas(nama, n, n, dasar); c = k.c; g = np.random.default_rng(benih)

    def ulang(f, x, y, r):  # gambar lagi di sisi seberang supaya tepinya bersambung
        for dx in (-n, 0, n):
            for dy in (-n, 0, n):
                if -r < x + dx < n + r and -r < y + dy < n + r: c.save(); c.translate(x + dx, y + dy); f(); c.restore()
    for i in range(520):
        l, t, w, a = A(g, 260, 1100), A(g, 24, 110), sapu[int(g.integers(0, len(sapu)))], A(g, .25, .7); b = A(g, -40, 40); q = goresan([(-l / 2, 0), (0, b), (l / 2, A(g, -20, 20))], t); ulang(lambda: c.drawPath(q, cat(w, a)), A(g, 0, n), A(g, 0, n), l)
    for i in range(1500):  # bilah rumput: V kecil bertinta, sisi terang ke kanan
        s = A(g, .7, 1.5); w = rumput[int(g.integers(0, len(rumput)))]; bl = [(goresan([(0, 0), (d * 18 * s, -26 * s), (d * 44 * s, -58 * s * A(g, .8, 1.3))], 15 * s, "b")) for d in (-.9, -.2, .7)]
        def f():
            for q in bl: c.drawPath(ubah(q, matriks(6, 9)), cat(sapu[0], .8))
            for j, q in enumerate(bl): c.drawPath(q, cat(w if j < 2 else campur(w, "#ffffff", .22)))
        ulang(f, A(g, 0, n), A(g, 0, n), 90)
    for i in range(46):
        r = A(g, 14, 34); q = jalur([(math.cos(a) * r * A(g, .85, 1.2) * 1.3, math.sin(a) * r * A(g, .85, 1.15)) for a in np.linspace(0, 6.28, 8)[:-1]])
        def f(): c.drawPath(ubah(q, matriks(-r * .4, r * .5)), cat(sapu[0], .8)); c.drawPath(q, cat("#15101a", 1, garis=11)); c.drawPath(q, cat(campur(dasar, "#b8a8a0", .6))); c.save(); c.clipPath(q, skia.ClipOp.kIntersect, True); c.drawPath(kurang(q, ubah(q, matriks(-r * .3, r * .3))), cat("#f4ead8", .9)); c.restore()
        ulang(f, A(g, 0, n), A(g, 0, n), 80)
    if embun:
        for i in range(300): l = A(g, 60, 420); q = goresan([(0, 0), (l * .5, A(g, -14, 14)), (l, 0)], A(g, 12, 48)); a = A(g, .25, .7); ulang(lambda: c.drawPath(q, cat(embun, a)), A(g, 0, n), A(g, 0, n), l)
        for i in range(900): r = A(g, 3, 8); ulang(lambda: c.drawPath(lingkar(0, 0, r), cat("#ffffff", .85)), A(g, 0, n), A(g, 0, n), 10)
    if bunga:
        for i in range(210):
            r = A(g, 9, 17); w = ("#fffdf0", "#ffd95a", "#ff9fb0")[i % 3]
            def f():
                for a in np.linspace(0, 6.28, 6)[:-1]: c.drawPath(lingkar(math.cos(a) * r, math.sin(a) * r, r * .8), cat("#17240f"))
                for a in np.linspace(0, 6.28, 6)[:-1]: c.drawPath(lingkar(math.cos(a) * r, math.sin(a) * r, r * .62), cat(w))
                c.drawPath(lingkar(0, 0, r * .5), cat("#e88a2a"))
            ulang(f, A(g, 0, n), A(g, 0, n), 50)
    k.simpan(True); im = k.f.makeImageSnapshot(); s = skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(375, 375)); s.getCanvas().drawImageRect(im, skia.Rect(0, 0, 375, 375), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); s.makeImageSnapshot().save(f"{lokasi.FILM}/{nama}_k.png", skia.kPNG)


KERJA = {
    "langit_malam": (langit_malam,),
    "langit_siang": (langit_siang,),
    "dahan": (dahan,),
    "daun_malam": (rimbun_depan, "daun_malam", True),
    "daun_siang": (rimbun_depan, "daun_siang", False),
    "pohon_hijau": (pohon, "hijau"),
    "pohon_rimbun": (pohon, "rimbun", False),
    "pohon_ranting": (pohon, "ranting", False),
    "tanah_malam": (tanah, "tanah_malam", "#4c7590", ("#25455f", "#39617c", "#5f92a6", "#7fb3bd", "#4a6a8c"), ("#2f5a68", "#4d8488", "#78aeaa"), "#d5f0f4"),
    "tanah_siang": (tanah, "tanah_siang", "#7fae45", ("#3f7434", "#5d9038", "#9cc24e", "#c3d763", "#86a03c"), ("#4b8a33", "#79b03e", "#b4d454"), None, True),
}

if __name__ == "__main__":
    lokasi.gambar(KERJA, "Alam")
