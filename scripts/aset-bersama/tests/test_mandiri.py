"""Uji pemeriksa kemandirian proyek pada folder sementara."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import mandiri


def tulis(path: Path, isi: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(isi, encoding="utf-8")


def kode(awalan: str, n: int = 60) -> str:
    return "\n".join(f"let {awalan}_{i} = hitung({i}, {i * 3});" for i in range(n))


class Mandiri(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.akar = Path(self.tmp.name).resolve()
        self.folder = self.akar / "projects"
        self.baru = self.folder / "baru"
        self.pustaka = self.akar / "pustaka"
        self.sah = self.akar / "contoh"
        for d in (self.folder / "aset-bersama", self.baru, self.folder / "lama", self.pustaka, self.sah):
            d.mkdir(parents=True)

    def periksa(self):
        return mandiri.periksa(self.baru, self.folder, [self.pustaka], (self.sah,))

    def test_salinan_ditemukan_walau_berganti_nama(self):
        tulis(self.folder / "lama/media/dentum.wav", "bunyi lama")
        tulis(self.baru / "media/hantaman.wav", "bunyi lama")
        tulis(self.baru / "media/asli.wav", "bunyi baru")
        self.assertEqual(self.periksa()["salinan"], [{"berkas": "media/hantaman.wav", "proyek": ["lama"]}])

    def test_tautan_profil_bukan_episode(self):
        tulis(self.folder / "aset-profil/flofarana/audio/efek.wav", "suara")
        tulis(self.baru / "media/efek.wav", "suara")
        self.assertEqual(self.periksa()["salinan"], [])

    def test_arsip_dianggap_proyek_lama(self):
        tulis(self.folder / "aset-bersama/dari-project/arsip/media/panik.wav", "teriak")
        tulis(self.baru / "film/teriak.wav", "teriak")
        self.assertEqual(self.periksa()["salinan"][0]["proyek"], ["aset-bersama/dari-project/arsip"])

    def test_fon_dan_koleksi_boleh_sama(self):
        for p in ("lama", "baru"):
            tulis(self.folder / p / "media/Inter.ttf", "fon")
            tulis(self.folder / p / "media/pop.wav", "pop")
        tulis(self.folder / "aset-bersama/audio/pop.wav", "pop")
        self.assertEqual(mandiri.temuan(self.periksa()), [])

    def test_susunan_bunyi_koleksi_yang_sama_ditemukan(self):
        for i in range(10):
            for d in ("aset-bersama/audio", "lama/media", "baru/media"):
                tulis(self.folder / d / f"b{i}.wav", f"bunyi {i}")
        self.assertEqual(self.periksa()["pilihan_bunyi"][0]["jumlah"], 10)
        for i in range(12):
            tulis(self.baru / f"media/baru{i}.wav", f"lain {i}")
        self.assertEqual(self.periksa()["pilihan_bunyi"], [])

    def test_kode_mirip_ditemukan_walau_indentasi_berubah(self):
        tulis(self.folder / "lama/src/adegan.rs", kode("lama"))
        tulis(self.baru / "src/adegan.rs", "\n".join("    " + b for b in kode("lama").splitlines()))
        tulis(self.baru / "src/lain.rs", kode("baru"))
        self.assertEqual([(k["berkas"], k["asal"]) for k in self.periksa()["kode"]], [("src/adegan.rs", "lama")])

    def test_salinan_pustaka_ditemukan_dan_contoh_diizinkan(self):
        tulis(self.pustaka / "tinta.rs", kode("tinta"))
        tulis(self.baru / "src/tinta.rs", kode("tinta"))
        tulis(self.sah / "build.rs", kode("bangun"))
        for p in ("lama", "baru"):
            tulis(self.folder / p / "build.rs", kode("bangun"))
        self.assertEqual([(k["berkas"], k["asal"]) for k in self.periksa()["kode"]], [("src/tinta.rs", "pustaka")])

    def test_hasil_render_dilewati(self):
        tulis(self.folder / "lama/output/a.mp4", "video")
        tulis(self.baru / "output/a.mp4", "video")
        self.assertEqual(self.periksa()["media"], 0)

    def test_alasan_kosong_tidak_dihitung(self):
        tulis(self.baru / "mandiri.json", json.dumps({"media/a.wav": " ", "media/b.wav": "Seri lanjutan."}))
        self.assertEqual(mandiri.baca_alasan(self.baru), {"media/b.wav": "Seri lanjutan."})


if __name__ == "__main__":
    unittest.main()
