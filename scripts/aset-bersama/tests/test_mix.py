"""Exercise the production meter with isolated stereo float stems."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np
from scipy.io import wavfile

TOOL = Path(__file__).resolve().parents[1] / "audio" / "periksa.py"


class Mix(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.stems = self.root / "tracks"
        self.stems.mkdir()
        rate = 48000
        t = np.arange(rate * 4) / rate
        voice = np.sin(t * 2 * np.pi * 1400) * 0.08
        music = np.where(t < 2, np.sin(t * 2 * np.pi * 400) * 0.012, 0)
        fx = np.where((t >= 0.6) & (t < 1.2), voice * 2, 0)
        for name, data in {
            "voice": voice,
            "music": music,
            "effects": fx,
            "ambience": t * 0,
            "master": music + voice + fx,
        }.items():
            self.write(name, data)
        self.meta = {
            "sample_rate": rate,
            "samples": len(t),
            "tracks": [
                {
                    "file": "jet",
                    "start_seconds": 0.6,
                    "end_seconds": 1.2,
                    "mix": {"role": "action"},
                },
                {
                    "file": "lagu",
                    "start_seconds": 0,
                    "end_seconds": 2,
                    "mix": {"role": "music", "duck": {"depth_db": 8}},
                },
            ],
        }
        self.words = self.root / "words.json"
        self.words.write_text(
            json.dumps(
                {
                    "cues": [
                        {
                            "start": 0,
                            "end": 3,
                            "words": [{"text": "Jenewa", "start": 0.55, "end": 1.3}],
                        }
                    ]
                }
            )
        )

    def write(self, name, data):
        wavfile.write(
            self.stems / (name + ".wav"),
            48000,
            np.column_stack([data, data]).astype("f"),
        )

    def audit(self, *args, ok=True, profil="geoverum"):
        (self.stems / "tracks.json").write_text(json.dumps(self.meta))
        run = subprocess.run(
            [
                sys.executable,
                str(TOOL),
                str(self.root),
                profil,
                "--stems",
                str(self.stems),
                "--caption",
                str(self.words),
                *args,
            ],
            text=True,
            check=False,
            capture_output=True,
        )
        self.assertEqual(run.returncode == 0, ok, run.stderr + run.stdout)
        if ok:
            return json.loads((self.root / "tinjauan/audio/laporan.json").read_text())

    def test_inverium_target(self):
        self.assertEqual(self.audit(profil="inverium")["target_lufs"], -16)

    def test_locates_masker_and_respects_only_declared_gaps(self):
        a = self.audit()
        worst = a["benturan"][0]
        self.assertAlmostEqual(worst["margin_lu"], -6, delta=0.25)
        self.assertIn("jet", worst["trek"])
        self.assertIn("Jenewa", worst["kata"])
        self.assertTrue(a["jeda_latar"])
        self.assertEqual(a["duck_positif"], ["lagu"])
        self.assertGreater(a["blok_pita_berisiko"], 0)
        self.assertTrue(a["frasa"])
        self.assertAlmostEqual(a["median_jarak_lu"]["music"], 17, delta=2)
        self.assertIsNone(a["median_jarak_lu"]["ambience"])
        self.assertIn("music", a["frasa"][0]["jarak_lu"])
        b = self.audit("--hening", "1.9..4")
        self.assertFalse(b["jeda_latar"])
        self.assertTrue(b["benturan"])
        self.assertTrue(self.audit("--hening", "2.2..2.6")["jeda_latar"])

    def test_silence_and_missing_voice_do_not_pass_as_clear_speech(self):
        self.write("voice", np.zeros(48000 * 4))
        a = self.audit()
        self.assertIsNone(a["median_margin_lu"])
        self.assertTrue(a["tanpa_narasi"])
        self.assertFalse(a["benturan"])
        self.write("effects", np.zeros(48000))
        self.audit(ok=False)

    def test_content_changes_invalidate_measurements_and_review_is_mono(self):
        a = self.audit("--dengar", "0..2")
        rate, sample = wavfile.read(self.root / "tinjauan/audio/dengar.wav")
        self.assertEqual(rate, 48000)
        self.assertEqual(sample.ndim, 1)
        self.assertGreater(len(sample), 2 * 48000)
        self.write("effects", np.zeros(48000 * 4))
        b = self.audit()
        self.assertGreater(a["risiko_persen"], b["risiko_persen"])
        self.assertFalse(b["benturan"])

    def test_delivery_checks_actual_file_and_flags_unrelated_duration(self):
        out = self.root / "short.wav"
        wavfile.write(out, 44100, np.zeros(44100, "i2"))
        report = self.audit("--final", str(out))
        self.assertEqual(report["ekspor"]["kanal"], 1)
        self.assertTrue(any("durasi" in w for w in report["perhatian"]))
        self.assertTrue(any("stereo" in w for w in report["perhatian"]))
