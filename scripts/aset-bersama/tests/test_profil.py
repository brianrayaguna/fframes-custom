"""Uji folder, filter, dan mutu pada koleksi sementara."""

import json
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path

from PIL import Image

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
from katalog.mutu import audio, raster
from katalog.profil import profile, publish


class Koleksi(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name).resolve()
        self.root = self.home / "aset-bersama"
        self.root.mkdir()
        self.folder = self.home / "aset-profil"

    def cli(self, *args):
        return subprocess.check_output(
            [sys.executable, TOOLS / "aset.py", "--root", self.root, *args], text=True
        )

    def test_filter_and_refresh(self):
        path = "audio/sfx/tes.wav"
        src = self.home / "tes.wav"
        with wave.open(str(src), "wb") as f:
            f.setparams((1, 2, 48000, 0, "NONE", ""))
            f.writeframes(b"\x00\x10" * 4800)
        self.cli(
            "tambah",
            src,
            "--id",
            "tes",
            "--jenis",
            "sfx",
            "--guna",
            "Ketuk",
            "--lisensi",
            "Orisinal",
            "--sumber",
            "Rekaman sendiri",
            "--tag",
            "flofarana",
        )
        self.assertIn("Ketuk", self.cli("cari", "--profil", "flofarana"))
        self.assertNotIn("Ketuk", self.cli("cari", "--profil", "bersama"))
        self.cli("profil")
        link = self.folder / "flofarana" / path
        self.assertTrue(link.is_symlink() and link.samefile(self.root / path))
        self.assertFalse(link.readlink().is_absolute())
        self.cli("profil")
        pack = self.root / "licenses/packs/impor.json"
        data = json.loads(pack.read_text())
        data[path]["tags"] = ["geoverum", "flofarana"]
        pack.write_text(json.dumps(data))
        self.cli("profil")
        self.assertFalse(link.is_symlink())
        self.assertIn("Ketuk", self.cli("cari", "--profil", "bersama"))

    def test_existing_file_is_safe(self):
        path = "hypoverum/raut.png"
        local = self.folder / path
        for f in (local, self.root / path):
            f.parent.mkdir(parents=True)
            f.write_bytes(b"local")
        with self.assertRaises(ValueError):
            publish(self.root, [path], {})
        self.assertEqual(local.read_bytes(), b"local")
        self.assertEqual(profile(path, {}), "hypoverum")
        self.assertEqual(profile("maps/natural-earth/dunia.zip", {}), "bersama")
        self.assertEqual(profile("fonts/RockSalt-Regular.ttf", {}), "inverium")

    def test_icon_aliases_keep_both_paths_searchable(self):
        folder = self.root / "icons/outline"
        folder.mkdir(parents=True)
        for file in ("a.svg", "b.svg"):
            (folder / file).write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')
        self.cli("katalog")
        html = (self.root / "katalog.html").read_text()
        data = json.loads(
            html.split('type="application/json">')[1].split("</script>")[0]
        )
        self.assertEqual(data["files"]["Ikon"], ["icons/outline/a.svg"])
        self.assertEqual(
            data["details"]["icons/outline/a.svg"]["aliases"], ["icons/outline/b.svg"]
        )

    def test_quality(self):
        path = Path("ready/icon.png")
        self.assertEqual(raster(path, Image.new("RGBA", (1024, 1024)))[0], "perbaiki")
        for width, result in [(512, "perbaiki"), (1024, "lulus")]:
            image = Image.new("RGB", (width, width), "white")
            self.assertEqual(raster(path, image)[0], result)
        wav = self.home / "efek.wav"
        for sample, result in [(0, "perbaiki"), (-32768, "perbaiki"), (16000, "lulus")]:
            with wave.open(str(wav), "wb") as f:
                f.setparams((1, 2, 48000, 0, "NONE", ""))
                f.writeframes(sample.to_bytes(2, "little", signed=True) * 4800)
            self.assertEqual(audio(wav)[0], result)
