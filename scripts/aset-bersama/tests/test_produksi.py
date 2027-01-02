"""Jalankan CLI pada koleksi terisolasi. Tidak mengubah media produksi."""

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]


def wav(path, sample=1000):
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as stream:
        stream.setparams((2, 2, 48000, 0, "NONE", ""))
        stream.writeframes(sample.to_bytes(2, "little") * 48000)


class Produksi(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.root = self.home / "aset-bersama"
        self.song = self.root / "audio/music/satu.wav"
        wav(self.song)
        (self.root / "licenses/packs").mkdir(parents=True)
        self.info = {
            "id": "musik-satu",
            "kind": "music",
            "usage": "Teluk </script>",
            "tags": ["air"],
            "license": "CC BY 4.0",
            "credit": "Satu oleh Aria",
            "page": "https://example.org/satu",
            "sha256": hashlib.sha256(self.song.read_bytes()).hexdigest(),
        }
        self.records = self.root / "licenses/packs/uji.json"
        self.record()

    def record(self):
        self.records.write_text(json.dumps({"audio/music/satu.wav": self.info}))

    def cli(self, *args, ok=True):
        r = subprocess.run(
            [
                sys.executable,
                str(TOOLS / "aset.py"),
                "--root",
                str(self.root),
                *map(str, args),
            ],
            check=False,
            text=True,
            capture_output=True,
        )
        self.assertEqual(r.returncode == 0, ok, r.stdout + r.stderr)
        return r.stdout + r.stderr

    def test_catalog_does_not_assume_wavs_are_original(self):
        wav(self.root / "audio/sfx/tanpa.wav", 1200)
        wav(self.home / "contoh/media/salin.wav")
        subprocess.run(
            [sys.executable, str(TOOLS / "catalog.py")], cwd=self.root, check=True
        )
        items = json.loads((self.root / "licenses/aset.json").read_text())
        self.assertEqual(items["audio/sfx/tanpa.wav"]["status"], "tinjau")
        song = items["audio/music/satu.wav"]
        self.assertEqual(song["duration"], 0.5)
        self.assertEqual(song["projects"], ["contoh"])
        self.assertEqual(song["status"], "siap")
        self.assertNotIn("Teluk </script>", (self.root / "katalog.html").read_text())
        self.assertIn("Aria", (self.root / "licenses/audio.md").read_text())

    def test_copy_records_content_and_credit_not_name_alone(self):
        episode = self.home / "baru"
        episode.mkdir()
        self.cli("siapkan", episode)
        self.cli("pakai", episode, "musik-satu", "--perubahan", "Volume turun")
        self.cli("pakai", episode, "musik-satu", "--perubahan", "Volume turun")
        self.assertTrue((episode / "output").is_dir())
        self.assertEqual(
            (episode / "media/satu.wav").read_bytes(), self.song.read_bytes()
        )
        self.assertEqual(len(json.loads((episode / "aset.json").read_text())), 1)
        credits = self.cli("kredit", episode)
        for expected in [
            "Aria",
            "https://creativecommons.org/licenses/by/4.0/",
            "Volume turun",
        ]:
            self.assertIn(expected, credits)
        wav(episode / "media/satu.wav", 99)
        self.cli("kredit", episode, ok=False)
        self.cli("pakai", episode, "musik-satu", ok=False)
        self.assertNotEqual(
            (episode / "media/satu.wav").read_bytes(), self.song.read_bytes()
        )

    def test_missing_provenance_and_replaced_files_block_use(self):
        episode = self.home / "baru"
        episode.mkdir()
        self.cli("siapkan", episode)
        for field in ("credit", "page", "sha256"):
            value = self.info.pop(field)
            self.record()
            self.cli("pakai", episode, "musik-satu", ok=False)
            self.info[field] = value
        self.record()
        wav(self.song, 2000)
        self.cli("pakai", episode, "musik-satu", ok=False)
        self.cli("cek", ok=False)
        self.assertFalse((episode / "media/satu.wav").exists())

    def test_report_duplicate_and_unregistered_files(self):
        wav(self.root / "audio/sfx/salinan.wav")
        output = self.cli("cek", ok=False)
        self.assertIn("salinan.wav", output)
        self.assertIn("duplikat", output.lower())

    def test_restore_bytes_including_sources_and_protect_destination(self):
        backup = self.home / "salinan"
        other = self.home / "baru"
        key = ".cache/selat/selat.py"
        (self.root / key).parent.mkdir(parents=True)
        (self.root / key).write_bytes(b"resep")
        self.cli("cadangkan", backup)
        self.cli("periksa-cadangan", backup)
        self.cli("pulihkan", backup, other)
        self.assertEqual((other / key).read_bytes(), b"resep")
        self.assertEqual(
            (other / "audio/music/satu.wav").read_bytes(), self.song.read_bytes()
        )
        self.cli("pulihkan", backup, other, ok=False)
        (backup / "isi/audio/music/satu.wav").write_bytes(b"corrupt")
        self.cli("periksa-cadangan", backup, ok=False)
        self.cli("pulihkan", backup, self.home / "rusak", ok=False)
        self.assertFalse((self.home / "rusak").exists())

    def test_symlink_cannot_escape_backup_or_copy(self):
        (self.root / "audio/luar").symlink_to(self.home)
        self.cli("cadangkan", self.home / "salinan", ok=False)
        self.assertFalse((self.home / "salinan").exists())

    def test_import_requires_metadata_and_no_duplicates(self):
        other = self.home / "lain.wav"
        wav(other, 1133)
        args = [
            "tambah",
            other,
            "--id",
            "ketuk-uji",
            "--jenis",
            "sfx",
            "--guna",
            "Pintu",
            "--lisensi",
            "CC0 1.0",
            "--aksen",
            "0.01",
        ]
        self.cli(*args, ok=False)
        self.cli(*args, "--sumber", "https://example.org/ketuk")
        self.cli(
            "tambah",
            other,
            "--id",
            "ketuk-lain",
            "--jenis",
            "sfx",
            "--guna",
            "Pintu",
            "--lisensi",
            "CC0 1.0",
            "--sumber",
            "https://example.org/ketuk",
            ok=False,
        )
        self.cli("cek")
        self.assertIn("ketuk-uji", self.cli("cari", "Pintu"))
        episode = self.home / "episode"
        episode.mkdir()
        self.cli("siapkan", episode)
        self.cli("pakai", episode, "ketuk-uji")
        hasil = json.loads((episode / "aset.json").read_text())
        self.assertEqual(hasil["ketuk-uji"]["accent"], 0.01)

    def test_unsafe_id_and_packs_are_rejected(self):
        self.info["id"] = "../luar"
        self.record()
        self.cli("cek", ok=False)
        self.records.write_text(json.dumps({"../satu.wav": self.info}))
        self.cli("cek", ok=False)

    def test_deleted_pack_and_files_do_not_silently_pass(self):
        self.cli("katalog")
        self.records.unlink()
        self.song.unlink()
        self.assertIn("satu.wav", self.cli("cek", ok=False))

    def test_changed_pack_is_not_trusted_without_source(self):
        self.info["kind"] = "tidak-dikenal"
        self.record()
        self.cli("cek", "--ketat", ok=False)

    def test_truncated_wav_is_rejected_even_with_updated_digest(self):
        self.song.write_bytes(self.song.read_bytes()[:-40])
        self.info["sha256"] = hashlib.sha256(self.song.read_bytes()).hexdigest()
        self.record()
        self.cli("cek", ok=False)

    def test_missing_item_aborts_entire_selection(self):
        episode = self.home / "baru"
        episode.mkdir()
        self.cli("siapkan", episode)
        self.cli("pakai", episode, "musik-satu", "hilang", ok=False)
        self.assertFalse((episode / "media/satu.wav").exists())
        self.assertEqual((episode / "aset.json").read_text().strip(), "{}")

    def test_older_project_files_are_not_overwritten_on_setup(self):
        episode = self.home / "lama"
        episode.mkdir()
        existing = episode / "aset.json"
        existing.write_bytes(b'{"satu": {}}')
        self.cli("siapkan", episode)
        self.assertEqual(existing.read_bytes(), b'{"satu": {}}')

    def test_filed_audio_must_be_listed_when_copying(self):
        episode = self.home / "episode"
        episode.mkdir()
        self.cli("siapkan", episode)
        self.cli("pakai", episode, "musik-satu")
        index = json.loads((self.root / "licenses/aset.json").read_text())
        self.assertEqual(index["audio/music/satu.wav"]["projects"], ["episode"])

    def test_archive_detects_an_asset_added_since_last_backup(self):
        archive = self.home / "snapshot"
        self.cli("cadangkan", archive)
        self.cli("periksa-cadangan", archive, "--bandingkan")
        wav(self.root / "audio/sfx/tambahan.wav", 400)
        self.cli("periksa-cadangan", archive)
        self.assertIn(
            "tambahan.wav",
            self.cli("periksa-cadangan", archive, "--bandingkan", ok=False),
        )

    def test_cached_recording_is_recovered_only_when_checksum_matches(self):
        sys.path.insert(0, str(TOOLS))
        self.addCleanup(sys.path.pop, 0)
        from fetch import cached_audio

        cache = self.home / "cache"
        name = "audio/ambience/ruang.wav"
        wav(cache / name)
        info = {name: {"sha256": self.info["sha256"]}}
        cached_audio(cache, self.root, info)
        self.assertEqual((self.root / name).read_bytes(), self.song.read_bytes())
        wav(cache / name, 555)
        with self.assertRaises(ValueError):
            cached_audio(cache, self.home / "invalid", info)
        self.assertFalse((self.home / "invalid" / name).exists())
