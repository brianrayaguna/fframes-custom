"""Periksa aset yang akan digambar tanpa menjalankan Blender."""
import os
from pathlib import Path
import runpy
import sys
import tempfile
import unittest
from unittest.mock import patch


class PilihanAset(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        alat = Path(__file__).resolve().parents[1] / "alat"
        with patch.dict(os.environ, HYPOVERUM_PROYEK=folder.name), patch.object(sys, "path", sys.path.copy()):
            self.pilih = runpy.run_path(str(alat / "lokasi.py"))["pilih"]
        self.alam = {"langit_siang": (), "daun_malam": ()}

    def test_daftar_kosong_melewati_tahap(self):
        self.assertEqual(self.pilih(self.alam, [], "Alam"), [])

    def test_tanpa_daftar_mengerjakan_semua(self):
        self.assertEqual(self.pilih(self.alam, None, "Alam"), ["langit_siang", "daun_malam"])

    def test_hanya_nama_yang_diminta(self):
        self.assertEqual(self.pilih(self.alam, ["daun_malam"], "Alam"), ["daun_malam"])

    def test_nama_asing_menghentikan_tahap(self):
        with self.assertRaisesRegex(SystemExit, "langit_pagi"):
            self.pilih(self.alam, ["langit_siang", "langit_pagi"], "Alam")
