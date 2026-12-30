"""Integrasi perintah harian dengan generator asli di direktori sementara."""

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


class Episode(unittest.TestCase):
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
