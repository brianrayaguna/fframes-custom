"""Integrasi perintah harian dengan generator asli di direktori sementara."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


class Episode(unittest.TestCase):
    def test_setelan_baru_mengikuti_profil_dan_format(self):
        kasus = [
            ("flofarana", [], "1440x2560 @ 30 fps"),
            ("geoverum", [], "1440x2560 @ 30 fps"),
            ("hypoverum", [], "1440x2560 @ 60 fps"),
            ("hypoverum", ["--format", "landscape"], "2560x1440 @ 60 fps"),
            ("inverium", [], "2560x1440 @ 24 fps"),
        ]
        for profil, opsi, hasil in kasus:
            with self.subTest(profil=profil, opsi=opsi), tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / "video"
                p = subprocess.run(
                    ["just", "new", "uji", "--profil", profil, *opsi, "--dir", path, "--fframes-path", ROOT],
                    cwd=ROOT, capture_output=True, text=True,
                )
                self.assertEqual(p.returncode, 0, p.stderr)
                self.assertIn(hasil, p.stdout)
                canvas = "1080 1920" if hasil.startswith("1440x") else "1920 1080"
                self.assertIn(f'viewBox="0 0 {canvas}"', (path / "src/lib.rs").read_text())
                fps = int(hasil.split()[-2])
                main = (path / "src/main.rs").read_text()
                self.assertIn(f"gop_size: {fps // 2},", main)
                self.assertIn("YuvMatrix::Bt709", main)
                self.assertIn("sample_rate: 48000", main)

    def test_format_yang_bertentangan_ditolak_sebelum_menulis(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "video"
            for opsi in (["--fps", "60"], ["--format=landscape"]):
                p = subprocess.run(["just", "new", "uji", "--profil", "geoverum", "--dir", path, *opsi],
                                   cwd=ROOT, capture_output=True)
                self.assertNotEqual(p.returncode, 0)
                self.assertFalse(path.exists())

    def test_inverium_hanya_mengganti_templat_utuh(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "baru"
            subprocess.run(
                ["just", "new", "uji-inverium", "--backend", "skia-metal", "--dir", path,
                 "--fframes-path", ROOT, "--format", "landscape", "--fps", "24"],
                cwd=ROOT, check=True, capture_output=True,
            )
            mulai = [sys.executable, ROOT / "scripts/aset-bersama/inverium/alat/gambar.py", path, "mulai"]
            main = path / "src/main.rs"
            asli = main.read_bytes()
            main.write_bytes(asli + b"// suntingan\n")
            self.assertNotEqual(subprocess.run(mulai, capture_output=True).returncode, 0)
            self.assertEqual(main.read_bytes(), asli + b"// suntingan\n")
            main.write_bytes(asli)
            subprocess.run(mulai, check=True)
            self.assertTrue((path / "gambar/daftar.py").is_file())
            self.assertIn("SkiaRenderers::gpu", main.read_text())
            self.assertNotIn("SkiaMetalCtx::new", main.read_text())

    def test_mulai_memeriksa_backend_sebelum_mengubah_proyek(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cpu"
            subprocess.run(["just", "new", "uji-cpu", "--backend", "cpu", "--dir", path,
                            "--fframes-path", ROOT], cwd=ROOT, check=True, capture_output=True)
            cargo = (path / "Cargo.toml").read_text()
            p = subprocess.run([sys.executable, ROOT / "scripts/aset-bersama/inverium/alat/gambar.py",
                                path, "mulai"], capture_output=True, text=True)
            self.assertNotEqual(p.returncode, 0)
            self.assertIn("skia-metal", p.stderr)
            self.assertEqual((path / "Cargo.toml").read_text(), cargo)
            self.assertFalse((path / "gambar/daftar.py").exists())

    def test_new_keeps_cli_options_and_adds_production_folders(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "episode-baru"
            subprocess.run(
                [
                    "just",
                    "new",
                    "uji-koleksi",
                    "--title",
                    "Kota Kita",
                    "--dir",
                    str(path),
                    "--fframes-path",
                    str(ROOT),
                    "--fps",
                    "60",
                    "--backend",
                    "cpu",
                ],
                cwd=ROOT,
                check=True,
            )
            self.assertIn(
                "Kota Kita",
                (path / "src/main.rs").read_text() + (path / "src/lib.rs").read_text(),
            )
            self.assertTrue((path / "media/DMSans-Medium.ttf").is_file())
            self.assertTrue((path / "output").is_dir())
            self.assertTrue((path / "tinjauan").is_dir())
            self.assertEqual(json.loads((path / "aset.json").read_text()), {})
