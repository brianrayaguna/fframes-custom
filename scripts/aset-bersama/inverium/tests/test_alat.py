"""Uji aset episode dan pengukuran tanpa video sumber atau proyek produksi."""
import csv
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import cv2
import numpy as np

KUAS = Path(__file__).resolve().parents[1] / "kuas"
sys.path.insert(0, str(KUAS))
import derau
import kuas
import latar
import lukis_tokoh
import serat
import tinta
import ukur_acuan
import ukur_fokus


def umpan_bola(folder, nama="bola", n=300, matahari=(.7, .5, .5), lubang=False):
    """Umpan buatan: kepala bola berkulit di atas badan bola berkain. Normal memakai kaidah Cycles."""
    y, x = np.mgrid[:n, :n].astype(np.float32)
    no, N, Z = np.zeros((n, n)), np.zeros((n, n, 3)), np.ones((n, n))
    for i, cx, cy, r, d in ((7, 150, 250, 110, .5), (1, 150, 100, 70, .45)):
        u, v = (x - cx) / r, (cy - y) / r
        m = u * u + v * v < 1
        z = np.sqrt(np.clip(1 - u * u - v * v, 0, 1))
        no[m], N[m] = i, np.stack([u, v, -z], 2)[m]
        Z[m] = (d - z * .02)[m]
    sun = np.array(matahari) / np.linalg.norm(matahari)
    L = np.clip(N * [1, 1, -1] @ sun, 0, 1)
    a = (no > 0).astype(float)
    def tulis(jenis, c):
        q = np.dstack([c * a[..., None], a])
        cv2.imwrite(str(Path(folder) / f"{nama}_{jenis}.png"), (q[..., [2, 1, 0, 3]] * 65535).astype(np.uint16))
    for jenis, c in (("id", no / 20), ("cahaya", L), ("jarak", Z)):
        tulis(jenis, np.repeat(c[..., None], 3, 2))
    tulis("normal", N * .5 + .5)
    (Path(folder) / f"{nama}.json").write_text(json.dumps(dict(ukuran=[n, n], u=170, matahari=sun.tolist(), garis={}, sendi2d={})))


class Alat(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.enterContext(patch.object(kuas, "OUT", tmp.name))

    def test_tangga_turun_dan_tetap_berwarna(self):
        # Kulit harus tetap jenuh. Kain dingin boleh turun karena ditarik ke rona teduh hangat.
        for warna, sisa in (("#d98a52", .95), ("#2f7d78", .7), ("#3b3f6b", .7)):
            lab = np.array([serat._oklab(c) for c in serat.tangga(warna, "#4a1238", "#ffd089")])
            self.assertTrue(np.all(np.diff(lab[:, 0]) < -.03), lab[:, 0])
            jenuh = np.hypot(lab[:, 1], lab[:, 2])
            self.assertGreater(jenuh[2], jenuh[1] * sisa)
        np.testing.assert_allclose(serat._srgb(serat._oklab("#d8874c")) * 255, (216, 135, 76), atol=.6)

    def test_butir_hanya_memotong_tepi(self):
        m = np.zeros((200, 300), np.float32)
        m[40:160, 50:250] = 1
        t = serat.tepi(m, 2, .5)
        self.assertTrue(np.all(t[55:145, 65:235] == 1))
        self.assertTrue(np.all(t[:20] == 0))
        batas = t[30:50, 70:230]
        self.assertGreater((batas > .5).sum(0).std(), .5)
        self.assertTrue(np.array_equal(t, serat.tepi(m, 2, .5)))

    def test_penyederhanaan_menjaga_luas_dan_membulatkan_bercak(self):
        m = np.zeros((300, 300), np.uint8)
        cv2.circle(m, (150, 150), 90, 1, -1)
        o = serat.sederhana(m.astype(np.float32), 4, 50)
        self.assertAlmostEqual(o.sum() / m.sum(), 1, delta=.06)
        kecil = np.zeros((80, 80), np.float32)
        kecil[30:46, 30:46] = 1
        o = serat.sederhana(kecil, 4, 50)
        # Kurva lewat keempat pojok dan menggembung di tengah sisi, jadi bukan kotak lagi.
        self.assertGreater(o[28, 38], .5)
        self.assertEqual(o[38, 38], 1)

    def test_sisi_menghadap_matahari_lebih_terang(self):
        for x in (.7, -.7):
            umpan_bola(self.folder, matahari=(x, .3, .5))
            k, _ = lukis_tokoh.lukis(self.folder, "bola", wajah=False)
            g = k.a[..., :3].mean(2)
            kiri, kanan = g[85:115, 95:115].mean(), g[85:115, 185:205].mean()
            self.assertGreater((kanan - kiri) * x, .05)

    def test_bidang_kulit_rata_dengan_sedikit_nada(self):
        umpan_bola(self.folder)
        k, _ = lukis_tokoh.lukis(self.folder, "bola", lukis_tokoh.Cat(rona=0), wajah=False)
        p = np.round(k.a[45:155, 95:205, :3] * 255).astype(int).reshape(-1, 3)
        _, n = np.unique(p, axis=0, return_counts=True)
        self.assertGreater(np.sort(n)[-4:].sum() / len(p), .8)

    def test_potong_hanya_memindahkan_kanvas(self):
        umpan_bola(self.folder)
        utuh, _ = lukis_tokoh.lukis(self.folder, "bola", wajah=False)
        k, _ = lukis_tokoh.lukis(self.folder, "bola", wajah=False, potong=True)
        x, y = k.asal
        h, w = k.a.shape[:2]
        self.assertLess(w, utuh.w)
        self.assertLess(np.abs(utuh.a[y:y + h, x:x + w, 3] - k.a[..., 3]).mean(), .01)

    def test_ganti_wajah_menahan_badan(self):
        a, b = np.zeros((200, 200, 4), np.float32), np.ones((200, 200, 4), np.float32)
        d = dict(u=60, garis=dict(mataL=[[90, 60], [110, 60], [100, 66]], tampakL=True, mataR=[[40, 60], [50, 60], [45, 64]], tampakR=False))
        o = lukis_tokoh.ganti_wajah(a, b, [d, d])
        self.assertGreater(o[62, 100, 0], .95)
        self.assertEqual(o[62, 45, 0], 0)
        self.assertEqual(o[90:].max(), 0)

    def test_lukisan_berulang_sama(self):
        umpan_bola(self.folder)
        for gaya in ("gouache", "tinta"):
            c = lukis_tokoh.Cat(gaya=gaya, basuh={"atasan": "#d8504a"} if gaya == "tinta" else {})
            a, b = (lukis_tokoh.lukis(self.folder, "bola", c, wajah=False)[0].a for _ in range(2))
            self.assertTrue(np.array_equal(a, b))

    def test_tinta_memberi_garis_kertas_dan_hitam(self):
        umpan_bola(self.folder)
        k, _ = lukis_tokoh.lukis(self.folder, "bola", lukis_tokoh.Cat(gaya="tinta"), wajah=False)
        g, a = k.a[..., :3].mean(2), k.a[..., 3] > .9
        self.assertGreater((g[a] > .9).mean(), .3)
        self.assertGreater((g[a] < .15).mean(), .05)
        tepi = np.array([g[int(100 - 70 * math.sin(t)) - 4:int(100 - 70 * math.sin(t)) + 5, int(150 + 70 * math.cos(t)) - 4:int(150 + 70 * math.cos(t)) + 5].min() for t in np.linspace(.2, 2.9, 24)])
        self.assertGreater((tepi < .3).mean(), .8)

    def test_penipisan_dan_penelusuran_garis(self):
        m = np.zeros((60, 120), np.uint8)
        cv2.line(m, (10, 30), (100, 30), 1, 5)
        t = tinta.tulang(m)
        self.assertEqual(t[:, 20:90].sum(0).max(), 1)
        jalur = tinta.telusur(t, 10)
        self.assertEqual(len(jalur), 1)
        siku = np.array([(x, 0) for x in range(40)] + [(39, y) for y in range(1, 40)], float)
        self.assertEqual(len(tinta.pecah(siku, 2)), 2)

    def test_kamera_latar_sama_dengan_blender(self):
        K = latar.Kamera((1, 3, 0), 60, 40, 11)
        b = K.bidikan("a", None, (4, 0, -2))
        # Rumus sensor di manusia.py: lensa = 36 × jarak × skala / lebar.
        lensa = 36 * b["jarak"] * b["skala"] / b["ukuran"][0]
        tuju, e = np.array(b["tuju"]), math.radians(b["dongak"])
        pos = tuju + np.array([0, math.sin(e), math.cos(e)]) * b["jarak"]
        d = np.array([1., 5, 2]) - pos
        depan = np.array([0, -math.sin(e), -math.cos(e)])
        atas = np.array([0, math.cos(e), -math.sin(e)])
        f = lensa / 36 * b["ukuran"][0] / (d @ depan)
        harap = np.array([b["ukuran"][0] / 2 + d[0] * f, b["ukuran"][1] / 2 - d @ atas * f]) / kuas.S
        np.testing.assert_allclose(K.titik([5, 5, 0])[0], harap, atol=1e-6)
        self.assertAlmostEqual(K.titik([0, K.pos[1], -1e6])[0, 1], K.cakrawala, delta=.1)

    def test_latar_bayangan_kabut_dan_pembingkai(self):
        K = latar.Kamera(skala=12, jarak=60, dongak=15, ukuran=(480, 270))
        L = latar.Latar(K, (.8, .5, .2), udara="#ffffff", kabut=(40, 100))
        dekat, jauh = L.nada("#803020", (0, 0, 1), 30)[0], L.nada("#803020", (0, 0, 1), 100)[0]
        self.assertGreater(np.mean(jauh), np.mean(dekat))
        L.bayangan([(-1, 0), (1, 0)], 10)
        x = np.nonzero(L.k.a[..., 3] > .3)[1].mean() / kuas.S
        self.assertLess(x, K.titik([0, latar.LANTAI, 0])[0, 0])
        D = latar.Latar(K, (.8, .5, .2))
        D.depan(lambda F: F.balok((0, 0, 0), (8, 8, 8), "#ffffff"), "#000000")
        isi = D.k.a[..., 3] > .95
        self.assertGreater(isi.sum(), 2000)
        self.assertEqual(D.k.a[..., :3][isi].max(), 0)

    def test_tepi_png_blender_tidak_dibagi_alfa_dua_kali(self):
        (self.folder / "satu.json").write_text('{"ukuran":[2,1]}')
        a = np.array([[[32768, 32768, 49152, 32768], [0, 0, 0, 0]]], np.uint16)
        for jenis in ("id", "normal", "cahaya", "jarak"):
            cv2.imwrite(str(self.folder / f"satu_{jenis}.png"), a)
        _, normal, cahaya, _, _ = lukis_tokoh.muat(self.folder, "satu")
        self.assertAlmostEqual(normal[0, 0, 0], .5, places=4)
        self.assertAlmostEqual(cahaya[0, 0], .75, places=4)
        cv2.imwrite(str(self.folder / "satu_normal.png"), a.astype(np.uint8))
        with self.assertRaisesRegex(ValueError, "normal.png"):
            lukis_tokoh.muat(self.folder, "satu")

    def test_kotak_fokus(self):
        y = np.full((432, 768), 120, np.float32)
        self.assertEqual(ukur_fokus.ukur(y, 0, 0, 30, 20), [120, 0, 0])
        y[:, 1::2] = 0
        self.assertGreater(ukur_fokus.ukur(y, 0, 0, 30, 20)[2], 0)
        with self.assertRaises(ValueError):
            ukur_fokus.ukur(y, 370, 0, 30, 20)

    def test_pijar_transparan_tidak_berubah_hijau(self):
        k = kuas.Kanvas(3, 3)
        k.a[0, 0] = (0.26, 0.125, 0.05, 0.25)
        k.simpan("pijar")
        hasil = cv2.imread(str(self.folder / "pijar.png"), cv2.IMREAD_UNCHANGED)
        self.assertEqual(hasil[0, 0].tolist(), [51, 128, 255, 64])
        self.assertEqual(hasil[0, 1].tolist(), [0, 0, 0, 0])

    def test_tekstur_tetap_per_episode(self):
        a = derau.tekstur(7)
        self.assertEqual(a.shape, (1024, 1024, 3))
        self.assertTrue(np.array_equal(a, derau.tekstur(7)))
        self.assertFalse(np.array_equal(a, derau.tekstur(8)))

    def test_kertas_putih_krem_dihitung_sekali(self):
        warna = np.full((12, 16, 3), [20, 10, 250], np.uint8)
        gambar = cv2.cvtColor(warna, cv2.COLOR_HSV2BGR)
        self.assertEqual(ukur_acuan.warna(gambar)[2], 1)

    def test_gerak_pada_dua_resolusi_dan_bidang_kosong(self):
        for w in (320, 640):
            h = w * 9 // 16
            f = np.random.default_rng(22).integers(0, 256, (h, w, 3), dtype=np.uint8)
            frames = [np.roll(f, i * w // 160, axis=1) for i in range(4)] + [f * 0] * 8
            tujuan = self.folder / "ukur.csv"
            with patch.object(ukur_acuan, "bingkai", return_value=frames):
                ukur_acuan.main("uji", tujuan, w=w, h=h)
            with tujuan.open() as stream:
                rows = list(csv.DictReader(stream))
            self.assertAlmostEqual(float(rows[0]["geser_x_px_s"]), 96, delta=1.)
            self.assertEqual(rows[-1]["pasangan_terlacak"], "0")

    def test_folder_kosong_tidak_lulus(self):
        result = subprocess.run([sys.executable, KUAS / "periksa_tokoh.py", self.folder],
                                text=True, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Tidak ada tokoh", result.stderr)

    def test_label_dan_judul(self):
        if not Path(kuas.FOLDER_FON, kuas.FON["judul"]).is_file():
            self.skipTest("Koleksi fon produksi belum dipasang")
        kuas.benih(7)
        _, w = kuas.huruf("BALI", "judul", 48, 0, 0)
        _, spasi = kuas.huruf("BALI", "judul", 48, 0, 0, jarak=4)
        self.assertAlmostEqual(spasi - w, 12)
        kuas.label("nama", "Bali", "#931f3c")
        im = cv2.imread(str(self.folder / "nama.png"), cv2.IMREAD_UNCHANGED)
        self.assertGreater(np.count_nonzero((im[:, :, 1] > 200) & (im[:, :, 3] > 200)), 100)
        with self.assertRaisesRegex(ValueError, "di luar kanvas"):
            kuas.judul("bab", [("Bali", 95, 82)], 58, 100, "#ffffff", "#000000")
        self.assertFalse((self.folder / "bab.png").exists())
        kuas.judul("bab", [("Bali", 95, 100)], 380, 148, "#ffffff", "#000000")
        self.assertTrue((self.folder / "bab.png").is_file())
