"""Uji pemasangan properti tanpa jaringan atau aset milik episode."""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
VENV = TOOLS.parents[1] / "projects/aset-bersama/.venv/bin/python"


class TestProperti(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.work = Path(folder.name)
        self.cache = self.work / "asal/licenses/properti"
        self.cache.mkdir(parents=True)
        self.target = self.work / "hasil"
        self.image = self.target / "ready/properti/bulat.png"
        self.pack = self.target / "licenses/packs/visual.json"
        self.svg = self.cache / "bulat.svg.bin"
        self.svg.write_bytes(
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 8 16">'
            b'<circle r="3" cx="4" cy="8" fill="red"/></svg>'
        )
        self.install_index("cc-0")

    def install_index(self, license_id):
        index = self.cache / "indeks.json.bin"
        index.write_text(
            json.dumps(
                [
                    {
                        "author": "Studio Contoh",
                        "category": "Shapes",
                        "name": "Round",
                        "license": license_id,
                    }
                ]
            )
        )
        metadata = {
            "commit": "0" * 40,
            "index_sha256": hashlib.sha256(index.read_bytes()).hexdigest(),
            "icons": {
                "bulat": {
                    "file": "Shapes/Studio_Contoh/Round.svg",
                    "sha256": hashlib.sha256(self.svg.read_bytes()).hexdigest(),
                    "usage": "Penanda lingkaran",
                    "tags": ["tanda", "merah"],
                }
            },
        }
        (self.work / "bioicons.json").write_text(json.dumps(metadata))

    def install(self, success):
        cli = TOOLS / "visual/properti.py"
        self.assertTrue(cli.is_file(), "Belum ada pemasang properti CC0")
        shutil.copyfile(cli, self.work / cli.name)
        run = subprocess.run(
            [
                str(VENV if VENV.is_file() else sys.executable),
                self.work / cli.name,
                self.target,
                "--cache",
                self.work / "asal",
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(run.returncode == 0, success, run.stdout + run.stderr)
        return run.stderr

    def test_offline_install_preserves_provenance_and_rerun_changes_nothing(self):
        self.install(True)
        png = self.image.read_bytes()
        self.assertTrue(png.startswith(b"\x89PNG\r\n\x1a\n"))
        self.assertEqual(int.from_bytes(png[20:24], "big"), 1536)
        info = json.loads(self.pack.read_text())["ready/properti/bulat.png"]
        self.assertEqual(info["license"], "CC0 1.0")
        self.assertEqual(info["sha256"], hashlib.sha256(png).hexdigest())
        self.assertIn("Studio Contoh", info["source"])
        self.assertTrue(info["page"].endswith("/cc-0/Shapes/Studio_Contoh/Round.svg"))
        os.utime(self.image, (1, 1))
        self.install(True)
        self.assertEqual(self.image.stat().st_mtime, 1)

    def test_wrong_license_stops_install_even_with_matching_hash(self):
        self.install_index("cc-by")
        self.assertIn("CC0", self.install(False))
        self.assertFalse(self.image.exists())

    def test_inkscape_only_selected_is_not_an_event(self):
        self.svg.write_bytes(
            self.svg.read_bytes().replace(
                b"<circle ", b'<circle only_selected="false" '
            )
        )
        self.install_index("cc-0")
        self.install(True)
        self.assertTrue(self.image.is_file())

    def test_cache_tampering_stops_before_rasterization(self):
        self.svg.write_bytes(b"bukan berkas yang disetujui")
        self.assertIn("SHA-256", self.install(False))
        self.assertFalse(self.pack.exists())

    def test_linked_resources_and_active_svg_are_rejected(self):
        for element in (
            b'<image href="file:///outside"/>',
            b"<script>console.log(1)</script>",
            b'<style>@import "other.css"</style>',
            b'<path onload="foo()"/>',
        ):
            with self.subTest(element=element):
                self.svg.write_bytes(
                    b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1 1">'
                    + element
                    + b"</svg>"
                )
                self.install_index("cc-0")
                self.assertIn("SVG", self.install(False))
                self.assertFalse(self.image.exists())

    def test_conflicting_file_kept_and_no_partial_pack_written(self):
        self.image.parent.mkdir(parents=True)
        self.image.write_bytes(b"versi pengguna")
        self.assertIn("bulat.png", self.install(False))
        self.assertEqual(self.image.read_bytes(), b"versi pengguna")
        self.assertFalse((self.target / "licenses").exists())

    def test_output_symlink_cannot_redirect_installation(self):
        self.image.parent.parent.mkdir(parents=True)
        self.image.parent.symlink_to(self.work, target_is_directory=True)
        self.assertIn("properti", self.install(False))
        self.assertFalse((self.work / "bulat.png").exists())
