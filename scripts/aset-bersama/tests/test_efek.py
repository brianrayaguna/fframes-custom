"""Exercise generation in a fresh directory. No production files are required."""

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path

import numpy as np

GENERATOR = Path(__file__).resolve().parents[1] / "audio/efek.py"
INDEX = Path("licenses/packs/efek.json")


def generate(root):
    return subprocess.run(
        [sys.executable, GENERATOR, root], capture_output=True, text=True, check=False
    )


class SoundPack(unittest.TestCase):
    def test_pack_has_usable_timing_and_loop_boundaries(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            run = generate(root)
            self.assertEqual(run.returncode, 0, run.stderr)
            pack = json.loads((root / INDEX).read_text())
            paths = {str(f.relative_to(root)) for f in root.rglob("*.wav")}
            self.assertEqual(paths, pack.keys())
            self.assertGreaterEqual(sum(p.startswith("audio/sfx/") for p in pack), 24)
            self.assertGreaterEqual(
                sum(p.startswith("audio/ambience/") for p in pack), 8
            )
            self.assertEqual(len({p["id"] for p in pack.values()}), len(pack))
            self.assertEqual(len({p["sha256"] for p in pack.values()}), len(pack))
            for path, data in pack.items():
                with self.subTest(path=path):
                    self.assertEqual(data["license"], "Orisinal")
                    self.assertTrue(data["usage"] and data["tags"] and data["source"])
                    self.assertTrue(path.startswith(f"audio/{data['kind']}/baru-"))
                    self.assertEqual(
                        hashlib.sha256((root / path).read_bytes()).hexdigest(),
                        data["sha256"],
                    )
                    with wave.open(str(root / path)) as audio:
                        self.assertEqual(audio.getframerate(), 48000)
                        self.assertEqual(audio.getnchannels(), 2)
                        self.assertEqual(audio.getsampwidth(), 2)
                        samples = np.frombuffer(
                            audio.readframes(audio.getnframes()), "<i2"
                        )
                    x = samples.reshape(-1, 2).astype(float) / 32768
                    self.assertLess(np.abs(x).max(), 0.9)
                    self.assertGreater(x.std(), 0.005)
                    self.assertGreater(x.mean(axis=1).std(), 0.55 * x.std())
                    if data["kind"] == "ambience":
                        self.assertTrue(data["loop"])
                        self.assertGreaterEqual(len(x), 12 * 48000)
                        # A splice must not exceed an ordinary step in the bed.
                        step = np.abs(np.diff(x, axis=0))
                        self.assertLessEqual(np.abs(x[0] - x[-1]).max(), step.max())
                        self.assertGreater(x[:240].std(), 0.08 * x.std())
                    else:
                        self.assertFalse(data["loop"])
                        self.assertLessEqual(np.abs(x[[0, -1]]).max(), 1 / 32768)
                        center = round(data["accent"] * 48000)
                        self.assertIn(center, range(len(x)))
                        window = x[max(0, center - 480) : center + 480]
                        self.assertGreater(window.std(), x.std())

    def test_rerun_recovers_missing_audio_but_preserves_an_edited_file(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            first = generate(root)
            self.assertEqual(first.returncode, 0, first.stderr)
            index = root / INDEX
            manifest = index.read_bytes()
            paths = sorted(json.loads(manifest))
            missing, modified = root / paths[0], root / paths[-1]
            original = missing.read_bytes()
            missing.unlink()
            stamp = modified.stat().st_mtime_ns
            repair = generate(root)
            self.assertEqual(repair.returncode, 0, repair.stderr)
            self.assertEqual(missing.read_bytes(), original)
            self.assertEqual(index.read_bytes(), manifest)
            self.assertEqual(modified.stat().st_mtime_ns, stamp)
            modified.write_bytes(b"rekaman saya")
            self.assertNotEqual(generate(root).returncode, 0)
            self.assertEqual(modified.read_bytes(), b"rekaman saya")
            self.assertEqual(index.read_bytes(), manifest)

    def test_manifest_conflict_leaves_other_files_untouched(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            index = root / INDEX
            index.parent.mkdir(parents=True)
            index.write_text("{}")
            failure = generate(root)
            self.assertNotEqual(failure.returncode, 0)
            self.assertIn("efek.json", failure.stderr)
            self.assertEqual(index.read_text(), "{}")
            self.assertEqual(list(root.rglob("*.wav")), [])


if __name__ == "__main__":
    unittest.main()
