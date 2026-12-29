"""Periksa aset yang akan digambar tanpa menjalankan Blender."""
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


class PilihanAset(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.proyek = Path(folder.name)
        self.alat = Path(__file__).resolve().parents[1] / "alat"
        with patch.dict(os.environ, HYPOVERUM_PROYEK=folder.name), patch.object(sys, "path", sys.path.copy()):
            self.pilih = runpy.run_path(str(self.alat / "lokasi.py"))["pilih"]
        self.alam = {"langit_siang": (), "daun_malam": ()}

    def test_daftar_kosong_melewati_tahap(self):
        self.assertEqual(self.pilih(self.alam, [], "Alam"), [])

    def test_tanpa_filter_semua_pose_dalam_daftar_diproses(self):
        kamera = {"kurir:senang": (), "kepala:periksa": ()}
        self.assertEqual(self.pilih(kamera, None, "Tokoh"), list(kamera))

    def test_kelompok_yang_tidak_didaftarkan_hanya_digambar_jika_diminta(self):
        (self.proyek / "gambar/daftar.py").write_text("KAMERA = {}\n")
        tugas = "import lokasi; lokasi.gambar({'langit': (print, 'langit')}, 'Alam')"

        def jalankan(*nama):
            return subprocess.check_output(
                [sys.executable, "-B", "-c", tugas, *nama],
                cwd=self.alat, env=dict(os.environ, HYPOVERUM_PROYEK=str(self.proyek)), text=True,
            ).strip()

        self.assertEqual(jalankan(), "")
        self.assertEqual(jalankan("langit"), "langit")

    def test_hanya_nama_yang_diminta(self):
        self.assertEqual(self.pilih(self.alam, ["daun_malam"], "Alam"), ["daun_malam"])

    def test_nama_asing_menghentikan_tahap(self):
        with self.assertRaisesRegex(SystemExit, "langit_pagi"):
            self.pilih(self.alam, ["langit_siang", "langit_pagi"], "Alam")


class DaftarPustaka(unittest.TestCase):
    """Cocokkan nama di README dan konstanta Rust dengan alat gambar."""

    def setUp(self):
        self.akar = Path(__file__).resolve().parents[1]

    def baca(self, nama):
        return (self.akar / nama).read_text()

    def test_ekspresi_di_readme_sama_dengan_wajah(self):
        blok = re.search(r"EKSPRESI = (\{.*?\}|dict\(.*?\))", self.baca("alat/wajah.py"), re.S).group(1)
        ada = set(re.findall(r"[\"'](\w+)[\"']\s*:|\b(\w+)\s*(?:=|,|\))", blok))
        ada = {a or b for a, b in ada}
        baris = next(b for b in self.baca("README.md").splitlines() if b.startswith("| Ekspresi tetap |"))
        tertulis = set(re.findall(r"`(\w+)`", baris))
        self.assertGreaterEqual(len(tertulis), 26)
        self.assertLessEqual(tertulis, ada)

    def test_berkas_di_benda_rs_dibuat_oleh_alat(self):
        alat = self.baca("alat/ruang.py") + self.baca("alat/benda.py") + self.baca("alat/alam.py")
        for berkas in re.findall(r'"([\w]+)\.(?:png|jpg)"', self.baca("src/benda.rs")):
            dasar = re.sub(r"(_k|\d+)$", "", berkas)
            with self.subTest(berkas):
                self.assertTrue(dasar in alat or dasar.rsplit("_", 1)[0] in alat, berkas)
