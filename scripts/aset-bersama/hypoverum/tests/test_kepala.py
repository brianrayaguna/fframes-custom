"""Uji tanpa Blender. Jalankan dengan python3 -m unittest discover -s tests."""
import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "alat"))
from kepala import bentuk_kepala


class Siluet(unittest.TestCase):
    def test_dahi_tetap_sesuai_topi(self):
        self.assertEqual(bentuk_kepala(.6, 0., .8), (.6, 0., .8))

    def test_pipi_dan_dagu_tidak_simetris(self):
        kiri = bentuk_kepala(.8, 0., -.6)
        kanan = bentuk_kepala(-.8, 0., -.6)
        self.assertGreater(abs(kiri[0] + kanan[0]), .012)
        self.assertLess(abs(kiri[0] + kanan[0]), .09)
        x, y, z = bentuk_kepala(0., 0., -1.)
        self.assertGreater(abs(x), .015)
        self.assertGreater(y, 0.)
        self.assertTrue(-1. < z < -.92)

    def test_kurva_pipi_mulus_sampai_dagu(self):
        for sisi in (-1, 1):
            p = [bentuk_kepala(sisi*math.sin(i*math.pi/360), 0., -math.cos(i*math.pi/360))
                 for i in range(181)]
            self.assertTrue(all(a[2] < b[2] for a, b in zip(p, p[1:])))
            self.assertTrue(all(math.dist(a,b) < .013 for a,b in zip(p,p[1:])))
            self.assertLess(max(abs(t[0]) for t in p), 1.06)
