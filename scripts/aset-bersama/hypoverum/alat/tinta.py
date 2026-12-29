"""Alat gambar dasar: warna, jalur halus, goresan meruncing, gradasi, dan bercak cat."""
import math

import numpy as np
import skia

# ---------- warna ----------
def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def hx(c):
    return "#%02x%02x%02x" % tuple(int(max(0, min(255, round(v)))) for v in c)


def campur(a, b, u):
    a, b = rgb(a), rgb(b)
    return hx([x + (y - x) * u for x, y in zip(a, b)])


def kali(a, m):
    return hx([x * y for x, y in zip(rgb(a), m)])


def warna(h, a=1.0):
    r, g, b = rgb(h)
    return skia.Color(r, g, b, int(round(255 * a)))


# ---------- jalur ----------
def titik(spec):
    """'x,y x,y! ...' menjadi daftar titik. Tanda ! berarti sudut tajam."""
    if not isinstance(spec, str):
        return [(p[0], p[1], len(p) > 2 and bool(p[2])) for p in spec]
    o = []
    for k in spec.split():
        s = k.endswith("!")
        x, y = k.rstrip("!").split(",")
        o.append((float(x), float(y), s))
    return o


def jalur(spec, tutup=True):
    """Lengkung halus melewati semua titik."""
    p = titik(spec)
    n = len(p)
    q = skia.Path()
    if n < 2:
        return q
    q.moveTo(p[0][0], p[0][1])

    def arah(i):
        a = p[(i - 1) % n] if tutup or i > 0 else p[i]
        b = p[(i + 1) % n] if tutup or i < n - 1 else p[i]
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = math.hypot(dx, dy) or 1
        return dx / d, dy / d

    for i in range(n if tutup else n - 1):
        a, b = p[i], p[(i + 1) % n]
        L = math.hypot(b[0] - a[0], b[1] - a[1]) / 3
        c1 = a[:2] if a[2] else tuple(a[k] + arah(i)[k] * L for k in (0, 1))
        c2 = b[:2] if b[2] else tuple(b[k] - arah((i + 1) % n)[k] * L for k in (0, 1))
        q.cubicTo(*c1, *c2, b[0], b[1])
    if tutup:
        q.close()
    return q


def lingkar(x, y, r, ry=None):
    q = skia.Path()
    ry = ry or r
    q.addOval(skia.Rect(x - r, y - ry, x + r, y + ry))
    return q


def kotak(x, y, w, h, r=0):
    q = skia.Path()
    q.addRoundRect(skia.Rect(x, y, x + w, y + h), r, r)
    return q


def segi(*p):
    q = skia.Path()
    q.moveTo(*p[0])
    for a in p[1:]:
        q.lineTo(*a)
    q.close()
    return q


def gabung(*a):
    o = a[0]
    for b in a[1:]:
        o = skia.Op(o, b, skia.kUnion_PathOp)
    return o


def kurang(a, b):
    return skia.Op(a, b, skia.kDifference_PathOp)


def ubah(q, m):
    o = skia.Path()
    q.transform(m, o)
    return o


def matriks(x=0, y=0, putar=0, sx=1, sy=None):
    m = skia.Matrix()
    m.setTranslate(x, y)
    m.preRotate(putar)
    m.preScale(sx, sx if sy is None else sy)
    return m


def contoh(q, n=48):
    """Titik dan garis normal berjarak sama sepanjang jalur."""
    m = skia.PathMeasure(q, False, 16)
    L = m.getLength()
    o = []
    for i in range(n + 1):
        r = m.getPosTan(L * i / n)
        p, t = r[0], r[1]
        o.append((p.x(), p.y(), -t.y(), t.x()))
    return o


def goresan(spec, w, lancip="ab", goyang=0.0, benih=1):
    """Garis tinta dengan ujung meruncing: a awal, b akhir. Tanpa keduanya, ujungnya bulat."""
    if not lancip:
        o = skia.Path()
        cat("#000000", 1, garis=w).getFillPath(jalur(spec, False), o)
        return o
    s = contoh(jalur(spec, False), 36)
    rng = np.random.default_rng(benih)
    g = np.convolve(rng.normal(0, 1, len(s) + 8), np.ones(9) / 9, "valid") * goyang
    ka, kb = [], []
    for i, (x, y, nx, ny) in enumerate(s):
        u = i / 36
        k = 1.0
        if "a" in lancip:
            k *= min(1, u / 0.42) ** 0.75
        if "b" in lancip:
            k *= min(1, (1 - u) / 0.42) ** 0.75
        h = max(w * k * 0.5, 0.35)
        d = g[i]
        ka.append((x + nx * (h + d), y + ny * (h + d)))
        kb.append((x - nx * (h - d), y - ny * (h - d)))
    return segi(*ka, *kb[::-1])


# ---------- cat ----------
def cat(w, a=1.0, mode=None, garis=None):
    p = skia.Paint(AntiAlias=True, Color=warna(w, a))
    if mode is not None:
        p.setBlendMode(mode)
    if garis:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(garis)
        p.setStrokeJoin(skia.Paint.kRound_Join)
        p.setStrokeCap(skia.Paint.kRound_Cap)
    return p


def gradien(p0, p1, isi, mode=None):
    p = skia.Paint(AntiAlias=True, Dither=True)
    p.setShader(
        skia.GradientShader.MakeLinear(
            [skia.Point(*p0), skia.Point(*p1)], [warna(c, a) for _, c, a in isi], [u for u, _, _ in isi]
        )
    )
    if mode is not None:
        p.setBlendMode(mode)
    return p


def pancar(p, r, isi, mode=None):
    q = skia.Paint(AntiAlias=True, Dither=True)
    q.setShader(skia.GradientShader.MakeRadial(skia.Point(*p), r, [warna(c, a) for _, c, a in isi], [u for u, _, _ in isi]))
    if mode is not None:
        q.setBlendMode(mode)
    return q


_DERAU = {}


def derau(benih, w=512, h=512, sel=(6, 6), oktaf=4):
    """Bercak acak halus 0..1, dapat diulang di kedua arah."""
    kunci = (benih, w, h, sel, oktaf)
    if kunci in _DERAU:
        return _DERAU[kunci]
    rng = np.random.default_rng(benih)
    o = np.zeros((h, w))
    bobot, total = 1.0, 0.0
    for k in range(oktaf):
        nx, ny = max(1, sel[0] * 2**k), max(1, sel[1] * 2**k)
        g = rng.random((ny, nx))
        yy, xx = np.arange(h) * ny / h, np.arange(w) * nx / w
        y0, x0 = yy.astype(int), xx.astype(int)
        fy, fx = yy - y0, xx - x0
        fy, fx = (fy * fy * (3 - 2 * fy))[:, None], (fx * fx * (3 - 2 * fx))[None]
        a, b = g[y0 % ny][:, x0 % nx], g[y0 % ny][:, (x0 + 1) % nx]
        c, d = g[(y0 + 1) % ny][:, x0 % nx], g[(y0 + 1) % ny][:, (x0 + 1) % nx]
        o += bobot * ((a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy)
        total += bobot
        bobot *= 0.55
    o /= total
    o = (o - o.min()) / (o.max() - o.min())
    _DERAU[kunci] = o
    return o


def bercak(c, q, w, a, benih=1, sel=(5, 5), ambang=(0.5, 0.62), petak=900, mode=skia.BlendMode.kMultiply, oktaf=5):
    """Sapuan cat: derau diambang menjadi noda bertepi lembut, dipotong oleh bentuk `q`."""
    d = derau(benih, sel=sel, oktaf=oktaf)
    # Campuran dua ukuran noda memecah pola kisi, lalu butir halus memberi kesan kuas kering.
    e = derau(benih + 500, sel=(sel[0] * 3 + 1, sel[1] * 3 + 1), oktaf=4)
    b = derau(benih + 900, sel=(64, 64), oktaf=2)
    d = d * 0.52 + e * 0.38 + b * 0.10
    lo, hi = ambang
    m = np.clip((d - lo) / (hi - lo), 0, 1)
    m = m * m * (3 - 2 * m) * (0.45 + 0.55 * np.clip((d - lo) / 0.22, 0, 1)) * (0.86 + 0.28 * b)
    m = np.clip(m, 0, 1)
    r, g, b = rgb(w)
    al = (m * a * 0.62 * 255).astype(np.uint8)
    im = np.dstack([(np.full_like(al, v) * (al / 255.0)).astype(np.uint8) for v in (r, g, b)] + [al])
    img = skia.Image.fromarray(np.ascontiguousarray(im), colorType=skia.kRGBA_8888_ColorType)
    M = skia.Matrix()
    M.setScale(petak / 512, petak / 512)
    p = skia.Paint(AntiAlias=True)
    p.setShader(img.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kLinear), M))
    p.setBlendMode(mode)
    c.drawPath(q, p)
