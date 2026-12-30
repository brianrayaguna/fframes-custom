"""Periksa posisi panggul dan panjang ruas tanpa Blender."""
import math
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "alat"))
from tungkai import Pijak, Tumpuan


class Tungkai(unittest.TestCase):
    def test_merapatkan_kaki_tidak_menciutkan_panggul(self):
        _, biasa = Tumpuan.berdiri().hitung()
        _, rapat = Tumpuan.berdiri(.7).hitung()
        for s in (-1, 1):
            self.assertAlmostEqual(rapat[s].pangkal[0], biasa[s].pangkal[0])
            self.assertLess(abs(rapat[s].pergelangan[0]), abs(biasa[s].pergelangan[0]))

    def test_tapak_yang_sama_tetap_di_lantai_saat_melangkah(self):
        _, diam = Tumpuan.berdiri().hitung()
        for kanan in (Pijak(.09, .06), Pijak(.11, -.04, .07), Pijak(.13, -.13)):
            _, kaki = Tumpuan(Pijak(-.094), kanan, (-.046, 0, -.02)).hitung()
            self.assertEqual(kaki[-1].pergelangan, diam[-1].pergelangan)
            self.assertAlmostEqual(kaki[1].pergelangan[2], kanan.z + .034)
            for s in (-1, 1):
                a, b = kaki[s], diam[s]
                self.assertAlmostEqual(math.dist(a.pangkal, a.lutut), math.dist(b.pangkal, b.lutut))
                self.assertAlmostEqual(math.dist(a.lutut, a.pergelangan), math.dist(b.lutut, b.pergelangan))

    def test_buka_lutut_tanpa_menggeser_sepatu(self):
        a = Tumpuan(Pijak(-.12), Pijak(.12), (0, 0, -.05)).hitung()[1]
        b = Tumpuan(Pijak(-.12, arah=-45), Pijak(.12, arah=45), (0, 0, -.05)).hitung()[1]
        for s in (-1, 1):
            self.assertEqual(a[s].pergelangan, b[s].pergelangan)
            self.assertGreater(s * (b[s].lutut[0] - a[s].lutut[0]), .035)
            self.assertLess(b[s].lutut[1], 0)

    def test_tolak_langkah_di_luar_jangkauan(self):
        with self.assertRaises(ValueError):
            Tumpuan(Pijak(-.1), Pijak(.6)).hitung()
        with self.assertRaises(ValueError):
            Tumpuan(Pijak(-.1), Pijak(.1, z=-.05)).hitung()
