"""Alat bentuk dan tinta di Blender. Satu satuan = tinggi satu tokoh (T).

Garis tinta memakai dua kulit terbalik. Kulit tebal didorong menjauhi kamera pada garis pandang
yang sama, jadi hanya terlihat di luar siluet. Kulit tipis tetap di tempatnya dan menjadi garis dalam.
"""
import math
import bpy, bmesh
import numpy as np
from mathutils import Vector
from lokasi import KAIN
from kepala import bentuk_kepala

KAM = np.array([0.0, 0.0, 0.85])
CAHAYA = np.array([0.60, -0.45, 0.66]); CAHAYA /= np.linalg.norm(CAHAYA)
SKALA_VOXEL = 1.0
_g = {}


def n(v):
    v = np.asarray(v, float); return v / (np.linalg.norm(v) + 1e-12)


def gambar(nama, data=False):
    if nama not in _g:
        _g[nama] = bpy.data.images.load(f"{KAIN}/{nama}.png")
        if data: _g[nama].colorspace_settings.name = "Non-Color"
    return _g[nama]


def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1,)


def bahan(nama, tekstur=None, w="#ffffff", bayang="#b59a98", ambang=0.05, rim=0.0, turun=None, cahaya=None, pantul=None, lengan=None, jatuh=False, tepi="#fff0c4"):
    """Dua nada bertepi tegas, tanpa lampu. `turun` = (z atas, z bawah, warna) untuk gradasi gelap."""
    if nama in bpy.data.materials: return bpy.data.materials[nama]
    m = bpy.data.materials.new(nama); m.use_nodes = True
    t = m.node_tree; N, L = t.nodes, t.links; N.clear()
    o, e = N.new("ShaderNodeOutputMaterial"), N.new("ShaderNodeEmission"); L.new(e.outputs[0], o.inputs[0])
    geo = N.new("ShaderNodeNewGeometry")

    def mat(op, a, b):
        x = N.new("ShaderNodeMath"); x.operation = op
        for i, v in enumerate((a, b)):
            if isinstance(v, (int, float)): x.inputs[i].default_value = v
            else: L.new(v, x.inputs[i])
        return x.outputs[0]

    def titik(v):
        d = N.new("ShaderNodeVectorMath"); d.operation = "DOT_PRODUCT"; L.new(geo.outputs["Normal"], d.inputs[0])
        if hasattr(v, "is_output"): L.new(v, d.inputs[1])
        else: d.inputs[1].default_value = tuple(v)
        return d.outputs["Value"]

    def aduk(f, a, b, mode="MIX"):
        x = N.new("ShaderNodeMix"); x.data_type = "RGBA"; x.blend_type = mode
        for i, v in ((0, f), (6, a), (7, b)):
            if isinstance(v, (int, float, tuple)): x.inputs[i].default_value = v
            else: L.new(v, x.inputs[i])
        return x.outputs[2]

    nl = titik(cahaya if cahaya is not None else CAHAYA)
    terang = mat("GREATER_THAN", nl, ambang)
    if tekstur:
        a = N.new("ShaderNodeTexImage"); a.image = gambar(tekstur); dasar = a.outputs[0]
        b = N.new("ShaderNodeTexImage"); b.image = gambar(tekstur + "_b", True)
        c = b.outputs[0]
        if lengan:  # bentuk hasil `sambung`: tekstur badan dan lengan pada satu permukaan
            uv, at, gl = N.new("ShaderNodeUVMap"), N.new("ShaderNodeAttribute"), N.new("ShaderNodeAttribute")
            uv.uv_map, at.attribute_name, gl.attribute_name = "uv2", "lengan", "gelap"; di = mat("GREATER_THAN", at.outputs["Fac"], 0.7)
            a2, b2 = N.new("ShaderNodeTexImage"), N.new("ShaderNodeTexImage"); a2.image, b2.image = gambar(lengan), gambar(lengan + "_b", True)
            for x in (a2, b2): L.new(uv.outputs[0], x.inputs[0])
            dasar = aduk(di, dasar, a2.outputs[0]); c = mat("MAXIMUM", aduk(di, c, b2.outputs[0]), mat("GREATER_THAN", gl.outputs["Fac"], 0.5))
        terang = mat("MULTIPLY", terang, mat("SUBTRACT", 1.0, c))
    else:
        dasar = lin(w)
        if jatuh:
            gl = N.new("ShaderNodeAttribute"); gl.attribute_name = "gelap"; terang = mat("MULTIPLY", terang, mat("LESS_THAN", gl.outputs["Fac"], 0.5))
    gelap = aduk(1.0, dasar, lin(bayang), "MULTIPLY")
    if pantul is not None:  # tepi pantulan di dalam bayangan
        gelap = aduk(mat("MULTIPLY", mat("LESS_THAN", nl, pantul), 0.38), gelap, dasar)
    c = aduk(terang, gelap, dasar)
    if rim:
        r = mat("MULTIPLY", mat("LESS_THAN", titik(geo.outputs["Incoming"]), rim), mat("GREATER_THAN", nl, 0.42))
        if lengan:  # tanpa garis terang di lekuk kain
            ck = N.new("ShaderNodeAttribute"); ck.attribute_name = "cekung"; r = mat("MULTIPLY", r, mat("LESS_THAN", ck.outputs["Fac"], 0.25))
        c = aduk(mat("MULTIPLY", r, 0.8), c, lin(tepi))
    if turun:
        s = N.new("ShaderNodeSeparateXYZ"); L.new(geo.outputs["Position"], s.inputs[0])
        r = N.new("ShaderNodeMapRange"); L.new(s.outputs[2], r.inputs[0])
        r.inputs[1].default_value, r.inputs[2].default_value = turun[0], turun[1]
        c = aduk(r.outputs[0], c, aduk(1.0, c, lin(turun[2]), "MULTIPLY"))
    L.new(c, e.inputs[0])
    return m


def bahan_tinta(nama, hangat):
    """Tinta hitam yang sedikit cokelat di sisi terang, seperti silau pada acuan."""
    if nama in bpy.data.materials: return bpy.data.materials[nama]
    m = bpy.data.materials.new(nama); m.use_nodes = True; m.use_backface_culling = True
    t = m.node_tree; N, L = t.nodes, t.links; N.clear()
    o, e, g, d, r, x = (N.new(k) for k in ("ShaderNodeOutputMaterial", "ShaderNodeEmission", "ShaderNodeNewGeometry", "ShaderNodeVectorMath", "ShaderNodeMapRange", "ShaderNodeMix"))
    d.operation = "DOT_PRODUCT"; d.inputs[1].default_value = tuple(-CAHAYA); L.new(g.outputs["Normal"], d.inputs[0])
    r.inputs[1].default_value, r.inputs[2].default_value = 0.1, 0.95; L.new(d.outputs["Value"], r.inputs[0])
    x.data_type = "RGBA"; x.inputs[6].default_value = lin("#0a0404"); x.inputs[7].default_value = lin(hangat)
    L.new(r.outputs[0], x.inputs[0]); L.new(x.outputs[2], e.inputs[0]); L.new(e.outputs[0], o.inputs[0])
    return m


class Lapis:
    """Kumpulan benda yang dirender menjadi satu gambar tembus pandang."""

    def __init__(s, nama, tebal, dalam=0.45, dorong=1.4, hangat="#3a2612"):
        s.nama, s.tebal, s.dalam, s.dorong, s.hangat = nama, tebal, dalam, dorong, hangat
        s.k = bpy.data.collections.new(nama); bpy.context.scene.collection.children.link(s.k)

    def mesh(s, nama, v, f, uv=None, mat=None, halus=True, garis=1.0, luar=True, dalam=1.0):
        me = bpy.data.meshes.new(nama); me.from_pydata([tuple(p) for p in v], [], [tuple(q) for q in f]); me.validate(); me.update()
        if uv is not None:
            l = me.uv_layers.new(name="uv"); l.data.foreach_set("uv", np.asarray(uv, np.float32).ravel())
        bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
        me.polygons.foreach_set("use_smooth", [halus] * len(me.polygons))
        ob = bpy.data.objects.new(nama, me); s.k.objects.link(ob)
        if mat: me.materials.append(mat)
        if garis: s.tinta(ob, garis, luar, dalam)
        return ob

    def tinta(s, ob, garis=1.0, luar=True, dalam=1.0):
        me = ob.data; N = len(me.vertices)
        v = np.empty(N * 3); me.vertices.foreach_get("co", v); v = v.reshape(-1, 3)
        q = np.empty(N * 3); me.vertices.foreach_get("normal", q); q = q.reshape(-1, 3)
        # Lebih tebal di sisi yang membelakangi cahaya, sedikit goyah seperti tangan.
        berat = 1.0 + 0.42 * np.clip(-(q @ CAHAYA), -0.55, 1) + 0.07 * np.sin(v[:, 0] * 31 + v[:, 2] * 23 + v[:, 1] * 17)
        luas = np.array([p.area for p in me.polygons])
        lg_attr = me.attributes.get("lengan")
        ck_attr = me.attributes.get("cekung")
        if lg_attr is not None and ck_attr is not None:
            lg = np.empty(N, np.float32); lg_attr.data.foreach_get("value", lg)
            ck = np.empty(N, np.float32); ck_attr.data.foreach_get("value", ck)
            lipat_dalam = np.clip(lg * ck, 0.0, 1.0)
            f_luar = [tuple(p.vertices)[::-1] for p in me.polygons]
            f_dalam = [
                tuple(p.vertices)[::-1]
                for p in me.polygons
                if not (lg[list(p.vertices)].mean() > 0.5 and ck[list(p.vertices)].mean() > 0.45)
            ]
        else:
            lipat_dalam = None
            batas = np.median(luas) * 0.35 if ob.name.startswith("lengan") else 0
            f_luar = [tuple(p.vertices)[::-1] for p, a in zip(me.polygons, luas) if a >= batas]
            f_dalam = f_luar
        for nama, t, d, faces in (
            ("luar", s.tebal * garis, s.dorong, f_luar),
            ("dalam", s.tebal * s.dalam * garis * dalam, 1.0, f_dalam),
        ):
            if (nama == "luar" and not luar) or t <= 0 or not faces: continue
            b = berat * (1.0 - 0.75 * lipat_dalam) if (nama == "dalam" and lipat_dalam is not None) else berat
            w = v + q * (t * b)[:, None]; w = KAM + (w - KAM) * d
            m2 = bpy.data.meshes.new(ob.name + nama); m2.from_pydata([tuple(p) for p in w], [], faces); m2.update()
            m2.polygons.foreach_set("use_smooth", [True] * len(m2.polygons))
            m2.materials.append(bahan_tinta("tinta" + s.nama, s.hangat)); s.k.objects.link(bpy.data.objects.new(ob.name + nama, m2))


def catmull(P, m):
    P = np.asarray(P, float); P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); o = []
    for i in range(1, len(P) - 2):
        for t in np.linspace(0, 1, 24, endpoint=False):
            a, b, c, d = P[i - 1:i + 3]
            o.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    o.append(P[-2]); o = np.array(o)
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(o[:, :3], axis=0), axis=1))]; u = np.linspace(0, L[-1], m)
    return np.stack([np.interp(u, L, o[:, k]) for k in range(o.shape[1])], 1)


def tabung(lap, nama, knot, mat, depan=(0, -1, 0), nv=72, nu=64, bulat=(0.0, 0.0), pangkat=1.0, **kw):
    """Bentuk dari garis tengah. Tiap knot: x, y, z, jari-jari samping, jari-jari depan."""
    P = catmull(knot, nu); c, r = P[:, :3], np.maximum(P[:, 3:5], 1e-4)
    t = np.gradient(c, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]
    for u, sisi in ((bulat[0], 0), (bulat[1], 1)):  # ujung membulat
        if u:
            L = np.linalg.norm(c - c[0 if sisi == 0 else -1], axis=1); k = np.clip(L / u, 0, 1); r = r * np.sqrt(np.maximum(1 - (1 - k) ** 2, 1e-4))[:, None]
    V, F, UV = [], [], []
    for i in range(nu):
        f = np.asarray(depan, float); f = n(f - t[i] * (f @ t[i])); s = np.cross(f, -t[i])
        for j in range(nv):
            a = 2 * math.pi * j / nv; x, y = math.sin(a), -math.cos(a)
            if pangkat != 1: x, y = (math.copysign(abs(q) ** pangkat, q) for q in (x, y))
            V.append(c[i] + s * r[i, 0] * x + f * r[i, 1] * y)
    for i in range(nu - 1):
        for j in range(nv):
            k = (j + 1) % nv; F.append((i * nv + j, i * nv + k, (i + 1) * nv + k, (i + 1) * nv + j))
            UV += [(j / nv, 1 - i / (nu - 1)), ((j + 1) / nv, 1 - i / (nu - 1)), ((j + 1) / nv, 1 - (i + 1) / (nu - 1)), (j / nv, 1 - (i + 1) / (nu - 1))]
    for i, u in ((0, 1.0), (nu - 1, 0.0)):
        k = len(V); V.append(c[i])
        for j in range(nv): F.append((i * nv + j, i * nv + (j + 1) % nv, k)); UV += [(j / nv, u), ((j + 1) / nv, u), ((j + 0.5) / nv, u)]
    return lap.mesh(nama, V, F, None if kw.pop("tanpa_uv", False) else UV, mat, **kw), P


def urai(depan, atas=(0, 0, 1)):
    f = n(depan); u = np.asarray(atas, float); u = n(u - f * (u @ f)); return f, np.cross(f, u), u


def kisi(lap, nama, fn, a, b, mat, tutup=False, tebal=0.0, **kw):
    """Permukaan dari fungsi (a, b) dalam 0..1 menjadi titik. `tebal` menutupnya menjadi pelat."""
    V = [fn(i / a, j / b) for j in range(b + 1) for i in range(a + 1)]; F, UV = [], []
    for j in range(b):
        for i in range(a):
            q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            F.append([y * (a + 1) + x for x, y in q]); UV += [(x / a, 1 - y / b) for x, y in q]
    if not tebal: return lap.mesh(nama, V, F, UV, mat, **kw)
    V = np.array(V); me = bpy.data.meshes.new("x"); me.from_pydata([tuple(p) for p in V], [], F)
    bm = bmesh.new(); bm.from_mesh(me)
    if tutup: bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bm.normal_update(); bm.to_mesh(me); N = np.array([v.normal for v in me.vertices]); bm.free()
    if tutup:  # jahitan: normal rata-rata pada tepi yang berimpit
        P = V.reshape(b + 1, a + 1, 3); du = np.roll(P[:, :-1], -1, 1) - np.roll(P[:, :-1], 1, 1); dv = np.gradient(P[:, :-1], axis=0)
        N = np.cross(du, dv); N /= np.linalg.norm(N, axis=2)[..., None] + 1e-9; N = np.concatenate([N, N[:, :1]], 1).reshape(-1, 3)
    m = len(V); W = V - N * tebal; F2 = [[x + m for x in f[::-1]] for f in F]; UV2 = []
    for k in range(len(F)): UV2 += UV[k * 4:k * 4 + 4][::-1]
    tepi = [[(i, b) for i in range(a + 1)], [(i, 0) for i in range(a + 1)][::-1]] + ([] if tutup else [[(0, j) for j in range(b + 1)], [(a, j) for j in range(b + 1)][::-1]])
    F3, UV3 = [], []
    for d in tepi:
        for p, q in zip(d, d[1:]):
            x, y = p[1] * (a + 1) + p[0], q[1] * (a + 1) + q[0]; F3.append([x, y, y + m, x + m]); UV3 += [(p[0] / a, 1 - p[1] / b), (q[0] / a, 1 - q[1] / b)] + [(q[0] / a, 1 - q[1] / b), (p[0] / a, 1 - p[1] / b)]
    return lap.mesh(nama, np.vstack([V, W]), F + F2 + F3, UV + UV2 + UV3, mat, **kw)


def bola(lap, nama, c, r, mat, nv=48, depan=None, muka=False, atas=(0, 0, 1), **kw):
    r = np.broadcast_to(np.asarray(r, float), 3); f, s, u = urai(depan if depan is not None else (0, -1, 0), atas); V, F, UV = [], [], []
    for i in range(nv + 1):
        b = math.pi * i / nv
        for j in range(nv * 2):
            a = math.pi * j / nv; V.append(np.array([math.sin(b) * math.sin(a), -math.sin(b) * math.cos(a), math.cos(b)]))
    V = np.array(V); m = nv * 2
    for i in range(nv):
        for j in range(m):
            q = [(i, j), (i, (j + 1) % m), (i + 1, (j + 1) % m), (i + 1, j)]
            if i == 0: q = [q[0], q[2], q[3]]
            if i == nv - 1: q = [q[0], q[1], q[3]]
            k = [x * m + y for x, y in q]; F.append(k)
            if muka:
                ok = V[k][:, 1].mean() > 0.02; UV += [(0.5 - p[0] / 2, 0.5 + p[2] / 2) if ok else (0.02, 0.98) for p in V[k]]
            else: UV += [((j + (1 if y != j else 0)) / m, 1 - x / nv) for x, y in q]
    if muka:
        V = np.asarray([bentuk_kepala(*v) for v in V])
    W = np.asarray(c, float) + V[:, :1] * s * r[0] + V[:, 1:2] * f * r[1] + V[:, 2:] * u * r[2]
    ob = lap.mesh(nama, W, F, UV, mat, **kw); return ob


def lebur(lap, nama, bagian, mat, voxel=0.0025, k=0.003, k_antar=None, **kw):
    """Satukan kapsul (titik a, titik b, jari-jari a, jari-jari b) dengan smooth minimum, untuk tangan."""
    import openvdb as vdb
    voxel = voxel * SKALA_VOXEL
    A, B = (np.array([b[i] for b in bagian], float) for i in (0, 1)); R = np.array([b[2:] for b in bagian]); m = R.max() + 5 * voxel + k
    lo = np.floor((np.minimum(A, B).min(0) - m) / voxel).astype(int); hi = np.ceil((np.maximum(A, B).max(0) + m) / voxel).astype(int)
    G = np.stack(np.meshgrid(*[np.arange(a, b + 1) * voxel for a, b in zip(lo, hi)], indexing="ij"), -1)

    def kapsul(a, b, ra, rb):
        s = b - a; t = np.clip((G - a) @ s / (s @ s), 0, 1)
        return np.linalg.norm(G - a - s * t[..., None], axis=-1) - (ra + (rb - ra) * t)

    def smin(p, q, kk):
        if kk <= 1e-6:
            return np.minimum(p, q)
        return np.minimum(p, q) - (1 - np.minimum(np.abs(p - q) / (4 * kk), 1)) ** 2 * kk

    d_telapak = kapsul(A[0], B[0], *R[0])
    if len(A) == 1:
        d = d_telapak
    else:
        kj = k * 0.25 if k_antar is None else k_antar
        d_jari = kapsul(A[1], B[1], *R[1])
        for a, b, (ra, rb) in zip(A[2:], B[2:], R[2:]):
            d_jari = smin(d_jari, kapsul(a, b, ra, rb), kj)
        d = smin(d_telapak, d_jari, k)
    g = vdb.FloatGrid(1.0); g.copyFromArray(d.astype(np.float32), ijk=tuple(int(x) for x in lo)); g.transform = vdb.createLinearTransform(voxel)
    V, T, Q = g.convertToPolygons(0.0, 0.0); F = [tuple(int(x) for x in q) for q in list(T) + list(Q)]
    e = np.array([(f[i], f[(i + 1) % len(f)]) for f in F for i in range(len(f))]); V = _haluskan(V.astype(float), e, np.bincount(e.ravel(), minlength=len(V)), 4)
    return lap.mesh(nama, V, F, None, mat, **kw)


# Jari dalam sumbu lokal: x ke ujung jari, y ke jempol, z ke punggung tangan. Satuan = panjang tangan.
TANGAN = {
    "buka": [((0, 0, 0), (0.34, 0, 0), .20, .27), ((0.36, .20, 0), (0.86, .30, .02), .105, .085), ((0.44, .06, 0), (0.98, .08, .02), .105, .085), ((0.42, -.09, 0), (0.90, -.16, .02), .10, .08), ((0.34, -.20, 0), (0.70, -.38, .02), .09, .075), ((0.14, .16, 0), (0.42, .50, -.06), .11, .085)],
    "genggam": [((0, 0, 0), (0.34, 0, 0), .20, .27), ((0.44, .20, .04), (0.50, .20, -.24), .12, .11), ((0.48, .06, .05), (0.53, .06, -.26), .12, .11), ((0.45, -.08, .04), (0.50, -.09, -.25), .115, .105), ((0.39, -.21, .02), (0.43, -.22, -.21), .105, .09), ((0.20, .20, -.10), (0.46, .24, -.33), .11, .095)],
    "telapak": [((0, 0, 0), (0.34, 0, 0), .18, .25), ((0.38, .20, 0), (0.86, .23, -.05), .105, .085), ((0.44, .06, 0), (0.94, .065, -.06), .105, .085), ((0.42, -.08, 0), (0.88, -.10, -.06), .10, .08), ((0.36, -.20, 0), (0.72, -.27, -.05), .09, .075), ((0.14, .16, 0), (0.50, .46, -.02), .11, .085)],
    "tunjuk": [((0, 0, 0), (0.34, 0, 0), .20, .26), ((0.40, .19, .02), (1.12, .24, .05), .115, .085), ((0.48, .05, .05), (0.52, .05, -.24), .12, .11), ((0.45, -.09, .04), (0.49, -.09, -.24), .115, .105), ((0.39, -.21, .02), (0.42, -.21, -.20), .105, .09), ((0.20, .18, -.10), (0.50, .20, -.26), .11, .09)],
}


# Garis di antara jari yang terlipat, dalam sumbu lokal yang sama.
RUAS = {
    "genggam": [[(.50, y, .21), (.59, y, .14), (.64, y, .04), (.66, y, -.08)] for y in (.13, -.01, -.15)],
    "tunjuk": [[(.50, .12, .19), (.60, .125, .10), (.65, .125, -.04)], [(.50, -.03, .19), (.61, -.03, .09), (.67, -.03, -.06)]],
    # Celah jari di punggung tangan, dari pangkal ruas sampai ujung yang terbuka.
    "buka": [], "telapak": [[(.54, y, .11), (.66, y, .07), (.80, y * 1.08, .03)] for y in (.13, -.01, -.15)],
}


def tangan(lap, nama, p, arah, punggung, bentuk, mat, k=0.105, kanan=False, ruas=True, **kw):
    x = n(arah); z = np.asarray(punggung, float); z = n(z - x * (z @ x)); y = np.cross(z, x) * (-1 if kanan else 1)
    g = lambda q: np.asarray(p, float) + (x * q[0] + y * q[1] + z * q[2]) * k
    ob = lebur(lap, nama, [(g(a), g(b), ra * k, rb * k) for a, b, ra, rb in TANGAN[bentuk]], mat, voxel=k * 0.022, k=k * 0.028, **kw)
    for i, r in enumerate(RUAS[bentuk] if ruas else ()):
        try: goresan_kain(lap, f"ruas_{nama}{i}", ob, [g(q) for q in r[::-1]], k * 0.014, 0)  # dari garis luar, meruncing ke punggung tangan
        except (ValueError, IndexError): pass  # ruas menghadap ke belakang
    return ob, g


# --- Sambungan: badan dan lengan menjadi satu permukaan -------------------------------------

class _Tampung:
    """Pengganti Lapis: menyimpan bentuk tanpa memasukkannya ke adegan."""
    def mesh(s, nama, v, f, uv=None, mat=None, **_): return np.asarray(v, float), [list(q) for q in f], uv


def bagian(knot, **kw):
    """Bentuk tabung mentah untuk `sambung`."""
    return tabung(_Tampung(), "x", knot, None, **kw)[0]


def _uv_terdekat(V, sumber):
    from mathutils.bvhtree import BVHTree
    from mathutils.geometry import barycentric_transform
    v, f, uv = sumber; tri, tuv, k = [], [], 0
    for q in f:
        u = uv[k:k + len(q)]; k += len(q)
        for i in range(1, len(q) - 1): tri.append((q[0], q[i], q[i + 1])); tuv.append((u[0], u[i], u[i + 1]))
    P = [Vector(p) for p in v]; b = BVHTree.FromPolygons(P, tri); o = np.empty((len(V), 2))
    for i, p in enumerate(V):
        h, _, t, _ = b.find_nearest(p); a = tri[t]
        o[i] = barycentric_transform(h, P[a[0]], P[a[1]], P[a[2]], *(Vector((*u, 0)) for u in tuv[t]))[:2]
    return o


def sambung(lap, nama, badan, lengan, mat, k=0.018, voxel=0.0034, kepala=None, jauh=0.22, garis=1.0, bahu=None):
    """Satukan badan dan lengan dengan smooth minimum kuadrat (Quilez), jadi tidak ada ujung lengan di dalam badan.

    Tiap titik menyimpan UV badan, UV lengan, bobot `lengan` 0..1, dan `gelap` (bayangan jatuh dari lengan dan kepala).
    """
    import openvdb as vdb
    from mathutils.bvhtree import BVHTree
    voxel = voxel * SKALA_VOXEL
    semua = np.vstack([badan[0]] + [l[0] for l in lengan]); m = 6 * voxel + k
    lo = np.floor((semua.min(0) - m) / voxel).astype(int); n3 = np.ceil((semua.max(0) + m) / voxel).astype(int) - lo + 1; lebar = 4 * k / voxel + 4

    def jarak(b):
        t = np.array([(q[0], q[i], q[i + 1]) for q in b[1] for i in range(1, len(q) - 1)], np.uint32)
        g = vdb.FloatGrid.createLevelSetFromPolygons(b[0].astype(np.float32), triangles=t, transform=vdb.createLinearTransform(voxel), halfWidth=float(lebar))
        a = np.empty(n3, np.float32); g.copyToArray(a, ijk=tuple(int(x) for x in lo)); return a
    da = jarak(badan); dl = [jarak(l) for l in lengan]
    if bahu is not None and len(bahu) == len(dl):  # tiap lengan hanya melebur di bahunya sendiri
        G = np.stack(np.meshgrid(*[(np.arange(m) + a) * voxel for m, a in zip(n3, lo)], indexing="ij"), -1)
        d = da.copy()
        bobot = np.zeros_like(da)
        for l_sdf, b_pt in zip(dl, bahu):
            r = np.linalg.norm(G - np.asarray(b_pt), axis=-1)
            km = k * np.clip(1.0 - (r - .10) / .06, 0.0, 1.0)
            h = np.where(km > 1e-6, np.maximum(0.0, 1.0 - np.abs(d - l_sdf) / np.maximum(4.0 * km, 1e-6)), 0.0)
            w = h * h
            bobot = np.where(d < l_sdf, np.maximum(bobot, w / 2), 1.0 - w / 2)
            d = np.minimum(d, l_sdf) - w * km
    else:
        db = np.min(dl, 0)
        if bahu is not None:
            G = np.stack(np.meshgrid(*[(np.arange(m) + a) * voxel for m, a in zip(n3, lo)], indexing="ij"), -1)
            r = np.min([np.linalg.norm(G - np.asarray(b), axis=-1) for b in bahu], 0)
            km = k * np.clip(1.0 - (r - .10) / .06, 0.0, 1.0)
            h = np.where(km > 1e-6, np.maximum(0.0, 1.0 - np.abs(da - db) / np.maximum(4.0 * km, 1e-6)), 0.0)
            w = h * h
            d = np.minimum(da, db) - w * km
            bobot = np.where(da < db, w / 2, 1.0 - w / 2)
        else:
            h = 1 - np.minimum(np.abs(da - db) / (4 * k), 1); w = h * h
            d = np.minimum(da, db) - w * k; bobot = np.where(da < db, w / 2, 1 - w / 2)
    g = vdb.FloatGrid(float(lebar * voxel)); g.copyFromArray(d, ijk=tuple(int(x) for x in lo)); g.transform = vdb.createLinearTransform(voxel)
    V, T, Q = g.convertToPolygons(0.0, 0.0); V = V.astype(float); F = [tuple(int(x) for x in q) for q in T] + [tuple(int(x) for x in q) for q in Q]

    def ambil(a, P):  # trilinear
        q = np.clip(P / voxel - lo, 0, np.array(n3) - 1.001); i = q.astype(int); r = q - i; o = 0
        for x in (0, 1):
            for y in (0, 1):
                for z in (0, 1): o = o + a[i[:, 0] + x, i[:, 1] + y, i[:, 2] + z] * np.abs(1 - x - r[:, 0]) * np.abs(1 - y - r[:, 1]) * np.abs(1 - z - r[:, 2])
        return o
    N = np.stack([ambil(x, V) for x in np.gradient(d)], 1); N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9; bl = ambil(bobot, V)
    # Bayangan jatuh: sinar pendek ke arah cahaya, lalu tepinya dihaluskan.
    e = np.array([(f[i], f[(i + 1) % len(f)]) for f in F for i in range(len(f))]); jml = np.bincount(e.ravel(), minlength=len(V))
    V = _haluskan(V, e, jml, 9); akar = np.arange(len(V))  # buang gelembung kecil yang terlepas
    while True:
        b = akar.copy(); np.minimum.at(b, e[:, 0], akar[e[:, 1]]); np.minimum.at(b, e[:, 1], akar[e[:, 0]]); b = b[b]
        if (b == akar).all(): break
        akar = b
    u, c = np.unique(akar, return_counts=True)
    if len(u) > 1:
        print("LAPIS bagian terpisah:", sorted(c)[::-1]); s = akar == u[c.argmax()]; no = np.cumsum(s) - 1; F = [tuple(int(no[x]) for x in f) for f in F if s[f[0]]]; V, N, bl = V[s], N[s], bl[s]
        e = np.array([(f[i], f[(i + 1) % len(f)]) for f in F for i in range(len(f))]); jml = np.bincount(e.ravel(), minlength=len(V))
    euler = len(V) - len(np.unique(np.sort(e, 1), axis=0)) + len(F)  # 2 = satu bentuk tertutup tanpa lubang
    print(f"LAPIS sambungan {lap.nama}: {'satu permukaan' if euler == 2 else f'PERIKSA {nama}, euler {euler}'}, {len(V)} titik")
    ce = _haluskan((np.einsum("ij,ij->i", _haluskan(V, e, jml, 10) - V, N) > voxel * .006).astype(float)[:, None], e, jml, 8)[:, 0]
    b = BVHTree.FromPolygons([Vector(p) for p in V], F); sinar = Vector(CAHAYA); gl = np.zeros(len(V))
    for i, (p, q) in enumerate(zip(V, N)):
        if q @ CAHAYA <= 0: continue
        o = p + q * voxel * 2.5; kena = b.ray_cast(Vector(o), sinar, jauh)[0] is not None
        if not kena and kepala is not None:
            c = kepala[0] - o; t = c @ CAHAYA; kena = t > 0 and np.linalg.norm(c - CAHAYA * t) < kepala[1]
        gl[i] = kena
    gl = _haluskan(gl[:, None], e, jml, 14)[:, 0]
    u1 = _uv_terdekat(V, badan); u2 = np.zeros((len(V), 2)); dekat = np.full(len(V), 9.0)
    for l, x in zip(lengan, dl):
        x = np.abs(ambil(x, V)); s = x < dekat; u2[s] = _uv_terdekat(V[s], l); dekat = np.minimum(dekat, x)

    def rata(u, kali=10):  # UV hasil proyeksi bergerigi di daerah sambungan: ratakan pada lingkaran
        c = _haluskan(np.c_[np.cos(u[:, 0] * 2 * math.pi), np.sin(u[:, 0] * 2 * math.pi), u[:, 1]], e, jml, kali)
        return np.c_[np.arctan2(c[:, 1], c[:, 0]) / (2 * math.pi) % 1, c[:, 2]]
    u1, u2 = rata(u1), rata(u2)

    def loop(u):  # samakan putaran di jahitan
        o = []
        for f in F:
            a = u[list(f)].copy(); a[:, 0] -= np.round(a[:, 0] - a[0, 0]); o.append(a)
        return np.vstack(o)
    ob = lap.mesh(nama, V, F, loop(u1), mat, garis=0); me = ob.data
    me.uv_layers.new(name="uv2").data.foreach_set("uv", loop(u2).astype(np.float32).ravel())
    for a, x in (("lengan", bl), ("gelap", gl), ("cekung", ce)): me.attributes.new(a, "FLOAT", "POINT").data.foreach_set("value", x.astype(np.float32))
    if garis: lap.tinta(ob, garis)
    return ob


def _haluskan(x, e, jml, kali):
    for _ in range(kali):
        y = np.zeros_like(x)
        for k in range(x.shape[1]): y[:, k] = np.bincount(e[:, 0], x[e[:, 1], k], len(x)) + np.bincount(e[:, 1], x[e[:, 0], k], len(x))
        x = 0.4 * x + 0.6 * y / jml[:, None]
    return x


def di_permukaan(ob, P, lompat=0.0, badan=False):
    """Tempelkan titik ke permukaan yang terlihat kamera. Hasil: posisi dan normal; titik yang meleset dibuang.

    `badan` menembus lengan yang menyilang, jadi tali tetap berada di bawah lengan."""
    from mathutils.bvhtree import BVHTree
    if "bvh" not in _g: _g["bvh"] = {}
    if ob.name not in _g["bvh"]:
        me = ob.data; _g["bvh"][ob.name] = BVHTree.FromPolygons([v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
    b = _g["bvh"][ob.name]; o, q = [], []; lg = ob.data.attributes.get("lengan") if badan else None
    for p in np.asarray(P, float):
        arah = Vector(p - KAM).normalized(); h, nr, i, _ = b.ray_cast(Vector(KAM), arah); x = h
        while lg and x is not None:
            if nr.dot(arah) < 0 and np.mean([lg.data[k].value for k in ob.data.polygons[i].vertices]) < .5: h = x; break
            x, nr2, i, _ = b.ray_cast(x + arah * 1e-4, arah)
            if x is not None: nr = nr2
        else:
            if lg: h, nr, _, _ = b.ray_cast(Vector(KAM), arah)
        if h is not None: o.append(np.array(h) + np.array(nr) * lompat); q.append(np.array(nr))
    return np.array(o), np.array(q)


def _terdekat(ob, p, attr):
    f = _g["bvh"][ob.name].find_nearest(Vector(p))[2]; return float(np.mean([attr.data[i].value for i in ob.data.polygons[f].vertices]))


def potong(knot, sampai):
    """Bagian awal lengan saja, supaya ujungnya tersembunyi di dalam manset."""
    P = catmull(knot, 60)[:int(60 * sampai)]; return P[np.linspace(0, len(P) - 1, 9).astype(int)]


def pita(lap, nama, ob, P, lebar, mat, lompat=0.004, m=48, tepi=0.0, badan=False):
    """Pita yang melekat di kain: tali overall, atau goresan tinta yang meruncing. `lebar(t)` = setengah lebar."""
    C, Q = di_permukaan(ob, catmull(P, m), lompat, badan)
    for _ in range(3): C[1:-1] = (C[:-2] + C[1:-1] * 2 + C[2:]) / 4; Q[1:-1] = (Q[:-2] + Q[1:-1] * 2 + Q[2:]) / 4
    t = np.gradient(C, axis=0); g = KAM - C; s = np.cross(t, g); s /= np.linalg.norm(s, axis=1)[:, None]; g /= np.linalg.norm(g, axis=1)[:, None]
    u = np.linspace(0, 1, len(C)); o = None
    for x, w, a in ((bahan("goresan" + lap.nama, None, "#0d0605", "#ffffff", -9), tepi, -0.0012), (mat, 0.0, 0.0)):
        if x is not mat and not tepi: continue
        l = np.array([lebar(k) for k in u]) + w; V = np.vstack([C + s * l[:, None] + g * a, C + g * (a + 0.0015), C - s * l[:, None] + g * a]); n_ = len(C)
        F = [(i + j * n_, i + 1 + j * n_, i + 1 + (j + 1) * n_, i + (j + 1) * n_) for j in (0, 1) for i in range(n_ - 1)]
        o = lap.mesh(nama, V, F, None, x, garis=0)
        gl = ob.data.attributes.get("gelap")  # pita ikut masuk bayangan yang jatuh di kain
        if gl:
            v = [_terdekat(ob, p, gl) for p in V[n_:2 * n_]]; o.data.attributes.new("gelap", "FLOAT", "POINT").data.foreach_set("value", np.tile(v, 3).astype(np.float32))
    return o


def goresan_kain(lap, nama, ob, P, tebal, puncak=0.3):
    """Goresan tinta di atas kain: paling tebal di `puncak`, meruncing ke dua ujung."""
    f = lambda x: tebal * min(1, x / puncak) ** 0.8 * max(0.0, min(1, (1 - x) / (1 - puncak))) ** 0.9 if puncak else tebal * (1 - x) ** 0.9
    return pita(lap, nama, ob, P, f, bahan("goresan" + lap.nama, None, "#0d0605", "#ffffff", -9), 0.0025, 60)


def _runcing(l, naik=.22, turun=.95):
    """Setengah lebar goresan yang meruncing di kedua ujung."""
    return lambda x: l * min(1, x / naik) ** .7 * (1 - x) ** turun


def _lipatan(lap, nama, ob, jejak, mat, tebal, baji, geser):
    """Satu lipatan: baji bayangan panjang di sisi `geser`, lalu goresan tinta di atasnya."""
    m = len(jejak) - 1
    for f in ((lambda: pita(lap, f"baji_{nama}", ob, [p + np.asarray(geser) * math.sin(math.pi * (.12 + .75 * i / m)) for i, p in enumerate(jejak)], _runcing(baji, .30, .8), mat, .0012, 48)) if baji else None,
              lambda: goresan_kain(lap, f"lipat_{nama}", ob, jejak, tebal, .16)):
        try: f and f()
        except (ValueError, IndexError): pass  # lipatan menghadap ke belakang


def lipat_siku(lap, nama, ob, knot, mat, tebal=.0044, kali=1.0):
    """Lipatan menyebar dari lekuk siku. Lengan lurus hanya mendapat satu lipatan pendek."""
    P = catmull(knot, 60); c, r = P[:, :3], P[:, 3]; t = np.gradient(c, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]
    m = max(range(20, 50), key=lambda i: np.linalg.norm(t[i + 6] - t[i - 6])); g = n(KAM - c[m]); d = t[m + 6] - t[m - 6]; tekuk = np.linalg.norm(d); d = n(d - g * (d @ g)); s = np.cross(g, d); R = r[m] * kali
    isi = ((-.20, -30, 1.75, .17, .26), (.10, 16, 1.35, .10, -.15), (.42, 52, 1.15, 0, 0)) if tekuk > .32 else ((0, -14, 1.25, .11, .18),)
    for j, (geser, sudut, L, baji, sisi) in enumerate(isi):
        a = math.radians(sudut); e = -d * math.cos(a) + s * math.sin(a); q = np.cross(g, e); A = c[m] + d * R * 1.08 + s * geser * R
        jejak = [A + (e * x + q * .22 * math.sin(x / L * 2.4) * (1 if sudut < 10 else -1)) * R for x in np.linspace(0, L, 7)]
        _lipatan(lap, f"{nama}{j}", ob, jejak, mat, tebal * (1, .8, .6)[j], R * baji, q * R * sisi)


def lipat_ketiak(lap, nama, ob, knot, mat, tebal=.0044):
    """Lipatan dari ketiak ke dada. `knot` adalah garis tengah lengan."""
    P = catmull(knot, 60); c, r = P[:, :3], P[:, 3]; g = n(KAM - c[20]); s = 1 if c[25][0] > 0 else -1
    tr = c[24] - c[8]; tr = n(tr - g * (tr @ g)); b = np.cross(g, tr); b = b if b[2] < 0 or (abs(b[2]) < .3 and b[0] * s < 0) else -b  # b = ke bawah lengan
    if n(c[45] - c[8])[2] < -.88: return  # lengan menggantung: garis lengan sudah cukup
    A = c[23] + b * r[23] * .98; R = .055
    for j, (sudut, L, baji) in enumerate(((150, 1.05, .15),) + (((62, 1.3, 0),) if tr[2] > -.1 else ())):  # lengan terangkat: satu lagi ke arah siku
        a = math.radians(sudut); e = tr * math.cos(a) - b * math.sin(a) * .62; q = np.cross(g, n(e)); q = q if q[2] < 0 else -q
        jejak = [A + (e * x - q * .20 * math.sin(x / L * 2.6)) * R for x in np.linspace(0, L, 7)]
        _lipatan(lap, f"{nama}{j}", ob, jejak, mat, tebal * (1, .7)[j], R * baji, q * R * .22)


def manset(lap, nama, knot, mat, panjang=0.175, lebih=1.05, **kw):
    """Manset sebagai kain terpisah, supaya tepinya tetap tajam."""
    P = catmull(knot, 60); q = P[int(59 * (1 - panjang)):].copy(); q[:, 3:5] *= lebih
    tabung(lap, nama, q[[0, len(q) // 2, -1]], mat, nu=10, **kw)
