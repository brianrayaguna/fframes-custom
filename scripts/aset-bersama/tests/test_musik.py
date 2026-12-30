"""Semua stem berawal serentak dan dapat dirakit kembali tanpa limiter."""

import json
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path

import numpy as np

SCRIPT = Path(__file__).resolve().parents[1] / "audio/musik.py"


class Musik(unittest.TestCase):
    def test_stems_and_rerun(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            cmd = [sys.executable, str(SCRIPT), folder, "--lagu", "jejak"]
            subprocess.run(cmd, check=True)
            metadata = root / "licenses/packs/musik.json"
            data = json.loads(metadata.read_text())
            self.assertEqual(len(data), 5)
            layers = {}
            for filename, info in data.items():
                with wave.open(str(root / filename)) as src:
                    self.assertEqual(
                        (src.getframerate(), src.getnchannels(), src.getsampwidth()),
                        (48000, 2, 2),
                    )
                    self.assertGreater(src.getnframes(), 25 * 48000)
                    x = np.frombuffer(src.readframes(src.getnframes()), "<i2").astype(
                        np.int32
                    )
                    self.assertGreater(x.std(), 100)
                    self.assertLess(np.max(np.abs(x)), 30000)
                    layers[info["part"]] = x
            mix = layers.pop("utuh")
            self.assertEqual(set(layers), {"bas", "harmoni", "melodi", "perkusi"})
            self.assertLessEqual(np.max(np.abs(mix - sum(layers.values()))), 2)
            subprocess.run(cmd, check=True)
            self.assertEqual(data, json.loads(metadata.read_text()))
            track = root / next(iter(data))
            track.write_bytes(b"edit lokal")
            self.assertNotEqual(
                subprocess.run(cmd, check=False, capture_output=True).returncode, 0
            )
            self.assertEqual(track.read_bytes(), b"edit lokal")
