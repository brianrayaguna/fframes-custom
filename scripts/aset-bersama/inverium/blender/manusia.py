"""Umpan tokoh: blender -b -P manusia.py -- daftar.json folder_umpan
Tiap bidikan menghasilkan <nama>_id.png, _normal.png, _cahaya.png, _jarak.png, dan <nama>.json (garis wajah dan panjang tulang)."""
import bpy, json, math, os, sys
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rangka import *
ID = ["kosong", "kulit", "mulut", "gigi", "lidah", "mata", "rambut", "atasan", "bawahan", "sabuk", "penutup", "benda", "bibir", "kerah", "benda2", "jenggot"]; NO = {n: i for i, n in enumerate(ID)}
D = Dasar(); E = "expression/units/asian/"
def dua(n, w): return {E + n.format(a): w for a in ("left", "right")}
def pipi(n, w): return {f"cheek/{a}-cheek-{n}": w for a in "lr"}
def mata(n, w): return {f"eyes/{a}-eye-{n}": w for a in "lr"}
EKSPRESI = {
    "tenang": {},
    "senyum": {E + "mouth-corner-puller": 1.25, E + "mouth-open": .32, **dua("eye-{}-slit", .55), **pipi("trans-up", 1.3), **pipi("volume-incr", .7), **dua("eyebrows-{}-up", .25)},
    "takut": {E + "mouth-open": .95, E + "mouth-retraction": .5, **dua("eye-{}-opened-up", 1.25), **dua("eyebrows-{}-inner-up", 1.9), **dua("eyebrows-{}-up", .7), **pipi("inner-decr", .8), "chin/chin-jaw-drop-incr": .5},
    "marah": {E + "mouth-part-later": .95, E + "mouth-upward-retraction": .55, E + "mouth-depression": .5, **dua("eye-{}-slit", .5), **dua("eyebrows-{}-down", 1.9), **dua("nose-{}-elevation", .9), **pipi("trans-up", .6), "chin/chin-prominent-incr": .5},
    "sedih": {E + "mouth-depression": 1.5, E + "mouth-elevation": .5, **dua("eye-{}-closure", .42), **dua("eyebrows-{}-inner-up", 2.1), **pipi("trans-down", .9), **pipi("volume-decr", .5)},
    "bicara": {E + "mouth-open": .62, E + "mouth-protusion": .25, **dua("eyebrows-{}-up", .5), **dua("eye-{}-opened-up", .2)},
}
def sub(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

# ---- bagian dalam mulut, lubang mata, dan garis pertemuannya dengan kulit luar; dihitung sekali
def rongga():
    F = D.grup["body"]; simpan = os.path.join(DATA, "rongga.npz")
    if os.path.exists(simpan): return np.load(simpan)["dalam"]
    semua = F + [f for g in ("helper-l-eye", "helper-r-eye") for f in D.grup[g]]; t = BVHTree.FromPolygons([Vector(v) for v in D.V], semua); o = np.zeros(len(F), bool); r = np.random.default_rng(1)
    A = r.normal(size=(60, 3)); A /= np.linalg.norm(A, axis=1, keepdims=True)
    for i, f in enumerate(F):
        c = D.V[f].mean(0)
        if c[1] < 6.1 or c[2] < .2: continue
        n = satuan(np.cross(D.V[f[1]] - D.V[f[0]], D.V[f[2]] - D.V[f[0]])); a = A[A @ n > .15]; o[i] = sum(t.ray_cast(Vector(c + n * .004), Vector(v), 6)[0] is None for v in a) < len(a) * .06
    np.savez(simpan, dalam=o); return o
DALAM = rongga(); BADAN = D.grup["body"]; _ff = {}
for i, f in enumerate(BADAN):
    for a, b in zip(f, f[1:] + f[:1]): _ff.setdefault((min(a, b), max(a, b)), []).append(i)
TEPI = np.array([e for e, q in _ff.items() if len(q) == 2 and DALAM[q[0]] != DALAM[q[1]]])
def dekat(p, r): v = np.unique(TEPI[(np.linalg.norm((D.V[TEPI].mean(1) - p)[:, :2], axis=1) < r)]); return v
MATA = {}
for s, x in (("L", 1), ("R", -1)):
    q = D.V[np.unique(np.concatenate(D.grup[f"helper-{s.lower()}-eye"]))].mean(0); v = dekat(q, .26); d = D.V[v][:, :2] - q[:2]; r = np.hypot(*d.T); v = v[r > .06]; d = d[r > .06]; a = np.arctan2(d[:, 1], d[:, 0] * x)   # a=0 sudut luar
    MATA[s] = v[np.argsort(a)].tolist()
_m = np.array([0, 6.63, 1.5]); _v = np.unique(TEPI[(np.abs(D.V[TEPI].mean(1)[:, 0]) < .5) & (np.abs(D.V[TEPI].mean(1)[:, 1] - 6.63) < .22) & (D.V[TEPI].mean(1)[:, 2] > 1.2)]); _i, _d = D.target(E + "mouth-open"); _t = np.zeros(len(D.V)); _t[_i] = _d[:, 1]
_ur = lambda v: sorted(v, key=lambda i: D.V[i, 0]); BIBIR = {"bawah": _ur([i for i in _v if _t[i] < -.12]), "atas": _ur([i for i in _v if _t[i] >= -.12])}
ALIS = {}
for s, n in (("L", "left"), ("R", "right")):
    i, d = D.target(E + f"eyebrows-{n}-up"); m = np.linalg.norm(d, axis=1); x = np.abs(D.V[i, 0]); g = []
    for a in np.linspace(.13, .56, 7):   # titik alis: pusat gerakan otot alis pada tiap jarak dari hidung
        k = (np.abs(x - a) < .06) & (D.V[i, 2] > .6) & (D.V[i, 1] > 7.38) & (D.V[i, 1] < 7.72)
        if k.any(): k2 = k & (m > .6 * m[k].max()); g.append(i[k2].tolist())
    ALIS[s] = g
def cari(*t): L = np.arange(13380); return [int(np.argmin(np.linalg.norm(D.V[L] - np.array(q), axis=1))) for q in t]
WAJAH = {f"hidung{s}": cari((.24*x, 6.9, 1.45), (.17*x, 6.88, 1.5), (.09*x, 6.87, 1.54)) for s, x in (("L", 1), ("R", -1))} | {f"pipi{s}": cari((.3*x, 7.0, 1.4), (.37*x, 6.85, 1.36), (.41*x, 6.7, 1.3), (.38*x, 6.56, 1.28)) for s, x in (("L", 1), ("R", -1))}

def jala(nama, V, F, no, halus=1, tebal=0, bahan=None, jatuh=None):
    F = [list(map(int, f)) for f in F]; pakai = np.unique(np.concatenate(F)); peta = -np.ones(len(V), int); peta[pakai] = np.arange(len(pakai)); m = bpy.data.meshes.new(nama)
    m.from_pydata([tuple((v[0], -v[2], v[1])) for v in V[pakai]], [], [[int(peta[i]) for i in f] for f in F]); m.update(); o = bpy.data.objects.new(nama, m); sc.collection.objects.link(o)
    for p in m.polygons: p.use_smooth = True
    o["bahan"] = bahan if bahan is not None else [no] * len(F)
    for i, n in enumerate(o["bahan"]): m.polygons[i].material_index = n
    if jatuh: jatuhkan(o, {**jatuh, "pin": jatuh["pin"][pakai]})
    if tebal: d = o.modifiers.new("t", "SOLIDIFY"); d.thickness = tebal; d.offset = -1
    if halus: d = o.modifiers.new("h", "SUBSURF"); d.levels = d.render_levels = halus
    return o
def jatuhkan(o, q):
    """Jatuhkan kain di atas tubuh yang sudah berpose. Kain dibuat lebih luas daripada tubuh,
    jadi lipatan lahir di tempat kain tertahan: bahu, siku, ikat pinggang. `pin` 1 berarti dijahit."""
    g = o.vertex_groups.new(name="pin")
    for i, w in enumerate(q["pin"]):
        if w > 0: g.add([i], float(w), "REPLACE")
    d = o.modifiers.new("kain", "CLOTH"); c = d.settings; n = int(q.get("bingkai", 22))
    c.quality = 6; c.mass = q.get("berat", .35); c.air_damping = 2.; c.shrink_min = -q.get("lebih", .1); c.vertex_group_mass = "pin"; c.pin_stiffness = 1.
    c.tension_stiffness = c.compression_stiffness = q.get("regang", 18.); c.shear_stiffness = 6.; c.bending_stiffness = q.get("kaku", .6); c.tension_damping = c.compression_damping = 8.; c.bending_damping = .6
    k = d.collision_settings; k.use_collision = True; k.distance_min = .035; k.collision_quality = 3; k.use_self_collision = False
    d.point_cache.frame_start, d.point_cache.frame_end = 1, n; sc.gravity = (0, 0, -q.get("gravitasi", 9.8))
    for f in range(1, n + 1): sc.frame_set(f)
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); v = np.empty(len(o.data.vertices) * 3); m = e.to_mesh(); m.vertices.foreach_get("co", v); e.to_mesh_clear()
    o.modifiers.remove(d); o.data.vertices.foreach_set("co", v); o.data.update(); sc.frame_set(1)
def halusi(F, tingkat, *A):
    """Belah tiap muka menjadi empat, `tingkat` kali; A adalah larik per titik yang ikut dibelah."""
    F = [list(f) if len(f) == 4 else [*f, f[-1]] for f in F]
    for _ in range(tingkat):
        F = np.array(F); n = len(A[0]); E = np.sort(np.concatenate([F[:, [i, (i + 1) % 4]] for i in range(4)]), 1); U, b = np.unique(E, axis=0, return_inverse=True); b = b.reshape(4, -1) + n; m = np.arange(len(F)) + n + len(U)
        A = [np.concatenate([a, a[U].mean(1), a[F].mean(1)]) for a in A]; F = np.concatenate([np.stack([F[:, i], b[i], m, b[i - 1]], 1) for i in range(4)])
    return F, A
def normal(V, F):
    N = np.zeros_like(V)
    for f in F: n = np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]]); N[f] += n
    return N / (np.linalg.norm(N, axis=1, keepdims=True) + 1e-9)
def bola(V, F, c, r, n=8):
    """Tambahkan bola (elips) ke daftar titik dan muka."""
    b = len(V)
    for i in range(n + 1):
        for j in range(n * 2): a, q = math.pi * i / n, math.pi * j / n; V.append(np.array(c) + np.array([math.sin(a) * math.cos(q), math.cos(a), math.sin(a) * math.sin(q)]) * r)
    for i in range(n):
        for j in range(n * 2): k = (j + 1) % (n * 2); F.append([b + i * n * 2 + j, b + i * n * 2 + k, b + (i + 1) * n * 2 + k, b + (i + 1) * n * 2 + j])
def putaran(profil, n=40):
    """Benda putar mengelilingi sumbu y dari daftar (jari-jari, tinggi)."""
    V = [np.array([r * math.cos(a), y, r * math.sin(a)]) for r, y in profil for a in np.linspace(0, math.tau, n, False)]
    return np.array(V), [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(len(profil) - 1) for j in range(n)]

def rambut(t, V):
    """Selubung rambut di ruang istirahat. Garis rambut: tinggi batas menurut kedalaman z."""
    F = [f for f, x in zip(BADAN, DALAM) if not x and D.V[f][:, 1].mean() > 6.4]; B = D.V
    zz, yy = zip(*t.get("garis_rambut", [(-.9, 6.35), (-.1, 6.45), (.2, 6.75), (.3, 7.1), (.42, 7.42), (.6, 7.44), (.74, 7.3), (.86, 7.55), (.98, 7.86), (1.15, 7.98), (1.3, 8.02)])); batas = np.interp(B[:, 2], zz, yy); batas = batas - .12 * np.exp(-((np.abs(B[:, 0]) - .1) / .12) ** 2) * (B[:, 2] > .8)
    telinga = np.zeros(len(B))
    for x in "lr": i, d = D.target(f"ears/{x}-ear-scale-incr"); q = np.linalg.norm(d, axis=1); telinga[i[(q > .02) & (B[i, 1] < 7.42)]] = 1
    pilih = (B[:, 1] > batas - .03) & (telinga < .5); G = [f for f in F if pilih[f].all()]; N = normal(V, G); k = (.05 if t.get("penutup") == "caping" else t.get("tebal_rambut", .2)) * t.get("kepala", 1.5)
    naik = sub(B[:, 1] - batas, -.03, .34) * k + .02; a = np.arctan2(B[:, 0], B[:, 2] - .3); naik = naik * (1 + .22 * np.sin(a * 11 + B[:, 1] * 3)); return V + N * naik[:, None], G
def gumpalan(t, V, H):
    """Ikal, gelung, atau kuncir dari bola-bola; mengikuti tulang kepala."""
    v, f = [], []; m = t.get("rambut", "pendek"); r = np.random.default_rng(t.get("benih", 3)); q = H[D.ix["head"]]; K = lambda x, y, z: V[BADAN_KEPALA].mean(0) + np.array([x, y, z]) * t.get('kepala', 1.5)
    if m == "ikal":
        R, G = rambut({**t, "tebal_rambut": .1}, V); c = np.unique(np.concatenate(G))
        for i in r.permutation(c)[:150]: bola(v, f, R[i], np.full(3, r.uniform(.24, .42)), 6)
    elif m == "gelung":
        bola(v, f, K(0, .98, -.92), (.8, .72, .7), 10); bola(v, f, K(.12, 1.25, -.95), (.5, .42, .48), 8)
    elif m == "kuncir":
        for i in range(9): u = i / 8; bola(v, f, K(.1 * math.sin(u * 4), .1 - 1.5 * u, -1.1 - .25 * math.sin(u * 3)), np.full(3, .52 * (1 - .55 * u) * (1 + .15 * math.sin(i * 2.1))), 7)
    elif m == "panjang":
        for s in (-1, 1):
            for j in range(3):
                for i in range(9): u = i / 8; bola(v, f, K(s * (.78 + .1 * math.sin(u * 3) - .22 * j), .35 - 2.3 * u, -.25 - .36 * j + .1 * math.sin(u * 5 + j)), np.full(3, .36 * (1 - .4 * u)), 7)
    return np.array(v).reshape(-1, 3), f
BADAN_KEPALA = np.unique(np.concatenate([f for f in BADAN if D.V[f][:, 1].mean() > 6.9]))

def bidikan(b):
    global sc
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; nama = b["nama"]; t = b["tokoh"]; p = b.get("pose", {}); data = {"garis": {}, "ukuran": b["ukuran"], "kedip": b.get("kedip", 0)}
    if t:
        tg = dict(t["target"])
        eks = b.get("ekspresi", "tenang"); eks = [(eks, 1)] if isinstance(eks, str) else [(eks[0], 1 - eks[2]), (eks[1], eks[2])]
        for e_, k_ in eks:
            for n, w in EKSPRESI[e_].items(): tg[n] = tg.get(n, 0) + w * k_
        if b.get("kedip"):
            kd = float(b["kedip"])
            for n in list(tg): tg[n] *= 1 - kd if n.startswith(E + "eye-") else 1
            for n, w in dua("eye-{}-closure", kd * 1.45).items(): tg[n] = tg.get(n, 0) + w
        kep = t.get("kepala", 1.5); tan = t.get("tangan", 1.22); V, H, T = D.bentuk(tg, [("neck03", kep), ("wrist.L", tan), ("wrist.R", tan), ("foot.L", 1.08), ("foot.R", 1.08)], t.get("tebal", {"upperarm": 1.15, "lowerarm": 1.12, "lowerleg": 1.1}))
        G, P, info = pose(D, H, T, p); yaw = putar((0, 1, 0), b.get("hadap", 0)); G = yaw @ G; P = P @ yaw.T; L = lambda v: lengkung(D, v, H, G, P); B = D.V; ada = []
        data["lengan"] = panjang_lengan(D, P); data["sendi"] = {n: P[D.ix[n]].tolist() for n in ("neck01", "head", "upperarm01.L", "upperarm01.R", "lowerarm01.L", "lowerarm01.R", "wrist.L", "wrist.R", "root", "foot.L", "foot.R", *[f"finger{f}-{r}.{s}" for f in range(1, 6) for r in (1, 2, 3) for s in "LR"])}
        N0 = normal(V, BADAN); U = V.copy(); pj = D.W[:, D.turunan("clavicle.L", "clavicle.R")].sum(1); tgn = D.W[:, D.turunan("lowerarm01.L", "lowerarm01.R")].sum(1); pgl = D.W[:, D.turunan("upperarm01.L", "upperarm01.R")].sum(1)
        # Tubuh penabrak bagi kain. Dihapus sesudah semua pakaian selesai.
        penabrak = jala("penabrak", L(V), BADAN, 0, 0); penabrak.modifiers.new("c", "COLLISION"); penabrak.collision.thickness_outer = .03; penabrak.collision.cloth_friction = 12
        # pakaian: selubung di luar kulit, lalu kulit di bawahnya ditarik masuk
        kain = t.get("bawahan", {"jenis": "sarung", "panjang": -3.9}); pj_ = kain.get("panjang", -3.9)
        if kain["jenis"] == "sarung":
            F = [f for f in D.grup["helper-skirt"] if B[f, 1].mean() > pj_ and B[f, 1].mean() < 1.45]; N = normal(V, D.grup["helper-skirt"]); a = np.arctan2(B[:, 0] - .5, B[:, 2] + .1); q = sub(B[:, 1], 1.2, pj_)
            rumbai = .18 * np.sin(a * 5 + 1.3 * q + 1) + .1 * np.sin(a * 11 - 2 * q)
            K = V + N * (.05 + q * (kain.get("lebar", .14) + rumbai * kain.get("lipat", 1)))[:, None]; F, (K, Bh) = halusi(F, 1, L(K), B); jala("kain", K, F, NO["bawahan"], 1, .07, jatuh=dict(pin=sub(Bh[:, 1], .7, 1.1), lebih=kain.get("lebih", .14), kaku=kain.get("kaku", .5))); Br = Bh[np.unique(F)]
        else:
            F = [f for f in D.grup["helper-tights"] if B[f, 1].mean() < 2]; N = normal(V, D.grup["helper-tights"]); q = sub(B[:, 1], 1, pj_)
            K = V + N * (.06 + .26 * q * kain.get("longgar", 1))[:, None]; Fh, (Kh, Bh) = halusi(F, 2, L(K), B); c = Bh[Fh].mean(1)[:, 1]; jala("kain", Kh, Fh[(c > pj_) & (c < 1.5)], NO["bawahan"], 1, .07, jatuh=dict(pin=np.maximum(sub(Bh[:, 1], .6, 1.), .8 * sub(Bh[:, 1], pj_ + .3, pj_)), lebih=kain.get("lebih", .2), kaku=kain.get("kaku", .3))); U -= N0 * ((B[:, 1] < 1.3) & (B[:, 1] > pj_ + .15))[:, None] * .1
        bawahan = sc.objects["kain"]; bawahan.modifiers.new("c", "COLLISION"); bawahan.collision.thickness_outer = .05; bawahan.collision.cloth_friction = 6   # baju jatuh di luar sarung, bukan menembusnya
        if t.get("atasan"):
            q = t["atasan"]; F = D.grup["helper-tights"]; ujung = q.get("lengan", .5); sepanjang = np.where(np.abs(B[:, 0]) > 1.3, np.clip((np.abs(B[:, 0]) - 1.7) / 2.5, 0, 1), 0); bawah = q.get("bawah", -.4); ker = q.get("kerah", .5); bk = kain; rok = bk["jenis"] == "sarung" and bawah < .9; batas = .9 if rok else bawah
            pot = lambda B: B[:, 1] - (5.62 - ker * 1.5 * np.exp(-(B[:, 0] / .4) ** 2) * sub(B[:, 2], .1, .5) + 3 * sub(np.abs(B[:, 0]), .72, 1.05)); leher = pot(B); Ft = D.grup["helper-tights"]; N = normal(V, Ft); w = sub(B[:, 1], 3.6, .2)
            # Lengan melebar menjauhi sumbu bahu ke pergelangan; badan melebar ke bawah.
            lebar = np.zeros_like(V)
            for x in "LR":
                a_, b_ = H[D.ix["upperarm01." + x]], H[D.ix["wrist." + x]]; r_ = satuan(b_ - a_); d_ = V - a_; d_ = d_ - (d_ @ r_)[:, None] * r_; lebar += d_ * (sepanjang * (B[:, 0] * (1 if x == "L" else -1) > 0))[:, None]
            K = V + N * (.1 + .22 * w * q.get("longgar", 1) + .1 * sub(sepanjang, .1, 1) + (0 if rok else .1 + .26 * sub(B[:, 1], 1, bk.get("panjang", -3.9)) * bk.get("longgar", 1)) * (B[:, 1] < 1.4))[:, None] + lebar * q.get("lengan_lebar", .5); Fh, (Kh, Bh, sh) = halusi(Ft, 2, L(K), B, sepanjang); c = Bh[Fh].mean(1); pilih = (c[:, 1] > batas) & (sh[Fh].mean(1) <= ujung) & (pot(c) < 0); Fh = Fh[pilih]; c = c[pilih]
            pita = q.get("pita", .16); bh = np.where(pot(c) > -pita * 1.6, NO["kerah"], np.where(sh[Fh].mean(1) > ujung - pita * .35, NO["kerah"], NO["atasan"])) if pita else np.full(len(Fh), NO["atasan"])
            pin = np.maximum(sub(pot(Bh), -.5, -.05) * (np.abs(Bh[:, 0]) < 1.3), sub(Bh[:, 1], 5.0, 5.3) * (np.abs(Bh[:, 0]) < 1.5)); pin = np.maximum(pin, .9 * (np.abs(Bh[:, 1] - 1.25) < .22)) if t.get("sabuk", True) else pin
            jala("atasan", Kh, Fh, NO["atasan"], 1, .07, bahan=bh.tolist(), jatuh=dict(pin=pin, lebih=q.get("lebih", .2), kaku=q.get("kaku", .25)) if q.get("jatuh", True) else None); ada.append("atasan")
            if rok:   # bagian di bawah pinggang mengelilingi sarung, bukan kedua paha
                # Turunkan dari sarung yang sudah jatuh supaya lipatannya sama dan kain bawah tidak menembus.
                Vr = np.array([(v.co.x, v.co.z, -v.co.y) for v in bawahan.data.vertices]); Fr = np.array([list(p_.vertices) for p_ in bawahan.data.polygons]); N = normal(Vr, Fr); N *= 1 if np.mean(np.sum(N * (Vr - Vr.mean(0)) * [1, 0, 1], 1)) > 0 else -1
                r_ = sub(Br[:, 1], 1.1, bawah); K = Vr + N * (.2 + .22 * r_)[:, None]; cr = Br[Fr].mean(1)[:, 1]; i = (cr > bawah) & (cr < 1.3); bn = np.where(cr[i] < bawah + pita * 2.6, NO["kerah"], NO["atasan"]).tolist() if pita else [NO["atasan"]] * int(i.sum()); jala("rok", K, Fr[i], NO["atasan"], 1, .07, bahan=bn)
            tutup = (B[:, 1] > bawah + .1) & (leher < -.15) & (sepanjang < ujung - .04); U -= N0 * (tutup * .1)[:, None]
        bawahan.modifiers.remove(bawahan.modifiers["c"])
        if t.get("sabuk", True):
            F = [f for f in D.grup["helper-skirt"] if .85 < B[f, 1].mean() < 1.9]; N = normal(V, D.grup["helper-skirt"]); a = np.arctan2(B[:, 0], B[:, 2]); K = V + np.array([0, 1, 0]) * (np.clip(B[:, 1], 1.02 + .05 * np.cos(a), 1.7) - B[:, 1])[:, None] + N * ((.42 if t.get("atasan") and t["atasan"].get("bawah", -.4) < .9 else .13) + .03 * np.sin(B[:, 1] * 22 + a * 2))[:, None]; jala("sabuk", L(K), F, NO["sabuk"], 2, .1)
        bpy.data.objects.remove(penabrak, do_unlink=True)
        # kepala: kulit, rongga mulut, gigi, mata
        bhn = [NO["mulut"] if d and 6.1 < B[f, 1].mean() < 7. and abs(B[f, 0].mean()) < .55 and B[f, 1].mean() < 6.87 and not (abs(B[f, 0].mean()) > .31 and B[f, 2].mean() < .85) else NO["kulit"] for f, d in zip(BADAN, DALAM)]; U = L(U); kulit = jala("kulit", U, BADAN, 0, 2, bahan=bhn); Vp = L(V)
        for g, n in (("helper-upper-teeth", "gigi"), *([("helper-lower-teeth", "gigi")] if b.get("ekspresi") == "marah" else []), ("helper-tongue", "lidah"), ("helper-l-eye", "mata"), ("helper-r-eye", "mata")): jala(g, Vp, D.grup[g], NO[n], 1)
        K, F = rambut(t, V)
        if t.get("rambut") != "botak": jala("rambut", L(K), F, NO["rambut"], 2)
        ik = D.ix["head"]; kaku = lambda v: (v - H[ik]) @ G[ik].T + P[ik]; gv, gf = gumpalan(t, V, H)
        if len(gv): jala("gumpal", kaku(gv), gf, NO["rambut"], 1)
        if t.get("jenggot"):
            F = [f for f, x in zip(BADAN, DALAM) if not x and 5.95 < B[f, 1].mean() < 7.25 and B[f, 2].mean() > .3]; N = normal(V, BADAN); x, y, z = B.T; pusat = np.abs(x)
            j = sub(6.62 - y + .55 * pusat * (y < 6.9) + np.where(pusat > .45, (6.95 - y) * 1.3, 0), .2, .42) * sub(z, .35, .6) * sub(y, 6.02, 6.2); w = j
            G2 = [f for f in F if w[f].min() > .12]; K = V + N * (.02 + .2 * w * t["jenggot"])[:, None] + np.array([0, -1, .15]) * (j * .28 * t["jenggot"] * np.exp(-(x / .35) ** 2))[:, None]
            if G2: jala("jenggot", L(K), G2, NO["jenggot"], 2)
        pt = t.get("penutup"); pk = V[BADAN_KEPALA].mean(0)
        if pt == "caping": v, f = putaran([(.02, 1.32), (.3, 1.12), (.95, .68), (1.5, .32), (1.9, .1), (1.86, .05), (1.4, .26), (.8, .62)]); v = v * [1.08, 1, 1.16] * kep + pk + [0, .56 * kep, -.3]; jala("penutup", kaku(v), f, NO["penutup"], 1)
        elif pt == "topi": v, f = putaran([(.005, 1.14), (.7, 1.1), (.98, .96), (1.02, .5), (1.0, .12), (1.06, .1), (1.06, .0), (.98, .0)]); v = v * [1.02, 1, 1.16] * kep + pk + [0, .42 * kep, -.2]; jala("penutup", kaku(v), f, NO["penutup"], 1)
        elif pt == "iket":
            K, F = rambut({"garis_rambut": [(-.9, 7.05), (-.2, 7.15), (.3, 7.45), (.7, 7.55), (1.3, 7.82)], "tebal_rambut": .24}, V); N = normal(V, BADAN); K = K + N * (.05 + .035 * np.sin(B[:, 1] * 9 + B[:, 0] * 5 + B[:, 2] * 3))[:, None]; jala("penutup", L(K), F, NO["penutup"], 2, .1)
            for s, r in ((1, 20), (-1, -35)):
                v = np.array([[x * .5 * (1 - .5 * y), -1.6 * y, -.12 * math.sin(y * 3) + .05 * x] for y in np.linspace(0, 1, 6) for x in (-1, 0, 1)]) @ putar((0, 0, 1), r).T + pk + [s * .25, .2, -1.05 * kep]; jala("ekor", kaku(v), [[i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3] for i in range(5) for j in range(2)], NO["penutup"], 2, .06)
        elif pt == "sorban":
            # Lilitan bertumpuk, tiap lapis miring berlawanan.
            for i, (r_, y_, tb_, mr) in enumerate(((1.0, .3, .3, 7), (.98, .62, .31, -9), (.8, .92, .32, 6), (.42, 1.1, .3, -4))):
                v, f = putaran([(r_ + tb_ * math.cos(q), y_ + tb_ * .85 * math.sin(q)) for q in np.linspace(-math.pi, math.pi, 13)], 48); a_ = np.arctan2(v[:, 0], v[:, 2]); v = v * (1 + .035 * np.sin(a_ * 3 + i * 2 + v[:, 1] * 5))[:, None]
                v = (v @ putar((0, 0, 1), mr).T) * [.98, 1, 1.14] * kep + pk + [0, .25 * kep, -.16]; jala("penutup" if not i else f"lilit{i}", kaku(v), f, NO["penutup"], 1)
        # benda di atas telapak: diputar mengelilingi sumbu tegak dunia
        for s, q in b.get("telapak", {}).items():
            i = D.ix["wrist." + s]; I = info[s]; m = {f: H[D.ix[f"finger{f}-1.{s}"]] for f in (2, 3, 4, 5)}; c = (m[3] + m[4]) / 2 * .75 + H[i] * .25 + I["sp"] * q.get("angkat", .28) * tan
            c = G[i] @ (c - H[i]) + P[i]; v, f = putaran(q["profil"], 28); jala("benda2", v + c + np.array(q.get("geser", (0, 0, 0)), float), f, NO[q.get("bahan", "benda2")], q.get("halus", 0))
        # benda dalam genggaman: sumbu melintang telapak
        for s, q in b.get("benda", {}).items():
            i = D.ix["wrist." + s]; I = info[s]; m = {f: H[D.ix[f"finger{f}-1.{s}"]] for f in (2, 3, 4, 5)}; sumbu = satuan(m[2] - m[5]); r = q.get("jari", .17); c = (m[3] + m[4]) / 2 + I["f0"] * (.1 * tan) + I["sp"] * (r + .2 * tan)
            sumbu = G[i] @ sumbu; c = G[i] @ (c - H[i]) + P[i]
            # Cubitan memegang benda di antara ujung ibu jari dan telunjuk, bukan di telapak.
            if I["bentuk"] == "cubit": c = np.mean([G[j] @ ((T[j] - H[j]) * .75) + P[j] for j in (D.ix["finger1-3." + s], D.ix["finger2-3." + s])], 0)
            if "arah" in q: sumbu = satuan(yaw @ np.array(q["arah"], float))
            a, z = q.get("dari", -6), q.get("sampai", 6); n = 40; u = np.linspace(0, 1, n); prof = [(r * q_, a + (z - a) * x) for x, q_ in zip(u, 1 + .09 * np.sin(u * 23) + .05 * np.sin(u * 51 + 1))]
            if q.get("kepala"): prof = [(rr * (1 + 1.5 * math.exp(-((y - z + .75) / .55) ** 2)), y) for rr, y in prof]
            prof = [(.01, a)] + prof + [(.01, z)]; v, f = putaran(prof, 16); v[:, 0] += .06 * np.sin(v[:, 1] * .9) * np.minimum(1, np.abs(v[:, 1]) / 1.5); tegak = np.array([0, 0, 1.]) if abs(sumbu[2]) < .9 else np.array([1., 0, 0]); M = bingkai(sumbu, tegak); R = np.stack([M[:, 1], M[:, 0], M[:, 2]], 1); jala("benda", v @ R.T + c, f, NO["benda"], 1)
            data.setdefault("genggam", {})[s] = (c).tolist()
    # kamera dan matahari tetap di ruang layar
    w, h = b["ukuran"]; sk = b["skala"]; tuju = np.array(b.get("tuju", (0, 0, 0)), float); jr = b.get("jarak", 95.); c = bpy.data.cameras.new("k"); k = bpy.data.objects.new("k", c); sc.collection.objects.link(k); el = math.radians(b.get("dongak", 2)); pos = tuju + np.array([0, math.sin(el), math.cos(el)]) * jr
    k.location = (pos[0], -pos[2], pos[1]); k.rotation_euler = (Vector((tuju[0], -tuju[2], tuju[1])) - k.location).to_track_quat("-Z", "Y").to_euler(); c.sensor_width = 36; c.sensor_fit = "HORIZONTAL"; c.lens = 36 * jr / (w / sk); c.clip_end = 500; sc.camera = k
    depan = -satuan(pos - tuju); kanan = satuan(np.cross(depan, (0, 1, 0))); atas = np.cross(kanan, depan)
    def titik(v): d = np.atleast_2d(v) - pos; z = d @ depan; return np.stack([w / 2 + (d @ kanan) / z * jr * sk, h / 2 - (d @ atas) / z * jr * sk], 1)
    l = bpy.data.lights.new("s", "SUN"); l.energy = math.pi; l.angle = .01; s = bpy.data.objects.new("s", l); sc.collection.objects.link(s); m = satuan(b.get("matahari", (.75, .85, .75))); s.rotation_euler = Vector((m[0], -m[2], m[1])).to_track_quat("Z", "Y").to_euler()
    if t:
        bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); pohon = [BVHTree.FromObject(o, dg) for o in sc.objects if o.type == "MESH"]
        def tampak(v, e=.09):
            d = v - pos; r = np.linalg.norm(d); a = Vector((pos[0], -pos[2], pos[1])); q = Vector((d[0], -d[2], d[1])) / r; return all((x := T_.ray_cast(a, q, r - e))[0] is None for T_ in pohon)
        data["kuku"] = {}
        for s in info:
            for f in range(1, 6):
                i = D.ix[f"finger{f}-3.{s}"]; a_ = satuan(T[i] - H[i]); ltk = -info[s]["sp"] if f > 1 else H[i] - (H[D.ix[f"finger3-1.{s}"]] * .6 + H[D.ix[f"wrist.{s}"]] * .4); ltk = satuan(ltk - a_ * (ltk @ a_))
                j = np.where(D.W[:13380, i] > .5)[0]; d = V[j] - H[i]; t_ = d @ a_; pj = t_.max(); sm = np.cross(a_, ltk); lb = np.abs(d @ sm)[t_ > pj * .4].max(); ti = (d @ ltk)[t_ > pj * .4].max()
                tt = [H[i] + a_ * pj * x + sm * lb * y + ltk * ti * z_ for x, y, z_ in ((.42, -.5, .9), (.42, .5, .9), (.72, .66, .85), (.97, .36, .6), (.97, -.36, .6), (.72, -.66, .85))]; w_ = [G[i] @ (x - H[i]) + P[i] for x in tt]
                if (G[i] @ ltk) @ satuan(pos - w_[0]) > .3 and tampak(np.mean(w_, 0) + G[i] @ ltk * .05, .12): data["kuku"][f"{f}{s}"] = titik(w_).tolist()
        g = data["garis"]
        for s in "LR":
            v = Vp[MATA[s]]; g["mata" + s] = titik(v).tolist(); e = np.unique(np.concatenate(D.grup[f"helper-{s.lower()}-eye"])); c0 = Vp[e].mean(0); ar = satuan(G[ik] @ satuan(np.array([0, 0, 1.]))); r = np.linalg.norm(Vp[e] - c0, axis=1).max(); ld = np.array(b.get("lirik", (0, 0)), float)
            ar = satuan(ar + kanan * ld[0] + atas * -ld[1]); g["bola" + s] = [*titik(c0 + ar * r)[0].tolist(), r * sk]; g["tampak" + s] = bool(np.mean([tampak(x) for x in v]) > .1); g["alis" + s] = [titik(Vp[q].mean(0) + satuan(G[ik][:, 2]) * .04)[0].tolist() for q in ALIS[s]]; g["alis_tampak" + s] = [bool(tampak(Vp[q].mean(0) + G[ik][:, 2] * .08, .12)) for q in ALIS[s]]
        for n, v in BIBIR.items(): g["bibir_" + n] = titik(Vp[v]).tolist(); g["bibir_tampak_" + n] = [bool(tampak(x + G[ik][:, 2] * .03)) for x in Vp[v]]
        [g.__setitem__(n, [titik(x)[0].tolist() for x in Vp[v] if tampak(x + G[ik][:, 2] * .02)]) for n, v in WAJAH.items()]; g["ekspresi"] = max(eks, key=lambda x: x[1])[0]; g["kepala"] = titik(Vp[BADAN_KEPALA].mean(0))[0].tolist(); g["leher"] = titik(P[D.ix["neck01"]])[0].tolist(); g["pusat_hidung"] = titik(Vp[np.argmax(np.where(np.abs(B[:, 0]) < .1, B[:, 2] * ((B[:, 1] > 6.7) & (B[:, 1] < 7.3)) * (np.arange(len(B)) < 13380), 0))])[0].tolist()
        data["u"] = float(np.ptp(V[BADAN_KEPALA][:, 1])) * 1.42 * sk; m_ = satuan(b.get("matahari", (.75, .85, .75))); data["matahari"] = [float(m_ @ kanan), float(m_ @ atas), float(m_ @ -depan)]; data["sendi2d"] = {n: titik(np.array(v))[0].tolist() for n, v in data["sendi"].items()}
    json.dump(data, open(os.path.join(KELUAR, nama + ".json"), "w"))
    sc.render.engine = "CYCLES"; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 0; sc.render.threads_mode = "FIXED"; sc.render.threads = 4; sc.render.resolution_x, sc.render.resolution_y = w, h; sc.render.film_transparent = True; sc.view_settings.view_transform = "Raw"; sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"; sc.render.image_settings.color_depth = "16"; sc.render.use_persistent_data = True
    def bahan(j, no=0):
        m = bpy.data.materials.new(j); m.use_nodes = True; n, a = m.node_tree.nodes, m.node_tree.links; n.clear(); o = n.new("ShaderNodeOutputMaterial")
        if j == "cahaya": x = n.new("ShaderNodeBsdfDiffuse"); x.inputs[0].default_value = (1, 1, 1, 1); a.new(x.outputs[0], o.inputs[0]); return m
        e = n.new("ShaderNodeEmission"); a.new(e.outputs[0], o.inputs[0])
        if j == "id": e.inputs[0].default_value = (no / 20, no / 20, no / 20, 1)
        elif j == "jarak":
            x = n.new("ShaderNodeCameraData"); q = n.new("ShaderNodeMapRange"); q.inputs[1].default_value = jr - 12; q.inputs[2].default_value = jr + 12; a.new(x.outputs["View Z Depth"], q.inputs[0]); a.new(q.outputs[0], e.inputs[0])
        else:
            g = n.new("ShaderNodeNewGeometry"); v = n.new("ShaderNodeVectorTransform"); v.vector_type = "NORMAL"; v.convert_from = "WORLD"; v.convert_to = "CAMERA"; q = n.new("ShaderNodeVectorMath"); q.operation = "MULTIPLY_ADD"; q.inputs[1].default_value = (.5, .5, .5); q.inputs[2].default_value = (.5, .5, .5); a.new(g.outputs["Normal"], v.inputs[0]); a.new(v.outputs[0], q.inputs[0]); a.new(q.outputs[0], e.inputs[0])
        return m
    for j, n in (("id", 1), ("normal", 2), ("jarak", 1), ("cahaya", 6)):
        M = [bahan(j, i) for i in range(len(ID))] if j == "id" else [bahan(j)]; sc.cycles.samples = n; sc.cycles.pixel_filter_type = "BOX" if n == 1 else "BLACKMAN_HARRIS"; sc.cycles.filter_width = .01 if n == 1 else 1.5
        for o in sc.objects:
            if o.type == "MESH":
                o.data.materials.clear()
                for i in range(len(ID)): o.data.materials.append(M[i % len(M)])
                for i, x in enumerate(o["bahan"]): o.data.polygons[i].material_index = x
        sc.render.filepath = os.path.join(KELUAR, f"{nama}_{j}.png"); bpy.ops.render.render(write_still=True)
    print("SELESAI", nama, data.get("lengan"), flush=True)
if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]; KELUAR = a[1]; os.makedirs(KELUAR, exist_ok=True)
    for b in json.load(open(a[0])): bidikan(b)
