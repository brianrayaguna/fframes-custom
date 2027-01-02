"""Uji audit visual OpenCV, lembar.py, dan ukur.py pada bahan sintetis sementara."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts/aset-bersama/visual"))
import periksa


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def encode_mp4(path: Path, frames: list[np.ndarray], fps: int = 30):
    h, w = frames[0].shape[:2]
    proc = subprocess.Popen(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "bgr24",
            "-s",
            f"{w}x{h}",
            "-r",
            str(fps),
            "-i",
            "-",
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-preset",
            "ultrafast",
            str(path),
        ],
        stdin=subprocess.PIPE,
    )
    for f in frames:
        proc.stdin.write(np.ascontiguousarray(f).tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("FFmpeg gagal membuat video uji")


class AuditVisualTest(unittest.TestCase):
    def test_final_memeriksa_resolusi_dan_warna_tanpa_menolak_draf(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            video = root / "uji.mp4"
            encode_mp4(video, [np.full((160, 90, 3), 120, np.uint8)] * 8, 30)
            self.assertEqual(periksa.audit_project(root, "geoverum", video)["status"], "ok")
            p = subprocess.run([sys.executable, periksa.__file__, root, "geoverum", "--ketat",
                                "--video", video, "--final"], capture_output=True, text=True)
            self.assertEqual(p.returncode, 1, p.stdout + p.stderr)
            hasil = json.loads(p.stdout)
            self.assertIn("resolusi", hasil["masalah_ekspor"])
            self.assertIn("warna", hasil["masalah_ekspor"])

    def test_ketat_tidak_lulus_tanpa_bahan(self):
        with tempfile.TemporaryDirectory() as tmp:
            for profil in ("flofarana", "geoverum", "hypoverum", "inverium"):
                with self.subTest(profil=profil):
                    p = subprocess.run(
                        [sys.executable, periksa.__file__, tmp, profil, "--ketat"],
                        capture_output=True, text=True,
                    )
                    self.assertEqual(p.returncode, 1, p.stdout + p.stderr)
                    self.assertEqual(json.loads(p.stdout)["status"], "periksa")

    def test_video_pendek_harus_tegak_pada_30_fps(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            video = root / "uji.mp4"
            for w, h, fps, sesuai in [(90, 160, 30, True), (160, 90, 30, False), (90, 160, 24, False)]:
                encode_mp4(video, [np.full((h, w, 3), 120, np.uint8)] * 8, fps)
                for profil in ("flofarana", "geoverum"):
                    with self.subTest(profil=profil, w=w, fps=fps):
                        hasil = periksa.audit_project(root, profil, video)
                        self.assertEqual(hasil["status"], "ok" if sesuai else "periksa")
                        self.assertEqual(hasil["video"].get("format_sesuai"), sesuai)

    def test_ekspor_bernomor_mendahului_pratinjau_dan_bisa_dipilih(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "output"
            folder.mkdir()
            lama = folder / f"{root.name}-v99.mp4"
            akhir = folder / f"{root.name}-v100.mp4"
            for berkas, fps in ((lama, 30), (akhir, 24), (root / "out.mp4", 30)):
                encode_mp4(berkas, [np.full((160, 90, 3), 120, np.uint8)] * 8, fps)
            hasil = periksa.audit_project(root, "flofarana")
            self.assertEqual(Path(hasil["video"]["berkas"]), akhir.resolve())
            self.assertEqual(hasil["status"], "periksa")
            self.assertEqual(periksa.audit_project(root, "flofarana", lama)["status"], "ok")

    def test_caption_tegak_mengukur_fon_dan_seruan(self):
        import shutil

        fon = ROOT / "projects/aset-bersama/fonts/Montserrat-Black.ttf"
        with tempfile.TemporaryDirectory() as tmp:
            media = Path(tmp)
            cues = [
                {"start": 0, "words": [{"text": "pintu"}, {"text": "terkunci"}]},
                {"start": 1, "words": [{"text": "memperlihatkan"}, {"text": "perbandingan"}]},
                {"start": 2, "words": [{"text": "memperlihatkan", "metadata": {"besar": True}}]},
            ]
            (media / "caption.json").write_text(json.dumps({"cues": cues}))
            self.assertEqual(periksa.caption_tegak_hypoverum(media)[0]["masalah"], "fon_tidak_ada")
            if not fon.is_file():
                self.skipTest("Koleksi fon lokal belum dipasang")
            shutil.copyfile(fon, media / fon.name)
            hasil = periksa.caption_tegak_hypoverum(media)
            self.assertEqual([item["awal"] for item in hasil], [1, 2])
            self.assertTrue(all(item["px"] > 860 for item in hasil))

    def test_hypoverum_memerlukan_bahan_dan_memeriksa_kedua_format(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertEqual(periksa.audit_project(root, "hypoverum")["status"], "periksa")
            video = root / "uji.mp4"
            for w, h, fps, sesuai in [
                (90, 160, 60, True),
                (160, 90, 60, True),
                (90, 160, 30, False),
                (90, 90, 60, False),
            ]:
                with self.subTest(w=w, h=h, fps=fps):
                    encode_mp4(video, [np.full((h, w, 3), 120, np.uint8)] * 8, fps)
                    laporan = periksa.audit_project(root, "hypoverum", video=video)
                    self.assertEqual(laporan["video"]["format_sesuai"], sesuai)
                    self.assertEqual(laporan["status"], "ok" if sesuai else "periksa")

    def test_inverium_memisahkan_tokoh_dari_label_dan_memeriksa_format(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            film = root / "film"
            film.mkdir()
            lapisan = np.zeros((90, 160, 4), np.uint8)
            lapisan[10:30, 10:30] = lapisan[10:30, 90:110] = 255
            cv2.imwrite(str(film / "judul.png"), lapisan)
            self.assertIn("peringatan", periksa.audit_project(root, "inverium"))
            vid = root / "uji.mp4"
            frames = [np.full((90, 160, 3), 120, np.uint8)] * 8
            encode_mp4(vid, frames, fps=24)
            self.assertEqual(periksa.audit_project(root, "inverium", video=vid)["status"], "ok")
            encode_mp4(vid, frames, fps=30)
            hasil = periksa.audit_project(root, "inverium", video=vid)
            self.assertEqual(hasil["status"], "periksa")
            self.assertFalse(hasil["video"]["format_sesuai"])
            cv2.imwrite(str(film / "tokoh_satu.png"), lapisan)
            hasil = periksa.audit_project(root, "inverium")
            self.assertEqual(hasil["status"], "periksa")
            self.assertEqual([g["berkas"] for g in hasil["gambar"]], ["tokoh_satu.png"])

    def test_png_mendeteksi_komponen_terpisah_dan_meloloskan_tokoh_utuh(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            bersih = np.zeros((300, 200, 4), np.uint8)
            cv2.circle(bersih, (100, 140), 50, (255, 255, 255, 255), -1)
            cv2.circle(bersih, (100, 140), 50, (20, 16, 14, 255), 5)
            f_bersih = p / "bersih.png"
            cv2.imwrite(str(f_bersih), bersih)

            res_ok = periksa.audit_png(f_bersih)
            self.assertEqual(res_ok["masalah"], [])
            self.assertEqual(res_ok["komponen_utama"], 1)

            terpisah = bersih.copy()
            cv2.circle(terpisah, (175, 260), 14, (255, 255, 255, 255), -1)
            f_pisah = p / "pisah.png"
            cv2.imwrite(str(f_pisah), terpisah)

            res_bad = periksa.audit_png(f_pisah)
            self.assertTrue(any(m.startswith("komponen_terpisah:") for m in res_bad["masalah"]))

    def test_video_mendeteksi_flicker_zona_aman_dan_peta_beda(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p / "film").mkdir()
            base_frames = []
            for i in range(45):
                img = np.full((640, 360, 3), (40, 60, 80), np.uint8)
                cv2.circle(img, (180, 120 + i * 3), 26, (200, 180, 120), -1)
                base_frames.append(img)

            v_ok = p / "v01.mp4"
            encode_mp4(v_ok, base_frames, fps=30)
            lap_ok = periksa.audit_project(p, "flofarana", video=v_ok)
            self.assertEqual(lap_ok["status"], "ok")
            self.assertEqual(lap_ok["video"]["flicker"], [])

            cacat = [f.copy() for f in base_frames]
            cacat[12][:] = 240
            for i in range(15, 35):
                cv2.putText(cacat[i], "TERTUTUP TOMBOL", (30, 590), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 3)
            v_bad = p / "v02.mp4"
            encode_mp4(v_bad, cacat, fps=30)

            lap_bad = periksa.audit_project(p, "flofarana", video=v_bad, banding=v_ok)
            self.assertEqual(lap_bad["status"], "periksa")
            self.assertIn(12, lap_bad["video"]["flicker"])
            self.assertTrue(any(z["zona"] == "bawah_9x16" for z in lap_bad["video"]["peringatan_zona_aman"]))
            self.assertGreater(lap_bad["video"]["banding"]["jumlah_frame_berubah"], 15)
            self.assertTrue(Path(lap_bad["video"]["banding"]["peta_beda"]).is_file())

    def test_ukur_menerima_1440x2560_dan_lembar_jaga_rasio_16x9(self):
        ukur = load_module("geoverum_ukur", ROOT / ".agents/skills/geoverum/scripts/ukur.py")
        lembar = load_module("geoverum_lembar", ROOT / ".agents/skills/geoverum/scripts/lembar.py")
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            tegak = [np.full((2560, 1440, 3), (30 + i * 20, 80, 120), np.uint8) for i in range(6)]
            f_tegak = p / "ekspor_9x16.mp4"
            encode_mp4(f_tegak, tegak, fps=30)
            self.assertEqual(ukur.probe(str(f_tegak)), 6)

            datar = [np.full((360, 640, 3), (50, 90 + i * 20, 60), np.uint8) for i in range(6)]
            f_datar = p / "datar_16x9.mp4"
            encode_mp4(f_datar, datar, fps=30)
            out_jpg = p / "sheet.jpg"
            lembar.main(str(f_datar), str(out_jpg), 1, 5, 1, 4)
            sheet = cv2.imread(str(out_jpg))
            self.assertIsNotNone(sheet)
            # 4 kolom x (320 + 4) = 1296 lebar, 1 baris x (180 + 4) = 184 tinggi
            self.assertEqual(sheet.shape[:2], (184, 1296))


if __name__ == "__main__":
    unittest.main()
