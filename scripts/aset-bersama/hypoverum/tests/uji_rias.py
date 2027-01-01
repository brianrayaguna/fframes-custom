"""Jalankan dengan lingkungan Skia dari gambar.sh. Semua bahan dibuat di folder sementara."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import numpy as np
import skia


class TataRaut(unittest.TestCase):
    def test_alis_dan_mulut_tetap_di_muka_tanpa_mengubah_setelan_manual(self):
        alat = Path(__file__).resolve().parents[1] / "alat"
        with tempfile.TemporaryDirectory() as nama:
            p = Path(nama)
            (p / "src").mkdir()
            polos = p / "gambar/polos"
            polos.mkdir(parents=True)
            sf = skia.Surface(320, 320)
            c = sf.getCanvas()
            c.clear(0)
            c.drawCircle(160, 160, 110, skia.Paint(Color=skia.ColorWHITE))
            c.drawRect(skia.Rect.MakeWH(320, 122), skia.Paint(Color=0xff432510))
            sf.makeImageSnapshot().save(str(polos / "uji_diam.png"), skia.kPNG)
            data = dict(dekat=False, kepala=[160, 160], r=110, miring=0, kumis=None,
                        kaki=[160, 310], ppt=900, titik={"tumit_kiri": [110, 310]})
            (polos / "uji_diam.json").write_text(json.dumps(data))
            (p / "gambar/daftar.py").write_text("""
from wajah import EKSPRESI

WAJAH = {f"{raut}_{v}": ("uji:diam", raut, v, "netral") for raut in EKSPRESI for v in (0, 1)}
WAJAH["manual"] = ("uji:diam", "angkuh", 0, "netral", (0, .08), .90)
AKTING = {
    "gerak": ("uji:diam", "netral", (.1, .2), .9),
    "senja_kanan": ("uji:diam", "senja", (.1, .2), .9),
    "senja_kiri": ("uji:diam", "senja:balik", (.1, .2), .9),
}
""")
            subprocess.run([sys.executable, "-B", str(alat / "rias.py")], check=True,
                           env=dict(os.environ, HYPOVERUM_PROYEK=nama))
            info = json.loads((polos / "daftar.json").read_text())
            daftar_rs = (p / "src/daftar.rs").read_text()
            self.assertIn("Waktu::Senja", daftar_rs)
            self.assertNotIn(":Balik", daftar_rs)

            def buka(kode):
                img = skia.Image.open(str(p / "film" / (kode + ".png")))
                return img.toarray(colorType=skia.kRGBA_8888_ColorType)

            dasar = buka("gerak")
            self.assertTrue(np.any(buka("senja_kanan") != buka("senja_kiri")))
            x, y = info["gerak"][2:4]
            self.assertAlmostEqual(info["gerak"][6][0], x + 11)
            self.assertAlmostEqual(info["gerak"][6][1], y - 150 + 22)
            self.assertEqual(info["gerak"][6][2], 99)
            self.assertEqual(info["gerak"][5]["tumit_kiri"], [x - 50, y])
            putih = dasar[:, :, 1] > 200
            self.assertTrue(np.any(buka("manual")[~putih] != dasar[~putih]))
            otomatis = info.keys() - {"gerak", "manual", "senja_kanan", "senja_kiri"}
            self.assertGreaterEqual(len(otomatis), 52)
            for kode in sorted(otomatis):
                with self.subTest(kode=kode):
                    gambar = buka(kode)
                    self.assertEqual(gambar.shape, dasar.shape)
                    tinta = np.any(gambar != dasar, axis=2)
                    self.assertLess(np.count_nonzero(tinta & ~putih), 10)
                    self.assertGreater(np.count_nonzero(tinta & putih), 450)


if __name__ == "__main__":
    unittest.main()
