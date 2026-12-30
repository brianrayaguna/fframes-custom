"""Buat efek dan suasana stereo dari osilator dan derau, tanpa rekaman pihak lain."""

import argparse
import hashlib
import io
import json
import math
import os
import tempfile
import wave
from pathlib import Path

import numpy as np

RATE = 48000
PACK = "licenses/packs/efek.json"
LOOP = 18
CROSSFADE = 2


def time(seconds):
    return np.arange(round(seconds * RATE)) / RATE


def bell(t, center, width):
    return np.exp(-(((t - center) / width) ** 2))


def oscillator(t, hz):
    """Gunakan integral frekuensi untuk nada yang berubah sepanjang gerakan."""
    phase = t * hz if np.isscalar(hz) else np.cumsum(hz) / RATE
    return np.sin(math.tau * phase)


class Clip:
    def __init__(self, name, usage, tags, seconds=None):
        self.loop = seconds is None
        self.kind = "ambience" if self.loop else "sfx"
        self.name = name
        self.usage = usage
        self.tags = tags.split()
        # Setiap bunyi punya benih tetap, meski urutan pembuatan berubah.
        self.rng = np.random.default_rng(int.from_bytes(name.encode(), "little"))
        self.t = time(LOOP + CROSSFADE if self.loop else seconds)
        self.mix = np.zeros((len(self.t), 2))

    def noise(self, low, high, t=None):
        """Derau berpita dengan tepi landai untuk menghindari denging panjang."""
        n = len(self.t if t is None else t)
        freqs = np.fft.rfftfreq(n, 1 / RATE)
        spectrum = np.fft.rfft(self.rng.standard_normal(n))
        spectrum /= np.sqrt(1 + (freqs / high) ** 6)
        spectrum /= np.sqrt(1 + (low / np.maximum(freqs, 1)) ** 6)
        spectrum[0] = 0
        result = np.fft.irfft(spectrum, n)
        return result / result.std()

    def add(self, samples, pan=0, at=0):
        start = round(at * RATE)
        target = self.mix[start : start + len(samples)]
        target[:, 0] += samples[: len(target)] * np.sqrt(1 - pan)
        target[:, 1] += samples[: len(target)] * np.sqrt(1 + pan)

    def hit(self, at, hz, decay, volume=1, pan=0, grit=0.3):
        """Impuls permukaan diikuti tiga resonansi tak harmonis."""
        t = time(6 * decay)
        ring = (
            oscillator(t, hz)
            + 0.42 * oscillator(t, hz * 1.78)
            + 0.2 * oscillator(t, hz * 2.86)
        )
        click = self.noise(350, 8800, t) * np.exp(-t / min(0.009, decay))
        ramp = np.minimum(t * 1800, 1)
        self.add(volume * ramp * (ring * np.exp(-t / decay) + grit * click), pan, at)

    def air(self, low, high, volume, envelope=1):
        """Gabungkan dasar tengah dan dua sisi lebar agar tetap jelas saat dijumlahkan."""
        self.add(volume * envelope * self.noise(low, high))
        for side in (-1, 1):
            self.add(0.75 * volume * envelope * self.noise(low, high), side)

    def pcm(self):
        if self.loop:
            # Awal keluaran tersambung ke sampel tepat sesudah akhir putaran.
            n = CROSSFADE * RATE
            angle = np.linspace(0, math.pi / 2, n)[:, None]
            data = self.mix[:-n].copy()
            data[:n] = self.mix[-n:] * np.cos(angle) + data[:n] * np.sin(angle)
            scale = min(0.05 / data.std(), 0.7 / np.abs(data).max())
        else:
            data = self.mix.copy()
            # Refleksi ruangan pendek memberi kedalaman tanpa mengaburkan kontak.
            for delay, side, level in [(529, 0, 0.10), (803, 1, 0.09), (1361, 0, 0.05)]:
                data[delay:, side] += self.mix[:-delay, 1 - side] * level
            data[:48] *= np.linspace(0, 1, 48)[:, None]
            data[-960:] *= np.linspace(1, 0, 960)[:, None]
            scale = 0.71 / np.abs(data).max()
        return np.rint(data * scale * 32767).astype("<i2")

    def encode(self):
        pcm = self.pcm()
        stream = io.BytesIO()
        with wave.open(stream, "wb") as audio:
            audio.setparams((2, 2, RATE, 0, "NONE", "not compressed"))
            audio.writeframes(pcm.tobytes())
        payload = stream.getvalue()
        info = {
            "id": f"{self.kind}-baru-{self.name}",
            "kind": self.kind,
            "usage": self.usage,
            "tags": self.tags,
            "license": "Orisinal",
            "source": "Sintesis lokal dari osilator dan derau tanpa sampel pihak ketiga",
            "generator": "audio/efek.py",
            "loop": self.loop,
            "sha256": hashlib.sha256(payload).hexdigest(),
        }
        if not self.loop:
            # Pusat jendela 10 ms terkuat, dengan ketelitian satu sampel.
            power = np.square(pcm.astype(float)).sum(axis=1)
            total = np.concatenate(([0], np.cumsum(power)))
            n = RATE // 100
            peak = int(np.argmax(total[n:] - total[:-n])) + n // 2
            info["accent"] = round(peak / RATE, 6)
        return f"audio/{self.kind}/baru-{self.name}.wav", payload, info


def gestures():
    c = Clip(
        "pegas",
        "Pantulan lentur setelah benda terlepas",
        "kartun pantul boing pegas",
        0.84,
    )
    t = c.t
    wobble = np.exp(-4 * t) * oscillator(t, 8 + 5 * t)
    c.add(oscillator(t, 380 + 245 * wobble) * np.exp(-5.5 * t))
    c.hit(0.006, 205, 0.035, 0.8)
    yield c

    c = Clip(
        "ciut", "Benda mengecil sambil mencicit", "kartun ciut karet mencicit", 0.36
    )
    t = c.t
    c.add(
        (oscillator(t, 650 + 1470 * bell(t, 0.18, 0.085)) + 0.12 * c.noise(2200, 4400))
        * bell(t, 0.15, 0.075)
        * (1 + 0.3 * oscillator(t, 32))
    )
    yield c

    c = Clip(
        "melorot",
        "Peluit turun saat ekspresi berubah kecewa",
        "komedi gagal kecewa peluit",
        0.82,
    )
    t = c.t
    c.add(
        (
            oscillator(t, 1280 * np.exp(-2.9 * t) + 12 * oscillator(t, 9))
            + 0.1 * c.noise(350, 1600)
        )
        * bell(t, 0.33, 0.245)
    )
    c.hit(0.66, 111, 0.023, 1.35)
    yield c

    c = Clip(
        "kedip",
        "Kedipan mata cepat saat tokoh terkejut",
        "komedi wajah kedip reaksi",
        0.23,
    )
    t = c.t
    c.add(oscillator(t, 820 + 780 * bell(t, 0.054, 0.025)) * bell(t, 0.055, 0.024))
    c.hit(0.107, 915, 0.009, 0.74)
    yield c

    c = Clip(
        "sabet",
        "Desir tipis melintas dari kiri ke kanan",
        "transisi sabet lintasan cepat",
        0.40,
    )
    t = c.t
    c.add(
        (c.noise(850, 5000) + c.noise(120, 410) * 1.4) * bell(t, 0.162, 0.053),
        0.92 * np.tanh((t - 0.16) * 12),
    )
    c.add(oscillator(t, 1200 * np.exp(-6 * t)) * bell(t, 0.163, 0.063))
    yield c

    c = Clip(
        "balik",
        "Pita bergulung mundur lalu berhenti",
        "transisi kilas-balik putar mundur",
        0.71,
    )
    t = c.t
    motor = 78 + 92 * np.sin(np.pi * t / 0.71)
    c.add(
        bell(t, 0.34, 0.22)
        * (
            oscillator(t, motor * 9.6)
            + c.noise(540, 3400) * (1 + 0.7 * oscillator(t, motor * 0.24))
        )
    )
    c.hit(0.59, 370, 0.022, 2.9, grit=0.7)
    yield c

    c = Clip(
        "kotak", "Kotak kardus jatuh pada lantai", "benturan kotak kardus jatuh", 0.53
    )
    c.hit(0.035, 90, 0.071, 1.15, grit=0.6)
    c.hit(0.042, 184, 0.035, 0.68, 0.2, grit=0.8)
    c.hit(0.143, 133, 0.03, 0.5, -0.2)
    c.add(0.25 * c.noise(300, 1500) * bell(c.t, 0.093, 0.078))
    yield c

    c = Clip(
        "cangkir",
        "Cangkir keramik menyentuh tatakan",
        "benturan keramik cangkir meja",
        0.79,
    )
    c.hit(0.019, 980, 0.098, 1.05, -0.24)
    c.hit(0.021, 2407, 0.127, 0.56, 0.17, 0.08)
    c.hit(0.071, 1510, 0.076, 0.34, 0.26, 0.08)
    yield c

    for name, surface, grit in [
        ("kerikil", "kerikil", 0.45),
        ("ubin", "ubin keras", 0.04),
    ]:
        c = Clip(
            f"tapak-{name}",
            f"Satu langkah sepatu di atas {surface}",
            f"gerak langkah tapak {name}",
            0.47,
        )
        c.hit(0.028, 87, 0.047, 1.12, -0.09, 0.31)
        c.hit(0.137, 126, 0.037, 0.68, 0.17, 0.47)
        for moment in np.sort(c.rng.uniform(0.025, 0.218, 40)):
            c.hit(
                moment,
                c.rng.uniform(700, 4100),
                0.003,
                c.rng.uniform(0.2, 1) * grit,
                c.rng.uniform(-0.55, 0.55),
                1.1,
            )
        c.add(c.noise(1100, 2800) * bell(c.t, 0.21, 0.044) * 0.12, 0.16)
        yield c

    c = Clip(
        "jaket",
        "Kain jaket bergesek saat bahu berputar",
        "gerak kain pakaian gesek jaket",
        0.62,
    )
    t = c.t
    c.add(
        (c.noise(220, 1150) + 0.55 * c.noise(2700, 5700))
        * (bell(t, 0.19, 0.11) + 0.52 * bell(t, 0.41, 0.08))
        * (0.95 + 0.22 * oscillator(t, 46 + 30 * t)),
        0.45 * np.tanh((t - 0.28) * 9),
    )
    yield c

    c = Clip(
        "goyang",
        "Goyangan lentur saat kepala atau mata berguncang",
        "kartun goyang geleng mata lucu",
        0.44,
    )
    t = c.t
    pitch = 430 + 180 * oscillator(t, 15.5) * np.exp(-3.4 * t)
    c.add(
        (oscillator(t, pitch) + 0.22 * oscillator(t, 2 * pitch))
        * bell(t, 0.17, 0.11)
    )
    c.hit(0.032, 310, 0.024, 0.45, grit=0.18)
    yield c

    c = Clip(
        "tanda-tanya",
        "Nada naik singkat saat muncul pertanyaan atau bingung",
        "komedi tanya bingung naik reaksi",
        0.34,
    )
    t = c.t
    sweep = 460 + 490 * (1 / (1 + np.exp(-26 * (t - 0.13))))
    c.add(
        (oscillator(t, sweep) + 0.24 * oscillator(t, 2 * sweep))
        * bell(t, 0.145, 0.072)
    )
    yield c

    c = Clip(
        "geser-kartu",
        "Kartu informasi bergeser masuk dengan cepat",
        "transisi kartu geser kertas cepat",
        0.38,
    )
    t = c.t
    c.add(
        (c.noise(950, 4800) + 0.6 * c.noise(240, 750)) * bell(t, 0.12, 0.048),
        0.65 * np.tanh((t - 0.12) * 14),
    )
    c.hit(0.185, 520, 0.014, 0.72, 0.15, grit=0.95)
    yield c

    c = Clip(
        "ketuk-kayu",
        "Ketukan kayu ringan pada pintu atau meja",
        "benturan foley kayu ketuk pintu meja",
        0.44,
    )
    c.hit(0.024, 245, 0.038, 1.15, -0.08, grit=0.55)
    c.hit(0.026, 610, 0.024, 0.62, 0.08, grit=0.45)
    c.hit(0.178, 260, 0.034, 0.85, 0.06, grit=0.5)
    c.hit(0.180, 640, 0.021, 0.48, -0.06, grit=0.4)
    yield c

    c = Clip(
        "lempar",
        "Ayunan cepat benda melesat di udara",
        "gerak lempar ayun cepat udara",
        0.36,
    )
    t = c.t
    c.add(
        (c.noise(340, 2600) + 0.7 * oscillator(t, 760 * np.exp(-5.2 * t)))
        * bell(t, 0.145, 0.052),
        0.68 * np.tanh((t - 0.145) * 15),
    )
    yield c

    c = Clip(
        "tarik-kursi",
        "Kursi kayu bergeser singkat di atas lantai",
        "gerak foley kursi geser lantai kayu",
        0.56,
    )
    t = c.t
    grind = oscillator(t, 168 + 26 * oscillator(t, 11)) + 0.45 * oscillator(
        t, 342 + 40 * oscillator(t, 14)
    )
    c.add(
        (0.75 * grind + c.noise(280, 1900) * (1 + 0.35 * oscillator(t, 38)))
        * bell(t, 0.24, 0.135)
    )
    c.hit(0.042, 145, 0.035, 0.75, grit=0.8)
    c.hit(0.42, 165, 0.03, 0.6, grit=0.7)
    yield c


def objects():
    c = Clip(
        "kunci",
        "Anak kunci beradu saat diangkat",
        "foley logam kunci gemerincing",
        0.76,
    )
    for at in [0.028, 0.058, 0.073, 0.092, 0.21, 0.247, 0.29]:
        c.hit(
            at,
            c.rng.uniform(1950, 4700),
            0.066,
            c.rng.uniform(0.35, 1),
            c.rng.uniform(-0.5, 0.5),
        )
    yield c

    c = Clip(
        "ritsleting",
        "Ritsleting tas ditarik hingga mentok",
        "foley ritsleting tas koper",
        0.59,
    )
    t = c.t
    teeth = np.maximum(0, oscillator(t, 56 + 36 * bell(t, 0.235, 0.13))) ** 2
    c.add((0.25 + teeth) * c.noise(700, 4000) * bell(t, 0.225, 0.135))
    c.hit(0.415, 1210, 0.014, 1.45)
    yield c

    c = Clip(
        "selot",
        "Selot pintu digeser hingga terkunci",
        "foley pintu kunci selot logam",
        0.53,
    )
    c.hit(0.046, 754, 0.024, 0.65, -0.12)
    c.add(0.45 * c.noise(780, 4800) * bell(c.t, 0.173, 0.062))
    c.hit(0.245, 502, 0.048, 1.4, 0.16, 0.63)
    c.hit(0.266, 148, 0.043, 0.85)
    yield c

    c = Clip(
        "rana", "Rana kamera menutup lalu kembali", "foley foto kamera jepret", 0.32
    )
    for moment, hz, strength in [
        (0.031, 680, 1.0),
        (0.044, 534, 0.7),
        (0.14, 951, 0.5),
    ]:
        c.hit(moment, hz, 0.014, strength, grit=1.2)
    c.add(0.24 * c.noise(1700, 7100) * bell(c.t, 0.086, 0.05))
    yield c

    c = Clip(
        "sayap",
        "Sepasang kepakan sayap burung kecil",
        "hewan burung terbang sayap kepak",
        0.55,
    )
    for moment, pan in [(0.108, -0.46), (0.259, 0.32)]:
        c.add(c.noise(100, 390) * bell(c.t, moment, 0.035), pan)
        c.add(0.58 * c.noise(2300, 5300) * bell(c.t, moment + 0.025, 0.044), pan)
    yield c

    c = Clip(
        "lebah",
        "Dengung lebah mendekat lalu menjauh",
        "hewan serangga terbang lebah",
        1.53,
    )
    t = c.t
    hz = 197 - 28 * np.tanh((t - 0.78) * 9) + 6 * oscillator(t, 13)
    buzz = sum(oscillator(t, n * hz) / n for n in range(1, 8))
    c.add(
        (buzz + 0.14 * c.noise(280, 1500)) * bell(t, 0.74, 0.39),
        0.86 * np.tanh((t - 0.74) * 5),
    )
    yield c

    c = Clip(
        "ranting",
        "Ranting kering patah dan berderak",
        "alam ranting patah kayu hutan",
        0.41,
    )
    c.add(c.noise(850, 5700) * bell(c.t, 0.068, 0.022) * 0.24)
    for moment, amp in [(0.076, 1.3), (0.102, 0.74), (0.124, 0.31), (0.181, 0.18)]:
        c.hit(
            moment,
            c.rng.uniform(480, 1060),
            0.011,
            amp,
            c.rng.uniform(-0.33, 0.33),
            1.5,
        )
    yield c

    c = Clip(
        "gemercik",
        "Air menetes ke dalam genangan",
        "alam air tetes percikan genangan",
        0.62,
    )
    c.add(c.noise(370, 2600) * bell(c.t, 0.075, 0.036) * 0.35)
    for at, hz, amp in [(0.066, 620, 1.0), (0.14, 1430, 0.44), (0.29, 1130, 0.25)]:
        t = time(0.22)
        c.add(amp * oscillator(t, hz * (1 + 3 * t)) * np.exp(-23 * t), at=at)
    yield c

    for name, text, peak, width, freq in [
        ("tarik-napas", "Tarikan napas kaget singkat", 0.11, 0.093, 1950),
        ("hela-napas", "Helaan napas saat lega", 0.24, 0.295, 920),
    ]:
        c = Clip(name, text, "manusia reaksi napas sintesis", 3 * width + peak)
        t = c.t
        breath = (
            0.54 * c.noise(320, 670)
            + c.noise(0.76 * freq, freq)
            + 0.25 * c.noise(2800, 3700)
        )
        c.add(breath * bell(t, peak, width) * (1 - np.exp(-t / 0.044)))
        yield c

    c = Clip(
        "tepuk",
        "Satu tepuk tangan di dalam ruang kecil",
        "manusia tepuk tangan reaksi",
        0.36,
    )
    c.hit(0.025, 447, 0.012, grit=1.5)
    c.hit(0.029, 810, 0.018, 0.59, -0.37, 1.1)
    c.add(0.22 * c.noise(580, 2800) * bell(c.t, 0.075, 0.046), 0.31)
    yield c

    c = Clip(
        "klik",
        "Tombol tetikus ditekan dan dilepas",
        "antarmuka tombol klik mouse",
        0.23,
    )
    c.hit(0.025, 1620, 0.009, grit=0.54)
    c.hit(0.124, 2170, 0.007, 0.61, grit=0.71)
    yield c

    c = Clip(
        "pindai",
        "Pemindai membaca kode pada kemasan",
        "antarmuka data pindai barcode",
        0.30,
    )
    t = c.t
    c.add(oscillator(t, 1680 + 420 * np.tanh((t - 0.095) * 54)) * bell(t, 0.088, 0.051))
    c.hit(0.026, 2370, 0.004, 0.53)
    yield c

    c = Clip(
        "servo",
        "Motor kecil memutar lensa hingga fokus",
        "mesin servo kamera robot",
        0.78,
    )
    t = c.t
    spin = bell(t, 0.19, 0.11) + 0.58 * bell(t, 0.465, 0.082)
    c.add(spin * (oscillator(t, 690 + 520 * spin) + 0.6 * c.noise(900, 1800)))
    c.hit(0.60, 875, 0.016, 0.82, grit=0.7)
    yield c

    c = Clip(
        "rem-angin",
        "Katup udara bus mendesis saat berhenti",
        "mesin bus rem tekanan angin",
        1.26,
    )
    t = c.t
    c.hit(0.035, 128, 0.065, 1.45)
    c.add(
        (c.noise(2400, 6100) + 0.6 * c.noise(460, 1100))
        * (1 - np.exp(-34 * t))
        * np.exp(-3.1 * t)
    )
    yield c

    c = Clip(
        "tarikan",
        "Tarikan udara menanjak menjelang pengungkapan",
        "sinematik riser tegangan transisi",
        1.68,
    )
    t = c.t
    c.air(90, 770, 0.72, bell(t, 1.405, 0.55))
    c.air(2700, 7400, 0.48, bell(t, 1.405, 0.21))
    c.add(oscillator(t, 63 + 162 * t**2) * bell(t, 1.385, 0.5))
    c.mix *= (1 - np.tanh(46 * (t - 1.423)))[:, None]
    yield c

    c = Clip(
        "runtuh",
        "Hentakan rendah diikuti puing berserakan",
        "sinematik runtuh puing dentuman",
        1.97,
    )
    t = c.t
    c.add(1.6 * oscillator(t, 48 + 105 * np.exp(-12 * t)) * np.exp(-2.6 * t))
    c.air(44, 128, 0.56, np.exp(-1.8 * t))
    for at in sorted(c.rng.uniform(0.044, 1.51, 61)):
        c.hit(
            at,
            c.rng.uniform(185, 990),
            0.015,
            np.exp(-1.9 * at),
            c.rng.uniform(-0.93, 0.93),
            1.1,
        )
    yield c

    c = Clip(
        "sakelar",
        "Sakelar lampu atau tombol plastik ditekan",
        "foley sakelar tombol lampu klik",
        0.24,
    )
    c.hit(0.022, 1340, 0.008, 1.15, -0.05, grit=0.9)
    c.hit(0.036, 485, 0.014, 0.85, 0.05, grit=0.8)
    c.hit(0.095, 1980, 0.006, 0.45, grit=0.7)
    yield c

    c = Clip(
        "halaman",
        "Lembar buku dibalik dengan cepat",
        "foley buku kertas halaman balik",
        0.48,
    )
    t = c.t
    c.add(
        (c.noise(900, 5600) + 0.5 * c.noise(280, 820))
        * (bell(t, 0.14, 0.055) + 0.65 * bell(t, 0.27, 0.052)),
        0.42 * np.tanh((t - 0.19) * 11),
    )
    c.hit(0.285, 420, 0.012, 0.55, 0.18, grit=1.1)
    yield c

    c = Clip(
        "tuang-air",
        "Air dituangkan ke dalam gelas hingga penuh",
        "alam foley air tuang gelas cairan",
        0.92,
    )
    t = c.t
    fill = bell(t, 0.43, 0.26)
    c.add(0.45 * c.noise(750, 4200) * fill)
    for moment in np.sort(c.rng.uniform(0.05, 0.74, 34)):
        bt = time(0.09)
        base_hz = 390 + 780 * (moment / 0.78) + c.rng.uniform(-90, 90)
        bub = oscillator(bt, base_hz * (1 + 2.6 * bt)) * np.exp(-34 * bt)
        c.add(
            c.rng.uniform(0.35, 1.0) * bub,
            c.rng.uniform(-0.28, 0.28),
            moment,
        )
    yield c

    c = Clip(
        "api-kecil",
        "Korek api digesek lalu menyala singkat",
        "alam api korek nyala percik",
        0.54,
    )
    t = c.t
    c.add(c.noise(1800, 6800) * bell(t, 0.075, 0.028) * 1.1)
    c.hit(0.092, 920, 0.012, 0.85, grit=1.3)
    c.add(
        (c.noise(150, 980) * 1.15 + 0.55 * c.noise(1200, 3900))
        * bell(t, 0.21, 0.095)
    )
    yield c

    c = Clip(
        "notifikasi",
        "Denting dua nada hangat untuk penanda pesan atau fakta",
        "antarmuka notifikasi pesan lonceng tanda",
        0.56,
    )
    for at, hz, amp in [(0.018, 659.25, 0.9), (0.122, 987.77, 1.05)]:
        nt = time(0.42)
        tone = (
            oscillator(nt, hz)
            + 0.28 * oscillator(nt, hz * 2.002) * np.exp(-10 * nt)
            + 0.1 * oscillator(nt, hz * 3.0) * np.exp(-18 * nt)
        )
        env = (1 - np.exp(-nt / 0.005)) * np.exp(-8.5 * nt)
        c.add(amp * tone * env, at=at)
    yield c

    c = Clip(
        "dentum-dalam",
        "Dentuman bas dalam untuk penekanan fakta penting",
        "sinematik bass-drop dentum rendah pengungkapan",
        1.48,
    )
    t = c.t
    drop_hz = 38 + 96 * np.exp(-7.5 * t)
    c.add(1.45 * oscillator(t, drop_hz) * (1 - np.exp(-t / 0.008)) * np.exp(-2.1 * t))
    c.add(0.48 * oscillator(t, 2 * drop_hz) * np.exp(-5.5 * t))
    c.hit(0.014, 118, 0.045, 1.05, grit=0.75)
    c.air(38, 130, 0.42, np.exp(-2.3 * t))
    yield c


def beds():
    c = Clip(
        "ruang-ac",
        "Ruang kerja dengan dengung pendingin udara",
        "ruangan kantor kipas ac",
    )
    c.air(65, 480, 1)
    c.air(350, 2600, 0.31, 1 + 0.16 * oscillator(c.t, 0.18))
    c.add(0.42 * oscillator(c.t, 100 + 0.17 * oscillator(c.t, 0.45)))
    yield c

    c = Clip("kota", "Lalu lintas dari balik jendela", "kota jalan mobil lalu-lintas")
    c.air(65, 270, 0.75)
    c.air(300, 1500, 0.26)
    for moment, side in [(2.9, 1), (6.1, -1), (10.3, -1), (13.4, 1), (17, -1)]:
        t = time(4)
        pan = np.tanh((t - 2) * 1.2)
        car = (
            oscillator(t, 116 - 18 * pan)
            + c.noise(200, 850, t)
            + 0.4 * c.noise(900, 2200, t)
        )
        c.add(car * bell(t, 2, 0.87), side * 0.9 * pan, moment - 2)
    yield c

    c = Clip(
        "senja",
        "Desa menjelang malam dengan serangga di semak",
        "desa senja jangkrik kebun",
    )
    c.air(160, 1150, 0.37)
    c.air(2500, 5500, 0.10)
    for moment in np.arange(0.0, LOOP + CROSSFADE, 0.53):
        t = time(0.31)
        pulses = np.maximum(0, oscillator(t, c.rng.uniform(24, 31))) ** 2
        insect = oscillator(t, c.rng.uniform(3450, 3780) + 50 * oscillator(t, 27))
        c.add(
            insect * pulses * bell(t, 0.14, 0.11),
            -0.63,
            moment + c.rng.uniform(0.0, 0.12),
        )
    yield c

    c = Clip(
        "tajuk", "Angin di tajuk hutan dengan kicau jauh", "hutan daun burung angin"
    )
    swell = 0.8 + 0.21 * oscillator(c.t, 0.18) + 0.14 * oscillator(c.t, 0.33)
    c.air(105, 590, 0.67, swell)
    c.air(650, 4700, 0.39, swell**2)
    for moment in [1.7, 2.15, 4.5, 8.4, 8.69, 13.2, 14.01, 18.3]:
        t = time(0.23)
        hz = (
            c.rng.uniform(1550, 2300)
            + 440 * bell(t, 0.091, 0.056)
            + 118 * oscillator(t, 19)
        )
        c.add(
            oscillator(t, hz) * bell(t, 0.114, 0.071),
            c.rng.uniform(-0.82, 0.82),
            moment,
        )
    yield c

    c = Clip(
        "buih-pantai", "Buih ombak kecil menyapu pasir", "laut ombak pantai pesisir"
    )
    t = c.t
    swell = (0.67 + 0.35 * oscillator(t, 0.17) + 0.13 * oscillator(t, 0.30)) ** 2
    c.air(55, 340, 0.68, 0.5 + swell)
    c.air(350, 1400, 0.65, np.roll(swell, RATE // 2) + 0.15)
    c.air(1700, 6400, 0.27, np.roll(swell, RATE) + 0.22)
    yield c

    c = Clip(
        "hujan-kaca",
        "Gerimis di jendela dengan tetes dekat",
        "cuaca hujan gerimis kaca",
    )
    c.air(160, 1300, 0.64)
    c.air(1500, 6900, 0.38)
    for moment in sorted(c.rng.uniform(0, LOOP + CROSSFADE, 420)):
        c.hit(
            moment,
            c.rng.uniform(440, 1580),
            0.008,
            c.rng.uniform(0.4, 2.2),
            c.rng.uniform(-1, 1),
            0.68,
        )
    yield c

    c = Clip(
        "gerbong",
        "Roda kereta terdengar dari dalam gerbong",
        "transportasi kereta gerbong rel",
    )
    c.air(50, 245, 0.69)
    c.air(240, 1170, 0.23)
    c.add(0.33 * oscillator(c.t, 175 + 2.5 * oscillator(c.t, 0.21)))
    for moment in np.arange(0, LOOP + CROSSFADE, 0.88):
        c.hit(moment, 104, 0.062, 2.1, -0.47)
        c.hit(moment + 0.15, 85, 0.058, 1.7, 0.34)
    yield c

    c = Clip(
        "selam",
        "Arus teredam dan gelembung di bawah air",
        "bawah-air selam gelembung laut",
    )
    c.air(48, 145, 0.94, 0.8 + 0.18 * oscillator(c.t, 0.25))
    c.air(170, 510, 0.23)
    for moment in [1.1, 4.8, 9.7, 11.0, 16.3, 18.4]:
        t = time(0.18)
        for _ in range(11):
            hz = c.rng.uniform(270, 1140)
            bubble = oscillator(t, hz * (1 + 1.4 * t)) * np.exp(-29 * t)
            c.add(
                1.4 * bubble,
                c.rng.uniform(-0.77, 0.77),
                moment + c.rng.uniform(0, 0.69),
            )
    yield c


def install(root):
    root.mkdir(parents=True, exist_ok=True)
    root = root.resolve()
    manifest = {}
    # Build in isolation so a conflict even on the last file preserves the collection.
    with tempfile.TemporaryDirectory(dir=root) as folder:
        stage = Path(folder)
        for family in (gestures, objects, beds):
            for clip in family():
                filename, payload, info = clip.encode()
                if filename in manifest:
                    raise ValueError(f"Nama ganda: {filename}")
                manifest[filename] = info
                item = stage / filename
                item.parent.mkdir(parents=True, exist_ok=True)
                item.write_bytes(payload)
        index = stage / PACK
        index.parent.mkdir(parents=True)
        index.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        additions = []
        for filename in [*manifest, PACK]:
            target = root / filename
            if target.is_symlink() or target.resolve() != target:
                raise ValueError(f"Tautan simbolis ditolak: {target}")
            if not target.exists():
                additions.append(filename)
            elif (
                not target.is_file()
                or target.read_bytes() != (stage / filename).read_bytes()
            ):
                raise ValueError(f"Berkas berbeda, koleksi dibiarkan utuh: {target}")
        for filename in additions:
            target = root / filename
            target.parent.mkdir(parents=True, exist_ok=True)
            os.link(stage / filename, target)
    print(
        f"{len(manifest)} bunyi, {len(additions)} berkas baru termasuk indeks bila belum ada."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Folder koleksi aset")
    arguments = parser.parse_args()
    try:
        install(arguments.root)
    except (ValueError, OSError) as error:
        parser.exit(1, f"{error}\n")
