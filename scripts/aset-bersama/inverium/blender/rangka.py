"""Manusia dasar MakeHuman (CC0): bentuk, pose, dan pelengkungan kulit. Hanya memakai numpy.
Satuan jala adalah desimeter. x ke kiri tokoh, y ke atas, z ke depan tokoh."""
import json, math, os, numpy as np
DATA = os.environ.get("INVERIUM_MANUSIA", os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 4, "projects/aset-bersama/manusia-cc0"))

def satuan(v): v = np.asarray(v, float); return v / (np.linalg.norm(v) + 1e-9)
def putar(sumbu, sudut):
    """Matriks putar; sudut dalam derajat."""
    a = math.radians(sudut); x, y, z = satuan(sumbu); c, s = math.cos(a), math.sin(a); d = 1 - c
    return np.array([[c + x*x*d, x*y*d - z*s, x*z*d + y*s], [y*x*d + z*s, c + y*y*d, y*z*d - x*s], [z*x*d - y*s, z*y*d + x*s, c + z*z*d]])
def euler(x=0, y=0, z=0): return putar((0, 1, 0), y) @ putar((1, 0, 0), x) @ putar((0, 0, 1), z)
def bingkai(d, n):
    """Kerangka tegak lurus: d arah tulang, n normal bidang lipat."""
    d = satuan(d); n = satuan(np.asarray(n, float) - d * np.dot(n, d)); return np.stack([d, n, np.cross(d, n)], 1)
def kuat(R):
    t = np.trace(R)
    if t > 0: s = math.sqrt(t + 1) * 2; q = [s / 4, (R[2, 1] - R[1, 2]) / s, (R[0, 2] - R[2, 0]) / s, (R[1, 0] - R[0, 1]) / s]
    else:
        i = int(np.argmax(np.diag(R))); j, k = (i + 1) % 3, (i + 2) % 3; s = math.sqrt(max(1e-12, 1 + R[i, i] - R[j, j] - R[k, k])) * 2; q = [0] * 4
        q[0] = (R[k, j] - R[j, k]) / s; q[i + 1] = s / 4; q[j + 1] = (R[j, i] + R[i, j]) / s; q[k + 1] = (R[k, i] + R[i, k]) / s
    return satuan(q)
def antara(A, B, t):
    """Putaran di antara A dan B."""
    R = B @ A.T; a = math.acos(max(-1, min(1, (np.trace(R) - 1) / 2)))
    if a < 1e-5: return B
    return putar((R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]), math.degrees(a) * t) @ A

class Dasar:
    """Jala, target, rangka, dan bobot; dimuat sekali."""
    def __init__(s):
        V, s.grup, g = [], {}, ""
        for l in open(os.path.join(DATA, "3dobjs/base.obj")):
            if l.startswith("v "): V.append([float(x) for x in l.split()[1:4]])
            elif l.startswith("g "): g = l[2:].strip()
            elif l.startswith("f "): s.grup.setdefault(g, []).append([int(x.split("/")[0]) - 1 for x in l.split()[1:]])
        s.V = np.array(V); r = json.load(open(os.path.join(DATA, "rigs/default.mhskel"))); s.sendi = r["joints"]
        s.nama = []; sisa = dict(r["bones"])
        while sisa:
            for b in [b for b, v in sisa.items() if v["parent"] is None or v["parent"] in s.nama]: s.nama.append(b); sisa.pop(b)
        s.ix = {b: i for i, b in enumerate(s.nama)}; s.induk = [s.ix.get(r["bones"][b]["parent"], -1) for b in s.nama]
        s.W = np.zeros((len(V), len(s.nama)), np.float32)
        for b, l in json.load(open(os.path.join(DATA, "rigs/default_weights.mhw")))["weights"].items():
            a = np.array(l); s.W[a[:, 0].astype(int), s.ix[b]] = a[:, 1]
        s.W /= np.maximum(s.W.sum(1, keepdims=True), 1e-6); s._t = {}; s._muat_bobot()
    def _muat_bobot(s):
        """Bobot siku dan lutut yang sudah diratakan. Hitungannya 8 detik, jadi disimpan sekali."""
        simpan = os.path.join(DATA, "bobot-rata.npz")
        if os.path.exists(simpan): s.W = np.load(simpan)["W"]; return
        s._haluskan_lipatan(); np.savez_compressed(simpan, W=s.W)
    def _haluskan_lipatan(s, kali=30):
        """Ratakan perpindahan bobot di siku dan lutut supaya kulit di sisi dalam melengkung, tidak terlipat tajam."""
        F = np.array([f if len(f) == 4 else f + f[:1] for f in s.grup["body"]]); E = np.unique(np.sort(np.vstack([F[:, [i, (i + 1) % 4]] for i in range(4)]), 1), axis=0); E = E[E[:, 0] != E[:, 1]]; n = np.maximum(np.bincount(E.ravel(), minlength=len(s.V)), 1)[:, None]
        for a, b in (("upperarm02", "lowerarm01"), ("upperleg02", "lowerleg01")):
            for x in "LR":
                A, B = s.W[:, s.ix[f"{a}.{x}"]], s.W[:, s.ix[f"{b}.{x}"]]; m = ((A > .01) | (B > .01))[:, None]
                for _ in range(kali):
                    j = np.zeros_like(s.W); np.add.at(j, E[:, 0], s.W[E[:, 1]]); np.add.at(j, E[:, 1], s.W[E[:, 0]]); s.W = np.where(m & (n > 1), .5 * s.W + .5 * j / n, s.W)
    def target(s, n):
        if n not in s._t:
            L = [l.split() for l in open(os.path.join(DATA, "targets", n + ".target")) if l.strip() and l[0] != "#"]
            s._t[n] = np.array([int(l[0]) for l in L], int), np.array([[float(x) for x in l[1:4]] for l in L], float).reshape(-1, 3)
        return s._t[n]
    def turunan(s, *akar):
        o = np.zeros(len(s.nama), bool)
        for i, b in enumerate(s.nama): o[i] = b in akar or (s.induk[i] >= 0 and o[s.induk[i]])
        return o
    def bentuk(s, target, skala=(), tebal=None):
        """Terapkan target {nama: bobot} lalu perbesar bagian [(tulang, sendi pusat, faktor)]. Memberi (titik, kepala tulang, ekor tulang)."""
        V = s.V.copy()
        for n, w in target.items():
            if w: i, d = s.target(n); V[i] += d * w
        H = np.array([V[s.sendi[b + "____head"]].mean(0) for b in s.nama]); T = np.array([V[s.sendi[b + "____tail"]].mean(0) for b in s.nama])
        for b, f in skala:
            o = s.turunan(b); p = H[s.ix[b]].copy(); f = np.asarray(f, float); w = s.W[:, o].sum(1)[:, None]
            V = p + (V - p) * (1 + (f - 1) * w); H[o] = p + (H[o] - p) * f; T[o] = p + (T[o] - p) * f
        for b, f in (tebal or {}).items():   # anggota badan lebih gemuk tanpa mengubah panjang tulang
            for sisi in ".L", ".R":
                for r in "01", "02":
                    i = s.ix[b + r + sisi]; a = satuan(T[i] - H[i]); d = V - H[i]; d = d - (d @ a)[:, None] * a; V = V + d * (s.W[:, i] * (f - 1))[:, None]
        return V, H, T

def lengkung(D, V, H, G, P):
    """Dual quaternion skinning: siku dan bahu tidak mengempis seperti pada bobot linear."""
    q = np.array([kuat(g) for g in G]); t = P - np.einsum("bij,bj->bi", G, H)
    w, x, y, z = q.T; a, b, c = t.T
    e = .5 * np.stack([-a*x - b*y - c*z, a*w + b*z - c*y, -a*z + b*w + c*x, a*y - b*x + c*w], 1)
    acu = q[D.W.argmax(1)]; W = D.W * np.sign(acu @ q.T + 1e-9); r, d = W @ q, W @ e; n = np.linalg.norm(r, axis=1, keepdims=True); r /= n; d /= n
    rv, rw, dv, dw = r[:, 1:], r[:, :1], d[:, 1:], d[:, :1]
    return V + 2 * np.cross(rv, np.cross(rv, V) + rw * V) + 2 * (rw * dv - dw * rv + np.cross(rv, dv))

JARI = {"santai": ((18, 22, 14), (24, 28, 16), (30, 32, 18), (36, 36, 20)), "tunjuk": ((4, 4, 2), (74, 92, 55), (78, 94, 55), (80, 92, 55)),
        "genggam": ((62, 78, 42), (66, 80, 44), (68, 80, 44), (70, 78, 42)), "buka": ((2, 8, 6), (0, 6, 5), (3, 8, 6), (8, 12, 8)), "kepal": ((78, 96, 60),) * 4,
        "tadah": ((10, 20, 14), (14, 24, 16), (18, 28, 18), (22, 30, 20)), "cubit": ((52, 46, 20), (58, 62, 34), (66, 78, 44), (70, 82, 46)), "cengkeram": ((6, 62, 48), (2, 58, 46), (6, 62, 48), (12, 66, 50))}
IBU = {"santai": (12, 12, 10, 8), "tunjuk": (52, 20, 34, 42), "genggam": (62, 14, 30, 34), "buka": (-8, -4, 2, 2), "kepal": (56, 22, 40, 48), "tadah": (6, 2, 8, 10), "cubit": (48, 8, 18, 22), "cengkeram": (10, 6, 26, 34)}

def bentuk_tangan(tabel, b):
    """Nama bentuk, atau [awal, akhir, t] untuk bentuk di antaranya."""
    if isinstance(b, str): return np.array(tabel[b], float)
    return np.array(tabel[b[0]], float) * (1 - b[2]) + np.array(tabel[b[1]], float) * b[2]
def campur_pose(a, b, t):
    """Nilai di antara dua pose dengan susunan kunci yang sama."""
    if isinstance(a, dict): return {k: campur_pose(a[k], b[k], t) if k in a and k in b else (a.get(k) if k in a else b[k]) for k in {**a, **b}}
    if isinstance(a, str): return a if a == b else [a, b, t]
    if isinstance(a, (list, tuple)): return [campur_pose(x, y, t) for x, y in zip(a, b)]
    return a + (b - a) * t
def pose(D, H, T, p):
    """Hitung putaran dan letak tiap tulang.
    p: pinggul (geser x,y,z), miring (euler panggul), tulang (euler badan), kepala (euler), bahu {L,R: naik derajat},
    lengan {L,R: dict(ke=(x,y,z) pecahan panjang lengan dari bahu, siku=arah siku, jari=arah jari, telapak=arah telapak, bentuk, renggang)},
    kaki {L,R: dict(ke=(x,z) letak tapak, lutut=arah lutut, hadap=derajat)}. Arah ditulis dalam kerangka tokoh."""
    n = len(D.nama); G = [None] * n; P = np.zeros((n, 3)); ix = D.ix; paksa = {}; info = {}
    tulang = {"spine05": .1, "spine04": .2, "spine03": .25, "spine02": .25, "spine01": .2}; leher = {"neck01": .2, "neck02": .15, "neck03": .15, "head": .5}
    for i, b in enumerate(D.nama):
        j = D.induk[i]; s = b[-1] if b[-2:] in (".L", ".R") else ""; a = b[:-2] if s else b
        if j < 0: G[i] = euler(*p.get("miring", (0, 0, 0))); P[i] = H[i] + np.array(p.get("pinggul", (0, 0, 0)), float); continue
        P[i] = P[j] + G[j] @ (H[i] - H[j]); g = G[j]
        if b in tulang: g = g @ euler(*[v * tulang[b] for v in p.get("tulang", (0, 0, 0))])
        elif b in leher: g = g @ euler(*[v * leher[b] for v in p.get("kepala", (0, 0, 0))])
        elif a == "clavicle": g = g @ putar((0, 0, 1), p.get("bahu", {}).get(s, 0) * (1 if s == "L" else -1))
        elif a == "upperarm01" and s in p.get("lengan", {}):
            q = p["lengan"][s]; h = lambda k: H[ix[k + "." + s]]; u0, l0 = h("lowerarm01") - h("upperarm01"), h("wrist") - h("lowerarm01"); lu, ll = np.linalg.norm(u0), np.linalg.norm(l0)
            d = np.array(q["ke"], float) * (lu + ll); r = np.linalg.norm(d); r2 = min(r, .995 * (lu + ll)); d = d / r * max(r2, abs(lu - ll) * 1.1 + .05); r = np.linalg.norm(d)
            e = satuan(d); c = (lu**2 + r**2 - ll**2) / (2 * lu * r); k = np.array(q.get("siku", (0, -1, -.3)), float); k = satuan(k - e * (k @ e)); siku = e * lu * c + k * lu * math.sqrt(max(0, 1 - c * c))
            n0 = np.cross(u0, l0); n1 = np.cross(siku, d - siku); atas = bingkai(siku, n1) @ bingkai(u0, n0).T; bawah = bingkai(d - siku, n1) @ bingkai(l0, n0).T
            # putaran bahu dibagi: pangkal lengan mengikuti badan, siku mengikuti bidang lipat
            ay = np.cross(satuan(g @ u0), satuan(siku)); sd = math.degrees(math.atan2(np.linalg.norm(ay), satuan(g @ u0) @ satuan(siku))); ayun = (putar(ay, sd) if np.linalg.norm(ay) > 1e-6 else np.eye(3)) @ g
            g = antara(ayun, atas, .45); paksa["upperarm02." + s] = atas; paksa["lowerarm01." + s] = bawah
            m = {f: H[ix[f"finger{f}-1.{s}"]] for f in range(1, 6)}; f0 = satuan((m[3] + m[4]) / 2 - h("wrist")); sp = np.cross(m[2] - m[5], f0) * (1 if s == "L" else -1)
            if sp @ (H[ix["finger3-3." + s]] - m[3] - f0 * ((H[ix["finger3-3." + s]] - m[3]) @ f0)) < 0: sp = -sp
            f1 = np.array(q["jari"], float) if "jari" in q else satuan(d - siku); t1 = np.array(q["telapak"], float) if "telapak" in q else bawah @ sp
            tgn = bingkai(f1, t1) @ bingkai(f0, sp).T; paksa["wrist." + s] = tgn; paksa["lowerarm02." + s] = antara(bawah, bingkai(satuan(d - siku), tgn @ sp) @ bingkai(l0, sp).T, .55)
            info[s] = dict(f0=f0, sp=satuan(sp - f0 * (sp @ f0)), bentuk=q.get("bentuk", "santai"), renggang=q.get("renggang", 0))
        elif a == "upperleg01" and "kaki" in p and s in p["kaki"]:
            q = p["kaki"][s]; h = lambda k: H[ix[k + "." + s]]; u0, l0 = h("lowerleg01") - h("upperleg01"), h("foot") - h("lowerleg01"); lu, ll = np.linalg.norm(u0), np.linalg.norm(l0)
            ke = np.array([q["ke"][0], h("foot")[1] + (q["ke"][2] if len(q["ke"]) > 2 else 0), q["ke"][1]]); d = ke - P[i]; r = np.linalg.norm(d); d *= min(1, .998 * (lu + ll) / r); r = np.linalg.norm(d)
            e = d / r; c = (lu**2 + r**2 - ll**2) / (2 * lu * r); k = np.array(q.get("lutut", (.15 if s == "L" else -.15, 0, 1)), float); k = satuan(k - e * (k @ e)); lt = e * lu * c + k * lu * math.sqrt(max(0, 1 - c * c))
            n1 = np.cross(lt, d - lt); n1 = n1 if np.linalg.norm(n1) > .05 else np.cross(k, e); n0 = np.cross((0, 0, 1), satuan(h("foot") - h("upperleg01")))
            if n1 @ n0 < 0: n1 = -n1
            g = bingkai(lt, n1) @ bingkai(u0, n0).T; paksa["lowerleg01." + s] = bingkai(d - lt, n1) @ bingkai(l0, n0).T; paksa["foot." + s] = putar((0, 1, 0), q.get("hadap", 0))
        elif b in paksa: g = paksa[b]
        elif a.startswith("finger") and s in info:
            f, r = int(a[6]), int(a[8]); q = info[s]; btk = q["bentuk"]; arah = satuan(T[i] - H[i])
            if f == 1:
                I = bentuk_tangan(IBU, btk); tengah = satuan(H[ix[f"finger3-1.{s}"]] * .55 + H[ix[f"wrist.{s}"]] * .45 + q["sp"] * .35 - H[i])
                if r == 1: g = g @ putar(np.cross(arah, satuan(tengah * .5 + q["sp"] * .6)), I[0]) @ putar(q["f0"], 0)
                g = g @ putar(np.cross(arah, satuan(tengah + .01)), I[r])
            else:
                g = g @ putar(np.cross(arah, q["sp"]), bentuk_tangan(JARI, btk)[f - 2][r - 1])
                if r == 1: g = g @ putar(q["sp"], q["renggang"] * (f - 3.5) * (1 if s == "L" else -1))
        G[i] = g
    return np.array(G), P, info
def panjang_lengan(D, P):
    """Panjang lengan atas dan bawah dari rangka yang sudah berpose."""
    d = lambda a, b, s: float(np.linalg.norm(P[D.ix[f"{a}.{s}"]] - P[D.ix[f"{b}.{s}"]])); return {s: [round(d("upperarm01", "lowerarm01", s), 4), round(d("lowerarm01", "wrist", s), 4)] for s in "LR"}
