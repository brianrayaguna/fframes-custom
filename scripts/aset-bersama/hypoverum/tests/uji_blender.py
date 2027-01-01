"""Uji permukaan asli setelah tahap kain. Jalankan dari Blender di proyek uji."""
from pathlib import Path
import sys
import unittest

import bmesh
import bpy
import numpy as np
from mathutils.bvhtree import BVHTree

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "alat"))
import bentuk
from tokoh import badan_tokoh


def permukaan(obj):
    return BVHTree.FromPolygons([v.co for v in obj.data.vertices],
                                [p.vertices[:] for p in obj.data.polygons])


def periksa_kulit(kasus, obj):
    mesh = bmesh.new()
    try:
        mesh.from_mesh(obj.data)
        kasus.assertTrue(all(e.is_manifold for e in mesh.edges), obj.name)
        kasus.assertEqual(len(mesh.verts) - len(mesh.edges) + len(mesh.faces), 2, obj.name)
    finally:
        mesh.free()


def buat(nama):
    bentuk.KAM = np.array([0., -3.2, .52])
    *_, titik = badan_tokoh(nama, 3.2)
    objek = {o.name.split(".")[0]: o for o in bpy.data.collections[nama].objects
             if not o.name.endswith(("luar", "dalam"))}
    return objek, titik


class KainPanjang(unittest.TestCase):
    def test_kain_menutup_lutut_dan_tidak_menyapu_lantai(self):
        for nama in ("warga:langkah", "warga:hore", "warga:duduk", "ilmuwan:duduk"):
            with self.subTest(pose=nama):
                obj, _ = buat(nama)
                baju = obj["baju"]
                periksa_kulit(self, baju)
                kelim = min(v.co.z for v in baju.data.vertices)
                self.assertGreater(kelim, .055)
                # Tungkai boleh menembus tutup bawah, tetapi tidak sisi luar kain.
                kain = permukaan(baju)
                for kaki in ("celana",) if "celana" in obj else ("kaki-1", "kaki1"):
                    tembus = [baju.data.polygons[i].center.z
                              for i, _ in kain.overlap(permukaan(obj[kaki]))]
                    self.assertLess(max(tembus, default=0.), kelim + .025, kaki)


class Tokoh(unittest.TestCase):
    langkah = ("tumpu", "langkah", "menapak")

    @classmethod
    def setUpClass(cls):
        cls.pose = {nama: buat("kurir:" + nama)
                    for nama in ("periksa", "samping", "hore", "gigil", "duduk", *cls.langkah)}

    def test_sol_rata_di_lantai(self):
        for nama, (obj, _) in self.pose.items():
            for s in (-1, 1):
                with self.subTest(pose=nama, sisi=s):
                    z = [v.co.z for v in obj[f"sepatu{s}"].data.vertices]
                    tinggi = .065 if nama == "langkah" and s == 1 else 0.
                    self.assertAlmostEqual(min(z), tinggi, places=6)
                    self.assertGreater(sum(abs(t - tinggi) < 1e-6 for t in z), 4)

    def test_panggul_tersambung_ke_dua_sepatu(self):
        for nama, (obj, _) in self.pose.items():
            with self.subTest(pose=nama):
                self.assertTrue("celana" in obj, "Tidak ada permukaan celana utuh")
                periksa_kulit(self, obj["celana"])
                kain = permukaan(obj["celana"])
                for s in (-1, 1):
                    self.assertTrue(kain.overlap(permukaan(obj[f"sepatu{s}"])))

    def test_kaki_untuk_tumpuan_dan_lutut_untuk_tekukan(self):
        for nama, (_, titik) in self.pose.items():
            for sisi in ("kiri", "kanan"):
                with self.subTest(pose=nama, sisi=sisi):
                    for bagian in ("tumit", "ujung", "lutut"):
                        self.assertIn(f"{bagian}_{sisi}", titik)
                    tinggi = .065 if nama == "langkah" and sisi == "kanan" else 0.
                    self.assertAlmostEqual(titik["tumit_" + sisi][2], tinggi)
                    self.assertAlmostEqual(titik["ujung_" + sisi][2], tinggi)
                    self.assertLess(titik["ujung_" + sisi][1], titik["tumit_" + sisi][1])

    def test_kaki_kiri_menumpu_dan_lengan_mengimbangi_langkah(self):
        awal = self.pose["tumpu"][1]
        for nama in self.langkah:
            for titik in ("tumit_kiri", "ujung_kiri"):
                np.testing.assert_allclose(self.pose[nama][1][titik], awal[titik], atol=1e-6)

        # Saat kaki kanan melewati kaki kiri, tangan kiri bergerak ke depan.
        def selisih(nama):
            obj, _ = self.pose[nama]
            def tengah(s):
                return np.mean([v.co.y for v in obj[f"manset{s}"].data.vertices])
            return tengah(-1) - tengah(1)

        self.assertGreater(selisih("tumpu"), .04)
        self.assertLess(selisih("menapak"), -.04)

    def test_lutut_turun_saat_bersorak(self):
        self.assertIn("lutut_kiri", self.pose["hore"][1])
        self.assertLess(self.pose["hore"][1]["lutut_kiri"][2],
                        self.pose["periksa"][1]["lutut_kiri"][2])

    def test_baju_tidak_merekat_ke_lengan_bawah(self):
        for nama, (obj, _) in self.pose.items():
            with self.subTest(pose=nama):
                periksa_kulit(self, obj["baju"])
                for s in (-1, 1):
                    periksa_kulit(self, obj[f"tangan{s}"])
                    manset = permukaan(obj[f"manset{s}"])
                    self.assertTrue(manset.overlap(permukaan(obj["baju"])))
                    self.assertTrue(manset.overlap(permukaan(obj[f"tangan{s}"])))

    def test_tinta_dalam_menyaring_cekungan_siku_baju(self):
        baju = self.pose["gigil"][0]["baju"]
        kol = bpy.data.collections["kurir:gigil"]
        luar = kol.objects[baju.name + "luar"]
        dalam = kol.objects[baju.name + "dalam"]
        self.assertLess(len(dalam.data.polygons), len(luar.data.polygons))


if __name__ == "__main__":
    pilihan = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    hasil = unittest.main(argv=[sys.argv[0], *pilihan], exit=False)
    if not hasil.result.wasSuccessful():
        raise RuntimeError("Uji geometri tokoh gagal")
