"""Pahat tokoh dan benda di Blender, lalu tulis jaringnya untuk ruang 3D fframes.

pahat.sh <proyek> [nama ...]   Hasil: film/<nama>.jar dan film/pahat.json

gambar/daftar.py mengisi `PAHAT`:
    PAHAT = {"kupas": dict(pose="nelayan:kupas", lepas=("tangan1",)), "kepala_nelayan": dict(kepala="nelayan:lurus")}
gambar/satwa_baru.py (jika ada) mengisi `KERJA = {"nama": fungsi}`. Fungsi mengembalikan daftar
bagian (warna, tekstur, titik, normal, uv, segitiga) dalam ruang fframes: y ke atas, z ke kamera.
Satu .jar dibaca oleh `hypoverum::jar`.
"""
import json, os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
import numpy as np
import bentuk

T = 1.70  # tinggi tokoh, meter
CATAT = {}
_bahan = bentuk.bahan


def _catat(nama, tekstur=None, w="#ffffff", *a, **k):
    CATAT[nama] = (tekstur, w, k.get("lengan"))
    return _bahan(nama, tekstur, w, *a, **k)


bentuk.bahan = _catat
bentuk.Lapis.tinta = lambda *a, **k: None  # tinta digambar oleh `hypoverum::tinta`
import daftar, lokasi, tokoh
from kostum import KOSTUM
from pose import POSE

bentuk.KAM = np.array([0, -14., .62])
ruang = lambda p: np.stack([p[:, 0], p[:, 2], -p[:, 1]], 1)  # z ke atas menjadi y ke atas


def _baca(koleksi, atribut, n, jenis=np.float32):
    x = np.empty(n, jenis)
    koleksi.foreach_get(atribut, x)
    return x


def pecah(ob, pusat=(0, 0, 0), skala=T):
    """Pisahkan satu objek menurut tekstur. Titik digandakan hanya jika uv-nya berbeda."""
    me = ob.data
    me.calc_loop_triangles()
    nv, nt, nl = len(me.vertices), len(me.loop_triangles), len(me.loops)
    P = (ruang(_baca(me.vertices, "co", nv * 3).reshape(-1, 3)) - np.asarray(pusat)) * skala
    N = ruang(_baca(me.vertices, "normal", nv * 3).reshape(-1, 3))
    tri = _baca(me.loop_triangles, "loops", nt * 3, np.int32).reshape(-1, 3)
    lv = _baca(me.loops, "vertex_index", nl, np.int32)
    uv = {l.name: _baca(l.data, "uv", nl * 2).reshape(-1, 2) for l in me.uv_layers}
    tek, w, lengan = CATAT.get(me.materials[0].name if me.materials else "", (None, "#ffffff", None))
    kelompok = [(tek, "uv", np.ones(nt, bool))]
    atribut = me.attributes.get("lengan")
    if atribut is not None and lengan and lengan != tek:
        di = _baca(atribut.data, "value", nv)[lv[tri]].mean(1) > .7
        kelompok = [(tek, "uv", ~di), (lengan, "uv2", di)]
    hasil = []
    for t, lapis, pilih in kelompok:
        q = tri[pilih].ravel()
        if not len(q):
            continue
        u = uv.get(lapis, np.zeros((nl, 2), np.float32))[q].copy()
        u[:, 1] = 1 - u[:, 1]
        kunci = np.c_[lv[q], np.round(u * 8192).astype(np.int64)]
        _, i, balik = np.unique(kunci, axis=0, return_index=True, return_inverse=True)
        hasil.append(("#ffffff" if t else w, t or "", P[lv[q[i]]], N[lv[q[i]]], u[i], balik.ravel()))
    return hasil


def tulis(nama, isi):
    """Bagian yang sewarna digabung agar panggilan gambar sedikit."""
    kelompok = {}
    for w, t, *x in isi:
        kelompok.setdefault((w, t), []).append(x)
    total = 0
    with open(f"{lokasi.FILM}/{nama}.jar", "wb") as f:
        f.write(struct.pack("<I", len(kelompok)))
        for (w, t), L in kelompok.items():
            awal, I = 0, []
            for p, _, _, i in L:
                I.append(np.asarray(i) + awal)
                awal += len(p)
            P, N, U = (np.concatenate([x[j] for x in L]).astype("<f4") for j in range(3))
            I = np.concatenate(I).astype("<u4")
            total += len(I) // 3
            b = t.encode()
            f.write(struct.pack("<IIII", int(w[1:], 16), len(b), len(P), len(I)) + b)
            for x in (P, N, U, I):
                f.write(x.tobytes())
    print(f"PAHAT {nama}: {total} segitiga, {len(kelompok)} bahan")


def badan(nama, atur):
    """Badan satu pose, atau kepalanya saja. `lepas` menyebut objek yang tidak ikut ditulis."""
    kunci = atur.get("pose") or atur["kepala"]
    hc, r, _, titik = tokoh.badan_tokoh(kunci, 1.0)
    obs = [o for o in bpy.data.collections[kunci].objects]
    i = next(k for k, o in enumerate(obs) if o.name.startswith("kepala"))
    pusat = ruang(np.asarray(hc)[None])[0]
    if "kepala" in atur:
        tulis(nama, [b for o in obs[i:] if o.type == "MESH" for b in pecah(o, pusat)])
        return {"r": r * T}
    lepas = tuple(atur.get("lepas", ()))
    isi = [o for o in obs[:i] if o.type == "MESH" and not any(x in o.name for x in lepas)]
    tulis(nama, [b for o in isi for b in pecah(o)])
    d = {k: (ruang(np.asarray(v, float)[None])[0] * (1 if k.startswith("arah") else T)).tolist() for k, v in titik.items()}
    # Kembalikan sebagian besar geseran dagu yang dibuat untuk kamera 2D.
    asal = np.asarray(hc) + np.array([0, .066, 0])
    d["kepala"] = (ruang(asal[None])[0] * T).tolist()
    d["r"] = r * T
    return d


def main():
    for modul in ("tokoh_baru",):
        e = lokasi.episode(modul)
        if e:
            KOSTUM.update(getattr(e, "KOSTUM", {}))
            POSE.update(getattr(e, "POSE", {}))
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    satwa = lokasi.episode("satwa_baru")
    kerja = dict(getattr(daftar, "PAHAT", {}), **(satwa.KERJA if satwa else {}))
    diminta = sys.argv[sys.argv.index("--") + 1:] or None
    catatan = f"{lokasi.FILM}/pahat.json"
    for nama in lokasi.pilih(kerja, diminta, "Pahatan"):
        tugas = kerja[nama]
        if callable(tugas):
            tulis(nama, tugas())
            continue
        d = badan(nama, tugas)
        # Baca ulang tepat sebelum menulis agar dua proses Blender tidak saling menimpa.
        semua = json.load(open(catatan)) if os.path.exists(catatan) else {}
        semua[nama] = d
        json.dump(semua, open(catatan, "w"), indent=1)


if __name__ == "__main__":
    main()
