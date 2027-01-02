"""Mesin lukis gouache: bentuk bertepi kuas kering, sapuan berserat, cahaya tepi, cat air.
Koordinat memakai kanvas 1920x1080; S mengubahnya ke piksel ekspor 2560x1440."""
import math, os, numpy as np, cv2, skia
import serat
S = 4 / 3
OUT = os.environ.get("INVERIUM_OUT", "film")   # folder gambar proyek, relatif terhadap folder kerja
_r = np.random.default_rng(1)

def benih(n):
    global _r; _r = np.random.default_rng(n)
def acak(a=0., b=1.): return float(_r.uniform(a, b))
def rgb(c):
    if not isinstance(c, str): return np.array(c, np.float32)
    c = c.lstrip("#"); return np.array([int(c[i:i+2], 16) / 255 for i in (0, 2, 4)], np.float32)
def campur(a, b, t): return rgb(a) * (1 - t) + rgb(b) * t

def derau(h, w, skala, okt=3, sx=1., sy=1., *, rng=None):
    """Derau halus 0..1, `skala` dalam piksel keluaran."""
    if rng is None: rng = _r
    o = np.zeros((h, w), np.float32); t = 0; a = 1
    for k in range(okt):
        gh = max(2, int(h / (skala * sy)) + 2); gw = max(2, int(w / (skala * sx)) + 2)
        g = rng.random((min(gh, h), min(gw, w)), np.float32)
        o += a * cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC); t += a; a *= .5; skala = max(1.2, skala / 2)
    o /= t
    return np.clip((o - .5) * (1.35 + .15 * okt) + .5, 0, 1)
def halus(a, b, x):
    t = np.clip((x - a) / (b - a + 1e-6), 0, 1); return t * t * (3 - 2 * t)
def blur(m, s): return cv2.GaussianBlur(m, (0, 0), max(.3, s * S)) if s > 0 else m

def jalur(pts, tutup=True, k=1.):
    """Kurva lewat semua titik. Titik (x, y, 1) menjadi sudut tajam."""
    P = [(p[0] * S, p[1] * S, len(p) > 2 and p[2]) for p in pts]; n = len(P); pa = skia.Path(); pa.moveTo(*P[0][:2])
    for i in range(n if tutup else n - 1):
        g = lambda j: P[j % n] if tutup else P[min(max(j, 0), n - 1)]
        p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2)
        a = p1[:2] if p1[2] else (p1[0] + (p2[0] - p0[0]) / 6 * k, p1[1] + (p2[1] - p0[1]) / 6 * k)
        b = p2[:2] if p2[2] else (p2[0] - (p3[0] - p1[0]) / 6 * k, p2[1] - (p3[1] - p1[1]) / 6 * k)
        pa.cubicTo(*a, *b, *p2[:2])
    if tutup: pa.close()
    return pa

class Kanvas:
    def __init__(s, w, h, latar=None):
        s.w, s.h = round(w * S), round(h * S); s.a = np.zeros((s.h, s.w, 4), np.float32)
        if latar is not None: s.a[..., :3] = rgb(latar); s.a[..., 3] = 1
    # ---- topeng
    def topeng(s, pa, kasar=1.2, goyang=1.5, searah=0):
        """Topeng bentuk dengan tepi kuas kering. kasar: lebar tepi; goyang: simpangan garis."""
        if isinstance(pa, list): pa = jalur(pa)
        im = np.zeros((s.h, s.w), np.uint8)
        sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(s.w, s.h), im, s.w)
        sf.getCanvas().drawPath(pa, skia.Paint(AntiAlias=True)); del sf
        return s.tepi_kuas(im.astype(np.float32) / 255, kasar, goyang, searah)
    def kotak(s, m, tepi=30):
        ys, xs = np.where(m.max(1) > .003)[0], np.where(m.max(0) > .003)[0]
        if not len(ys): return None
        return max(0, ys[0] - tepi), min(s.h, ys[-1] + tepi), max(0, xs[0] - tepi), min(s.w, xs[-1] + tepi)
    def tepi_kuas(s, m, kasar, goyang, searah=0):
        q = s.kotak(m)
        if q is None: return m
        y0, y1, x0, x1 = q; c = m[y0:y1, x0:x1]; h, w = c.shape
        if goyang:
            g = goyang * S * 2; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
            xx += (derau(h, w, 42, 3) - .5) * g; yy += (derau(h, w, 42, 3) - .5) * g
            c = cv2.remap(c, xx, yy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        o = np.zeros_like(m); o[y0:y1, x0:x1] = s.kering(c, kasar, searah); return o
    def kering(s, m, kasar, searah=0):
        if not kasar: return m
        h, w = m.shape
        n = derau(h, w, 8, 3) if not searah else derau(h, w, 3, 2, *( (14, 1) if searah == 1 else (1, 14)))
        b = blur(m, kasar); n = .5 + (n - .5) * halus(.42, .72, derau(h, w, 130, 2)) * 1.5 if not searah else n
        return halus(.34, .64, b + (n - .5) * .5 * np.clip(4 * b * (1 - b), 0, 1))
    # ---- cat
    def cat(s, m, warna, warna2=None, sudut=90, bercak=.06, butir=.007, alfa=1., basah=0., rentang=None):
        """Timpa warna lewat topeng; gradien searah `sudut`, bercak nilai dan butir kertas."""
        ys, xs = np.where(m.max(1) > .003)[0], np.where(m.max(0) > .003)[0]
        if not len(ys): return m
        y0, y1, x0, x1 = ys[0], ys[-1] + 1, xs[0], xs[-1] + 1; q = m[y0:y1, x0:x1] * alfa; h, w = q.shape
        c = np.broadcast_to(rgb(warna), (h, w, 3)).copy()
        if warna2 is not None:
            r = math.radians(sudut); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); d = xx * math.cos(r) + yy * math.sin(r)
            d = (d - d.min()) / max(1., d.max() - d.min())
            if rentang: d = halus(*rentang, d)
            d = np.clip(d + (derau(h, w, 150, 4, 1.6, 1) - .5) * .28, 0, 1)[..., None]; c = c * (1 - d) + rgb(warna2) * d
        if bercak: c *= (1 + (derau(h, w, 120, 5) - .5) * 2 * bercak)[..., None]
        if butir: c *= (1 + (derau(h, w, 1.6, 1) - .5) * 2 * butir)[..., None]
        if basah:  # cat air: pigmen menumpuk di tepi, tengahnya tidak rata
            e = np.clip(q - blur(q, 7), 0, 1); q = q * np.clip(1 - basah * .55 + basah * (derau(h, w, 90, 5) * .7 + e * 1.6), 0, 1)
        d = s.a[y0:y1, x0:x1]; q = np.clip(q, 0, 1)[..., None]
        d[..., :3] = np.clip(c, 0, 1) * q + d[..., :3] * (1 - q); d[..., 3:] = q + d[..., 3:] * (1 - q)
        return m
    def bentuk(s, pts, warna, warna2=None, sudut=90, kasar=1.2, goyang=1.5, klip=None, searah=0, **k):
        m = s.topeng(pts, kasar, goyang, searah); m = m * klip if klip is not None else m
        s.cat(m, warna, warna2, sudut, **k); return m
    def geser(s, m, dx, dy):
        return cv2.warpAffine(m, np.float32([[1, 0, dx * S], [0, 1, dy * S]]), (s.w, s.h), borderMode=cv2.BORDER_REPLICATE)
    def cahaya(s, m, dx, dy, warna, kasar=1., lembut=0, alfa=1., klip=None):
        """Cahaya tepi atau bayangan: bagian m yang keluar dari salinan tergeser."""
        q = s.kotak(m)
        if q is None: return m
        y0, y1, x0, x1 = q; c = m[y0:y1, x0:x1]; h, w = c.shape
        g = cv2.warpAffine(blur(c, lembut), np.float32([[1, 0, dx * S], [0, 1, dy * S]]), (w, h), borderMode=cv2.BORDER_REPLICATE)
        r = np.zeros_like(m); r[y0:y1, x0:x1] = s.kering(np.clip(c - g, 0, 1), kasar) * c
        if klip is not None: r = r * klip
        s.cat(r, warna, alfa=alfa, bercak=.03); return r
    # ---- bidang rata
    def topeng_halus(s, pts):
        """Topeng antialias tanpa tekstur. Beri teksturnya sendiri lewat `serat.tepi`."""
        pa = jalur(pts) if isinstance(pts, list) else pts
        im = np.zeros((s.h, s.w), np.uint8)
        sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(s.w, s.h), im, s.w)
        sf.getCanvas().drawPath(pa, skia.Paint(AntiAlias=True))
        del sf
        return im.astype(np.float32) / 255
    def isi_rata(s, m, warna, alfa=1.):
        """Warna rata tanpa bercak lewat topeng."""
        q = serat.kotak(m)
        if q is None: return m
        a, d, w = np.clip(m[q], 0, 1)[..., None] * alfa, s.a[q], rgb(warna)
        d[..., :3] = w * a + d[..., :3] * (1 - a); d[..., 3:] = a + d[..., 3:] * (1 - a)
        return m
    def goresan(s, garis, klip=None, kering=.5, benih=1):
        """Banyak sapuan runcing: daftar (titik, lebar, warna). Tekanan hilang di ujung, lalu butir kertas memotongnya."""
        bentuk = []
        for pts, lebar, warna in garis:
            pm = skia.PathMeasure(jalur(pts, False), False); L = pm.getLength()
            if L < 1: continue
            n = max(6, int(L / 8)); t = np.linspace(0, 1, n); PV = [pm.getPosTan(L * i) for i in t]
            P, V = (np.array([list(q[j]) for q in PV]) for j in (0, 1))
            b = np.array([lebar(x) for x in t]) * S if callable(lebar) else lebar * S * np.minimum(1, np.minimum(t * 6 + .3, (1 - t) * 2.2 + .05))
            N = np.stack([-V[:, 1], V[:, 0]], 1) * b[:, None] / 2
            bentuk.append((np.vstack([P + N, (P - N)[::-1]]), P[0], P[-1], [float(v) for v in np.clip(rgb(warna), 0, 1)]))
        if not bentuk: return
        # Kerjakan hanya kotak yang disentuh sapuan.
        semua = np.vstack([x[0] for x in bentuk])
        x0, y0 = np.clip(np.floor(semua.min(0)).astype(int) - 2, 0, (s.w, s.h)); x1, y1 = np.clip(np.ceil(semua.max(0)).astype(int) + 2, 0, (s.w, s.h))
        h, w = int(y1 - y0), int(x1 - x0)
        if h < 1 or w < 1: return
        q = (slice(y0, y1), slice(x0, x1)); im = np.zeros((h, w, 4), np.uint8)
        sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(w, h, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), im, w * 4)
        c = sf.getCanvas(); c.translate(-float(x0), -float(y0))
        for poli, a, z, v in bentuk:
            pa = skia.Path(); pa.addPoly([skia.Point(*map(float, x)) for x in poli], True)
            pt = skia.Paint(AntiAlias=True)
            pt.setShader(skia.GradientShader.MakeLinear([skia.Point(*map(float, a)), skia.Point(*map(float, z))], [skia.Color4f(*v, 1).toColor(), skia.Color4f(*v, 1).toColor(), skia.Color4f(*v, 1 - kering).toColor()], [0., 1 - .6 * kering, 1.]))
            c.drawPath(pa, pt)
        del c, sf
        f = im.astype(np.float32) / 255; a = f[..., 3]
        g = serat.butir(h, w, 2.8, geser=(y0, x0), benih=benih)
        o = np.clip((a * 1.5 - g * .85) * 4, 0, 1) * (a > .02)
        if klip is not None: o = o * klip[q]
        f = f[..., :3] / np.maximum(a, .004)[..., None] * o[..., None]
        d = s.a[q]; d *= 1 - o[..., None]; d[..., :3] += f; d[..., 3] += o
    # ---- sapuan berserat
    def sapu(s, garis, klip=None, alfa=1.):
        """garis: daftar (titik, lebar, warna, kering). Lebar boleh fungsi t->px."""
        im = np.zeros((s.h, s.w, 4), np.uint8); sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(s.w, s.h, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), im, s.w * 4); c = sf.getCanvas()
        for pts, lebar, warna, ker in garis:
            P = np.array([p[:2] for p in pts], np.float32) * S
            if len(P) < 2:
                continue
            pm = skia.PathMeasure(jalur(pts, False), False)
            L = pm.getLength()
            if L > 1:
                n = max(4, int(L / 9))
                P = np.array([[*pm.getPosTan(L * i / (n - 1))[0]] for i in range(n)], np.float32)
            T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-6; N = np.stack([-T[:, 1], T[:, 0]], 1)
            t = np.linspace(0, 1, len(P)); W = np.array([lebar(x) for x in t]) * S if callable(lebar) else lebar * S * np.minimum(1, np.minimum(t * 7 + .25, (1 - t) * 4 + .15))
            wm = max(1., float(W.max())); nb = max(1, int(wm / 3.2)); base = rgb(warna); uj = None
            if ker > .05 and len(P) > 3:
                e = [.0, .05 * ker, 1 - .5 * ker, 1.]; uj = (e, [1 - .6 * ker, 1, 1, max(0, .75 - ker)])
            for b in range(nb):
                u = (b + .5) / nb * 2 - 1 if nb > 1 else 0; a0 = int(acak(0, .05 * ker + .001) * len(P)); a1 = int((1 - ker * acak() ** 2 * .3) * len(P))
                # Sisakan satu serat utuh sampai ujung jari dan sambungan garis.
                if b == nb // 2:
                    a0, a1 = 0, len(P)
                if a1 - a0 < 2: continue
                Q = P[a0:a1] + N[a0:a1] * (u * W[a0:a1, None] / 2); col = [float(v) for v in np.clip(base * (1 + acak(-.022, .022)), 0, 1)]
                pt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=max(1., wm / nb * 1.55), StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join, Color4f=skia.Color4f(*col, 1))
                if uj: pt.setShader(skia.GradientShader.MakeLinear([skia.Point(*map(float, P[0])), skia.Point(*map(float, P[-1]))], [skia.Color4f(*col, float(np.clip(v * acak(.85, 1), 0, 1))).toColor() for v in uj[1]], uj[0]))
                pp = skia.Path(); pp.addPoly([skia.Point(*map(float, q)) for q in Q], False); c.drawPath(pp, pt)
        del c, sf
        q = im.astype(np.float32) / 255; a_ = q[..., 3]; g = derau(s.h, s.w, 4.2, 2)
        q *= (halus(0, .2, a_ * 1.25 - g * .62) / np.maximum(a_, .02) * (a_ > .004))[..., None]; q = np.clip(q, 0, 1) * alfa   # pigmen hanya di puncak gigi kertas
        if klip is not None: q *= klip[..., None]
        s.a = q + s.a * (1 - q[..., 3:]); return s
    def simpan(s, nama, potong=False, latar=None):
        a = np.clip(s.a, 0, 1)
        al = a[..., 3:]
        # Butir cat dapat membuat pigmen melampaui alfa pada tepi cahaya.
        # Batasi lagi setelah membagi agar kanal terang tidak berputar ke nol.
        c = np.zeros_like(a[..., :3])
        np.divide(a[..., :3], al, out=c, where=al > .002)
        np.minimum(c, 1., out=c)
        o = (np.concatenate([c, al], 2) * 255 + .5).astype(np.uint8); os.makedirs(OUT, exist_ok=True)
        cv2.imwrite(os.path.join(OUT, nama + ".png"), cv2.cvtColor(o, cv2.COLOR_RGBA2BGRA), [cv2.IMWRITE_PNG_COMPRESSION, 3]); print(nama, s.w, s.h, flush=True)

FOLDER_FON = os.environ.get("INVERIUM_FON", os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 4, "projects/aset-bersama/fonts"))
FON = {"pita": "RockSalt-Regular.ttf", "judul": "PermanentMarker-Regular.ttf", "kuas": "PermanentMarker-Regular.ttf", "serif": "SourceSerif4-Bold.ttf"}
def huruf(teks, fon, uk, x, y, getar=.03, putar=2.5, jarak=0):
    """Jalur huruf per karakter dengan sedikit goyangan tangan. y = garis dasar."""
    path = os.path.join(FOLDER_FON, FON[fon])
    face = skia.Typeface.MakeFromFile(path)
    if face is None:
        raise FileNotFoundError(path)
    f = skia.Font(face, uk * S)
    o = []
    cx = x * S
    for c in teks:
        g = f.textToGlyphs(c)[0]
        if g == 0:
            raise ValueError(f"{FON[fon]} tidak memuat huruf {c!r}")
        p = f.getPath(g)
        w = f.getWidths([g])[0]
        if p is not None and c != " ":
            mt = skia.Matrix(); mt.setRotate(acak(-putar, putar)); mt.postTranslate(cx, (y + acak(-1, 1) * uk * getar) * S); p.transform(mt); o.append((p, cx / S, w / S))
        cx += w + jarak * S
    return o, cx / S - x - (jarak if teks else 0)
def pita(nama, teks, badan, ekor, uk=40, miring=0):
    """Label pita: badan cerah, ekor lebih gelap, tulisan tangan hitam."""
    _, w = huruf(teks, "pita", uk, 0, 0, 0, 0); W = w + 170; H = uk * 2.9; k = Kanvas(W, H); y0, y1 = H * .2, H * .76; a, b = 62, W - 62
    for s1 in (0, 1):
        X = (lambda v: W - v) if s1 else (lambda v: v)
        k.bentuk([(X(8), y0 + 18, 1), (X(a + 22), y0 + 22, 1), (X(a + 22), y1 + 16, 1), (X(12), y1 + 14, 1), (X(34), (y0 + y1) / 2 + 16, 1)], ekor, goyang=1, kasar=.9)
        k.bentuk([(X(a), y1 - 2, 1), (X(a + 24), y1 - 2, 1), (X(a + 22), y1 + 16, 1)], campur(ekor, "#000000", .45), goyang=0, kasar=.6)
    m = k.bentuk([(a, y0, 1), (W / 2, y0 - 4), (b, y0 + 2, 1), (b - 3, y1, 1), (W / 2, y1 + 3), (a + 2, y1 - 2, 1)], badan, goyang=1.2, kasar=.9); k.cahaya(m, 0, -5, campur(badan, "#000000", .18), 1, 1, .6)
    o, _ = huruf(teks, "pita", uk, 85, y1 - uk * .42, .02, 2)
    for p, *_ in o: k.cat(k.topeng(p, .7, .4), "#17101a", bercak=0)
    k.simpan(nama)
def label(nama, teks, latar, tinta="#fffaf0", uk=52, jarak=1):
    """Nama di atas sapuan mendatar. Tempatkan menurut batas nyata tinta."""
    jalur_teks, _ = huruf(teks, "judul", uk, 0, 0, .015, 1.5, jarak)
    if not jalur_teks:
        raise ValueError("Label kosong")
    kotak = [p.computeTightBounds() for p, *_ in jalur_teks]
    x = min(r.left() for r in kotak)
    y = min(r.top() for r in kotak)
    w = (max(r.right() for r in kotak) - x) / S
    h = (max(r.bottom() for r in kotak) - y) / S
    mx, my = .65 * uk, .4 * uk
    k = Kanvas(w + 2 * mx, h + 2 * my)
    for i in range(7):
        v = my * .6 + i * (h + .8 * my) / 6
        p = [(acak(4, mx * .55), v), (w / 2 + mx, v + acak(-2, 2)),
             (w + 2 * mx - acak(4, mx * .55), v)]
        k.sapu([(p, lambda _: (h + my) / 4, latar, .15)])
    for p, *_ in jalur_teks:
        p.offset(mx * S - x, my * S - y)
        k.cat(k.topeng(p, .45, .3), tinta, bercak=0)
    k.simpan(nama)


def judul(nama, baris, w, h, c1, c2, tetes=False, fon="judul", garis=None, jarak=0):
    """Judul kuas: gradien cat air, tepi kering, tetesan. baris: [(teks, ukuran, y)]."""
    k = Kanvas(w, h); M = np.zeros((k.h, k.w), np.float32)
    for t, uk, y in baris:
        _, tw = huruf(t, fon, uk, 0, 0, 0, 0, jarak)
        o, _ = huruf(t, fon, uk, (w - tw) / 2, y, .025, 2, jarak)
        if not o:
            raise ValueError("Baris judul kosong")
        for path, _, _ in o:
            r = path.computeTightBounds()
            if min(r.left(), r.top(), k.w - r.right(), k.h - r.bottom()) < 4 * S:
                raise ValueError(f"Judul di luar kanvas {w} × {h}: {t!r}")
        for p, x, lw in o:
            m = k.topeng(p, 2.2, 2.4)
            if tetes and acak() < .42:
                dx = x + lw * acak(.3, .6); L = acak(.25, .8) * uk; d = k.topeng([(dx - 3.5, y - uk * .25, 1), (dx + 3.5, y - uk * .25, 1), (dx + 3, y + L * .7), (dx + 5.5, y + L), (dx, y + L + 7), (dx - 5.5, y + L), (dx - 3, y + L * .7)], .8, .8); m = np.maximum(m, d)
            M = np.maximum(M, m)
    if garis: k.cat(np.clip(blur(M, 13) * 1.9, 0, 1), garis, alfa=.8, bercak=0)
    k.cat(M, c1, c2, 90, bercak=.1); n = halus(.5, .8, derau(k.h, k.w, 60, 4)); k.cat(M * n, campur(c1, "#ffffff", .25), alfa=.5); k.simpan(nama)
