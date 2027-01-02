"""Uji daftar episode, tahap gambar dan perakitan tanpa menjalankan Blender asli."""
from dataclasses import replace
import os
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

AKAR = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(AKAR / "alat"), str(AKAR / "kuas")]
import episode
import gambar
import rakit


def contoh():
    with tempfile.TemporaryDirectory() as t:
        p = Path(t) / "gambar"
        p.mkdir()
        (p / "daftar.py").write_text((AKAR / "contoh/mulai/daftar.py").read_text())
        d = gambar.muat(Path(t))
    return SimpleNamespace(TOKOH=dict(d.TOKOH), WARNA=dict(d.WARNA), ADEGAN=dict(d.ADEGAN), POSE=dict(d.POSE))


class Daftar(unittest.TestCase):
    def test_salah_tulis_ditemukan_sebelum_blender(self):
        d = contoh()
        self.assertEqual(episode.periksa(d), [])
        d.POSE["a"] = replace(d.POSE["penjaga_diam"], adegan="tidak_ada")
        d.POSE["b"] = replace(d.POSE["penjaga_kedip"], letak=(1, 0, 0))
        d.POSE["halaman_langit"] = d.POSE["penjaga_diam"]
        salah = "\n".join(episode.periksa(d))
        for x in ("Pose a: adegan", "Pose b: badan dan letaknya", "Pose halaman_langit: nama sama"):
            self.assertIn(x, salah)

    def test_hanya_perubahan_umpan_yang_mengulang_blender(self):
        d = contoh()
        awal = gambar.sidik_umpan(d, "penjaga_diam")
        d.WARNA["penjaga"] = {"kulit": "#ffffff"}
        d.POSE["penjaga_diam"] = replace(d.POSE["penjaga_diam"], cat={"uban": 0}, titik={"t": "wrist.L"})
        self.assertEqual(gambar.sidik_umpan(d, "penjaga_diam"), awal)
        d.POSE["penjaga_diam"] = replace(d.POSE["penjaga_diam"], lirik=(.5, 0))
        self.assertNotEqual(gambar.sidik_umpan(d, "penjaga_diam"), awal)

    def test_ujung_jari_diperpanjang_satu_ruas(self):
        s = {"sendi2d": {"finger2-2.L": [100, 40], "finger2-3.L": [120, 44], "wrist.L": [80, 40]}}
        self.assertEqual(episode.sendi(s, "ujung2.L"), [105., 36.])
        self.assertEqual(episode.sendi(s, "wrist.L"), [60., 30.])

    def test_benda_jauh_bergeser_lebih_sedikit(self):
        a = contoh().ADEGAN["halaman"]
        self.assertAlmostEqual(a.dalam(0), 1)
        self.assertLess(a.dalam(-30), 1)
        self.assertGreater(a.dalam(12), 1)


class Tahap(unittest.TestCase):
    def test_mulai_menjaga_suntingan_sebelum_inverium_dipasang(self):
        for nama in ("src/lib.rs", "src/main.rs", "src/daftar.rs"):
            with self.subTest(nama=nama), tempfile.TemporaryDirectory() as t:
                p = Path(t)
                (p / "src").mkdir()
                cargo = p / "Cargo.toml"
                awal = '[package]\nname = "uji"\n\n[dependencies]\n'
                cargo.write_text(awal)
                (p / nama).write_text("karya episode")
                with self.assertRaises(SystemExit):
                    gambar.mulai(p)
                self.assertEqual((p / nama).read_text(), "karya episode")
                self.assertEqual(cargo.read_text(), awal)
                self.assertFalse((p / "gambar/daftar.py").exists())

    def test_blender_gagal_tidak_dicatat_selesai(self):
        d = contoh()
        with tempfile.TemporaryDirectory() as t, patch.dict(os.environ, BLENDER="/usr/bin/false"):
            (Path(t) / "gambar").mkdir()
            with self.assertRaises(SystemExit) as e:
                gambar.tahap_pose(d, Path(t), ["penjaga_diam"], 1)
            self.assertIn("Blender gagal", str(e.exception))
            self.assertEqual(gambar.baca(Path(t) / "gambar/umpan/sidik.json"), {})
            (Path(t) / "film").mkdir()
            with self.assertRaises(SystemExit) as e:
                gambar.tahap_tokoh(d, Path(t), ["penjaga_diam"])
            self.assertIn("belum sesuai daftar", str(e.exception))

    def test_daftar_rust_menulis_letak_dan_kedalaman(self):
        d = contoh()
        with tempfile.TemporaryDirectory() as t:
            p = Path(t)
            (p / "gambar/umpan").mkdir(parents=True)
            (p / "src").mkdir()
            gambar.tulis(p / "gambar/umpan/lukisan.json", {"penjaga_diam": dict(sidik="", letak=[516, 207], titik={"jari": [10., 20.]})})
            gambar.rust(d, p)
            isi = (p / "src/daftar.rs").read_text()
        self.assertIn('HALAMAN_LANGIT: Lukisan = Lukisan { berkas: "halaman_langit.png", x: -320.0, y: 0.0, dalam: Dalam::Rata(0.0000) }', isi)
        self.assertIn("HALAMAN_TANAH", isi)
        self.assertIn("Dalam::Tanah", isi)
        self.assertIn("PENJAGA_DIAM_JARI: (f32, f32) = (10.0, 20.0)", isi)
        self.assertNotIn("PENJAGA_TUNJUK:", isi)

    def test_daftar_rust_menjaga_kode_yang_disunting(self):
        d = contoh()
        with tempfile.TemporaryDirectory() as t:
            p = Path(t)
            (p / "src").mkdir()
            tujuan = p / "src/daftar.rs"
            gambar.rust(d, p)
            del d.ADEGAN["halaman"].lapis["pagar"]
            gambar.rust(d, p)
            self.assertNotIn("HALAMAN_PAGAR", tujuan.read_text())
            suntingan = tujuan.read_text() + "// perubahan manual\n"
            tujuan.write_text(suntingan)
            with self.assertRaises(SystemExit):
                gambar.rust(d, p)
            self.assertEqual(tujuan.read_text(), suntingan)

    def test_mulai_menolak_proyek_lama(self):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t)
            (p / "src").mkdir()
            (p / "Cargo.toml").write_text(
                '[package]\nname = "uji-inverium"\n\n[dependencies]\nfframes = "1"\n'
                'fframes_skia_renderer = { version = "1", features = ["vulkan", "cli"] }\n'
            )
            gambar.mulai(p)
            self.assertIn("use uji_inverium::", (p / "src/main.rs").read_text())
            self.assertIn("\ninverium = { path", (p / "Cargo.toml").read_text())
            (p / "src/lib.rs").write_text("milik saya")
            with self.assertRaises(SystemExit):
                gambar.mulai(p)
            self.assertEqual((p / "src/lib.rs").read_text(), "milik saya")

    def test_mulai_melindungi_templat_sebelum_pemilihan_perender(self):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t)
            lama = ('[package]\nname = "lukis"\n\n[dependencies]\n'
                    'fframes_skia_renderer = { version = "1", features = ["metal"] }\n')
            (p / "Cargo.toml").write_text(lama)
            with self.assertRaisesRegex(SystemExit, "cli"):
                gambar.mulai(p)
            self.assertEqual((p / "Cargo.toml").read_text(), lama)
            self.assertFalse((p / "src").exists())


class Rakit(unittest.TestCase):
    def test_nomor_ekspor_melampaui_dua_digit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "cerita"
            folder = root / "output"
            self.assertEqual(rakit.ekspor_baru(root), folder / "cerita-v01.mp4")
            folder.mkdir(parents=True)
            for nama in ("film-v102.mp4", "cerita-v99.mp4", "cerita-v100.mp4", "cerita-versi.mp4"):
                (folder / nama).touch()
            self.assertEqual(rakit.ekspor_baru(root), folder / "cerita-v101.mp4")

    def test_lanjut_mengenali_gambar_dan_kode_baru_meski_durasinya_sama(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for folder in ("src", "film", "media", "output"):
                (root / folder).mkdir()
            awal = rakit.sidik_masukan(root)
            (root / "output/bab.mp4").write_bytes(b"potongan")
            self.assertEqual(rakit.sidik_masukan(root), awal)
            for nama in ("src/lib.rs", "film/tokoh.png", "media/derau.png", "Cargo.toml"):
                with self.subTest(nama=nama):
                    sumber = root / nama
                    sumber.write_bytes(b"lama")
                    sebelumnya = rakit.sidik_masukan(root)
                    sumber.write_bytes(b"baru")
                    self.assertNotEqual(rakit.sidik_masukan(root), sebelumnya)

    def test_potongan_menutup_film_di_batas_gop(self):
        for panjang, detik in ((72, 1), (1441, 60), (5, 60), (1000, .1)):
            r = rakit.potong(panjang, detik)
            self.assertEqual([x for a, b in r for x in range(a, b)], list(range(panjang)))
            self.assertTrue(all(a % rakit.GOP == 0 for a, _ in r))


if __name__ == "__main__":
    unittest.main()
