"""Tokoh berkepala polos. blender -b --factory-startup -P tokoh.py -- [kostum:pose ...] [-d] [--paksa]

Tiap pose dirender dari kamera bidikannya sendiri, sesuai `KAMERA` pada gambar/daftar.py. Tokoh berdiri di
titik nol, x ke kanan layar, y menjauh dari kamera. Letak kaki dan kepala ditulis ke gambar/polos/<nama>.json.
`-d` merender setengah ukuran dengan voxel lebih kasar. `--paksa` melewati cache.
"""
import hashlib, inspect, json, math, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from types import SimpleNamespace
import bpy
import numpy as np
import bentuk, busana, lokasi
from bentuk import *
from kostum import BAYANG, KOSTUM, rambut
from pose import POSE
from tungkai import Tumpuan
import daftar

UNGU = "#b79f9f"
S = bpy.context.scene


def badan_tokoh(nama, d):
    kn, _, ps = nama.partition(":"); o, p = KOSTUM[kn], POSE[ps]; dekat = d < 1.4
    L = Lapis(nama, .0092 if dekat else .0118, .48, 1.5, "#2c1c10"); f = n(p["depan"]); cx, cy = p["condong"]; turun = (.42, 0, "#c4a4ac"); kt = o["tangan"]
    potongan = o.get("potongan")
    tumpuan = p.get("tumpuan") or Tumpuan.berdiri(p["rapat"])
    geser, kaki = tumpuan.hitung(o.get("lebar_panggul", .160))
    geser = np.asarray(geser)
    titik = {}

    def M(q):
        x, y, z, *r = q
        a = (z / .76) ** 2
        return x + cx * a + geser[0], y + cy * a + geser[1], z + geser[2], *r

    def lurus(q):
        # Ubah sasaran genggaman dari ruang adegan ke ruang lengan sebelum M.
        x, y, z = np.asarray(q) - geser
        a = (z / .76) ** 2
        return x - cx * a, y - cy * a, z

    putih = bahan("putih", None, "#ffffff", UNGU, -.30); wj = bahan("muka", None, "#ffffff", UNGU, -.13, cahaya=n((-.13, -.79, .64)), pantul=-.51)
    sepatu = bahan(kn + "sepatu", None, o["sepatu"], BAYANG, .05)
    celana = bahan(kn + "kaki", o["kaki"], bayang=BAYANG, ambang=.02, rim=.30, turun=turun,
                   lengan=o["kaki"] if potongan != "jubah" else None)
    busana.pakaikan(L, potongan, f, kaki, geser, sepatu, celana, titik)
    badan = busana.badan(potongan, M, f, kaki)
    t = SimpleNamespace(L=L, f=f, k=kt, bayang=BAYANG, titik=titik, lurus=lurus)
    R = p["lengan"](t) if callable(p["lengan"]) else p["lengan"]
    lg = {s: [M(q) for q in v[0]] for s, v in R.items()}; hc = np.array(M((0, 0, o["leher"])))[:3]
    m = bahan(kn + "baju", o["kain"], bayang=BAYANG, ambang=.02, rim=.30, turun=turun, lengan=o["lengan"])
    # Simpul pertama berada di leher. Pusat peleburan mengikuti bahu di simpul kedua.
    bahu = [q[1][:3] for q in lg.values()] if p["silang"] else None
    lengan = [bagian(potong(q, .93), depan=(0, -1, .1)) for q in lg.values()]
    baju = sambung(L, "baju", badan, lengan, m, kepala=(hc, .115), bahu=bahu)
    if o["tali"]:
        w, bawah, condong_tali = o["tali"]; B = badan[0][:90 * 72].reshape(90, 72, 3); uv = lambda a, v: B[int(round(v * 89)), int(round(a * 72)) % 72]; emas = bahan("emas", None, "#efc04a", BAYANG, 0); tl = bahan(kn + "tali", None, w, BAYANG, -.3, jatuh=True)
        for a in (.395, .605):
            a2 = a + (.5 - a) * condong_tali
            try:
                pita(L, "tali", baju, [uv(a2, bawah), uv(a2, bawah * .72), uv(a, bawah * .42), uv(a, .05), uv(a, .0)], lambda _: .0125, tl, .0085, tepi=.0032, badan=True)
                c, _ = di_permukaan(baju, [uv(a2, bawah + .005)], .010, True); bola(L, "kancing_tali", c[0], (.0125, .005, .0125), emas, 14, garis=.45, luar=False, dalam=1.4)
            except (ValueError, IndexError) as e: print(f"PERINGATAN {nama}: tali dilewati, {e}")
    ml = bahan(kn + "manset", None, o["manset"], BAYANG, .02, rim=.3); lp = bahan(kn + "lipat", None, o["lipat"], BAYANG, 9)
    for s, q in lg.items():
        lipat_siku(L, f"siku{s}", baju, q, lp); lipat_ketiak(L, f"ketiak{s}", baju, q, lp)
        manset(L, f"manset{s}", q, ml, depan=(0, -1, .1)); _, ar, pg, bt, ka = R[s]; tangan(L, f"tangan{s}", q[-1][:3], ar, pg, bt, putih, kt * {"buka": 1.05, "tunjuk": 1.25}.get(bt, 1), kanan=ka)
    if o["kerah"]: tabung(L, "kerah", [(*(hc + (0, 0, -.098)), .062, .060), (*(hc + (0, .0, -.122)), .080, .074), (*(hc + (0, .002, -.142)), .090, .082)], bahan(kn + "kerah", None, o["kerah"], BAYANG, 0, rim=.3), f, nu=14, nv=72)
    fk, up = (n(v) for v in p["muka"])
    # Pisahkan dagu dari baju sepanjang garis pandang. Proyeksi, pusat, dan
    # ukuran layar tetap sama karena jarak dan jari-jari berubah sebanding.
    kamera = bentuk.KAM
    skala = 1 - .096 / np.linalg.norm(hc - kamera)
    hc = kamera + (hc - kamera) * skala
    r = .115 * skala
    bola(L, "kepala", hc, r, wj, 80, fk, True, up, garis=skala, dalam=1.9)
    if o["topi"]: o["topi"](L, hc, r, fk, up)
    if o["rambut"]: rambut(L, hc, r, fk, up, *o["rambut"])
    return hc, r, up, t.titik


def _sidik(nama, o, p, kam, sk):
    h = hashlib.sha256()
    alat_dir = os.path.dirname(os.path.abspath(__file__))
    for berkas in ("bentuk.py", "busana.py", "kepala.py", "kostum.py", "pose.py", "tokoh.py", "tungkai.py"):
        path = os.path.join(alat_dir, berkas)
        st = os.stat(path)
        h.update(f"{berkas}:{st.st_size}:{st.st_mtime_ns};".encode())
    tb = os.path.join(lokasi.GAMBAR, "tokoh_baru.py")
    if os.path.exists(tb):
        st = os.stat(tb)
        h.update(f"tokoh_baru:{st.st_size}:{st.st_mtime_ns};".encode())
    for kunci in ("kain", "lengan", "kaki"):
        nama_kain = o.get(kunci)
        if not nama_kain:
            continue
        for akhiran in ("", "_b"):
            kp = os.path.join(lokasi.KAIN, f"{nama_kain}{akhiran}.png")
            if os.path.exists(kp):
                st = os.stat(kp)
                h.update(f"{nama_kain}{akhiran}:{st.st_size}:{st.st_mtime_ns};".encode())

    def ser(v):
        if callable(v):
            try:
                return f"fn:{inspect.getsource(v)}"
            except (OSError, TypeError):
                return f"fn_id:{id(v)}"
        if isinstance(v, dict):
            return {str(k): ser(x) for k, x in sorted(v.items(), key=lambda kv: str(kv[0]))}
        if isinstance(v, (list, tuple)):
            return [ser(x) for x in v]
        if isinstance(v, np.ndarray):
            return v.tolist()
        return repr(v) if not isinstance(v, (str, int, float, bool, type(None))) else v

    muatan = json.dumps([nama, sk, bentuk.SKALA_VOXEL, ser(kam), ser(o), ser(p)], sort_keys=True)
    h.update(muatan.encode())
    return h.hexdigest()


def main():
    arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    sk = .5 if "-d" in arg else 1.0
    paksa = "--paksa" in arg
    bentuk.SKALA_VOXEL = 1.6 if sk < 1.0 else 1.0
    e = lokasi.episode("tokoh_baru")
    if e: KOSTUM.update(getattr(e, "KOSTUM", {})); POSE.update(getattr(e, "POSE", {}))
    pilihan = lokasi.pilih(daftar.KAMERA, [a for a in arg if a not in ("-d", "--paksa")] or None, "Tokoh")
    for nama in pilihan:
        kn, _, ps = nama.partition(":")
        if kn not in KOSTUM or ps not in POSE: sys.exit(f"{nama} tidak dikenal. Kostum: {', '.join(KOSTUM)}. Pose: {', '.join(POSE)}")
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    c = bpy.data.cameras.new("k"); c.sensor_width = 36; c.sensor_fit = "HORIZONTAL"; c.clip_start = .02; c.clip_end = 100; k = bpy.data.objects.new("k", c); S.collection.objects.link(k); S.camera = k
    R = S.render; R.engine = "BLENDER_EEVEE"; R.film_transparent = True; R.image_settings.file_format = "PNG"; R.image_settings.color_mode = "RGBA"; S.view_settings.view_transform = "Standard"; S.eevee.taa_render_samples = 24
    for nama in pilihan:
        t0 = time.time(); kn, _, ps = nama.partition(":"); berkas = nama.replace(":", "_")
        png_path = f"{lokasi.POLOS}/{berkas}.png"; json_path = f"{lokasi.POLOS}/{berkas}.json"
        sidik = _sidik(nama, KOSTUM[kn], POSE[ps], daftar.KAMERA[nama], sk)
        if not paksa and os.path.exists(png_path) and os.path.exists(json_path):
            try:
                if json.load(open(json_path)).get("hash") == sidik:
                    print(f"TOKOH {nama}: cache")
                    continue
            except (OSError, ValueError):
                pass
        d, tg, sudut, ppt, w = daftar.KAMERA[nama]; ppt *= sk; p = math.radians(sudut); bentuk.KAM = np.array([0, -d, tg]); dl = lambda q: (q[1] + d) * math.cos(p) + (q[2] - tg) * math.sin(p); fx = ppt * dl((0, 0, 0))
        def layar(q): v = dl(q); return np.array([fx * q[0] / v, -fx * (-(q[1] + d) * math.sin(p) + (q[2] - tg) * math.cos(p)) / v])
        kn_pt = [layar((x, 0, z)) for x in w[:2] for z in w[2:]]; a, b = np.min(kn_pt, 0), np.max(kn_pt, 0); W, H = (int(v) // 2 * 2 for v in b - a); mid = (a + b) / 2
        k.location = (0, -d, tg); k.rotation_euler = (math.pi / 2 + p, 0, 0); c.lens = 36 * fx / W; c.shift_x = mid[0] / W; c.shift_y = -mid[1] / W; R.resolution_x, R.resolution_y = W, H; geser = np.array([W / 2, H / 2]) - mid
        hc, r, up, ti = badan_tokoh(nama, d); kol = bpy.data.collections[nama]
        for q in bpy.data.collections: q.hide_render = q is not kol
        h = layar(hc) + geser; u = layar(hc + up * r) + geser; s = layar(hc + np.array([r, 0, 0])) + geser; R.filepath = png_path; bpy.ops.render.render(write_still=True)
        json.dump(dict(hash=sidik, dekat=d < 1.4, kumis=KOSTUM[kn]["kumis"], kaki=(layar((0, 0, 0)) + geser).tolist(), ppt=ppt, kepala=h.tolist(), r=float(np.linalg.norm(s - h)), miring=math.degrees(math.atan2(u[0] - h[0], h[1] - u[1])), titik={a: (layar(b) + geser).tolist() for a, b in ti.items()}), open(json_path, "w"))
        print(f"TOKOH {nama}: {W}x{H}, {time.time() - t0:.1f} dtk")


if __name__ == "__main__":
    main()
