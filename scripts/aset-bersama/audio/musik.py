"""Musik instrumental untuk narasi. Semua bunyi berasal dari osilator dan derau."""

import argparse
import hashlib
import io
import json
import wave
from pathlib import Path

import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
PARTS = ("bas", "harmoni", "melodi", "perkusi")
# Tempo, warna, judul, tag pencarian, voicing, frasa (ketukan, nada, lama).
# Satu frasa merentang dua birama. Variasi akhir memberi ruang bagi narator.
PIECES = {
    "jejak": (
        96,
        "kayu",
        "Jejak di Jendela",
        "curious penasaran playful ringan petikan flofarana",
        [
            (38, 57, 62, 65, 76),
            (43, 59, 62, 65, 69),
            (36, 55, 60, 64, 71),
            (41, 57, 60, 64, 67),
        ],
        [
            (0.5, 76, 0.6),
            (1.25, 81, 0.4),
            (1.75, 77, 0.6),
            (3, 74, 0.7),
            (4.5, 71, 0.5),
            (5, 74, 0.6),
            (6.5, 69, 0.8),
        ],
    ),
    "saku": (
        120,
        "petik",
        "Kompas Saku",
        "quirky kocak komedi playful lincah flofarana",
        [
            (41, 60, 63, 69, 74),
            (34, 56, 62, 65, 72),
            (38, 57, 60, 65, 69),
            (36, 58, 62, 64, 67),
        ],
        [
            (0, 72, 0.4),
            (0.75, 74, 0.25),
            (1.5, 69, 0.4),
            (2.75, 63, 0.3),
            (3, 65, 0.5),
            (5.5, 68, 0.2),
            (6, 74, 0.5),
            (7.25, 72, 0.25),
        ],
    ),
    "arus": (
        90,
        "kaca",
        "Arus Bawah",
        "mystery misteri tension tegang sains investigasi hypoverum",
        [
            (35, 54, 62, 66, 73),
            (31, 54, 59, 62, 69),
            (28, 55, 59, 66, 71),
            (34, 53, 57, 62, 65),
        ],
        [
            (0.25, 73, 1.6),
            (2.75, 66, 0.5),
            (3.5, 62, 1.4),
            (5.75, 69, 0.6),
            (6.75, 66, 0.65),
        ],
    ),
    "teluk": (
        80,
        "embun",
        "Teluk Pagi",
        "documentary dokumenter calm tenang emotional refleksi alam geografi geoverum",
        [
            (34, 53, 60, 62, 69),
            (41, 57, 60, 64, 67),
            (38, 53, 60, 65, 69),
            (39, 55, 58, 62, 65),
        ],
        [(0, 69, 1.75), (2.5, 72, 0.7), (3.5, 77, 1.8), (6, 76, 0.7), (6.75, 72, 1.1)],
    ),
    "lintang": (
        108,
        "layar",
        "Lintang Timur",
        "adventure perjalanan historical sejarah peta ekspedisi geografi geoverum",
        [
            (33, 52, 59, 60, 67),
            (36, 55, 60, 64, 71),
            (41, 57, 60, 64, 69),
            (38, 54, 57, 62, 69),
        ],
        [
            (0, 76, 1.4),
            (1.5, 79, 0.45),
            (2.25, 83, 0.6),
            (3, 81, 1.4),
            (5.25, 79, 0.4),
            (6, 72, 1.5),
        ],
    ),
    "prisma": (
        112,
        "pulsa",
        "Prisma",
        "technology teknologi reveal penemuan data sains hypoverum",
        [
            (36, 55, 62, 64, 71),
            (40, 55, 59, 62, 66),
            (33, 52, 59, 60, 67),
            (38, 57, 60, 64, 67),
        ],
        [
            (0.5, 71, 0.5),
            (1.5, 74, 0.3),
            (2.25, 79, 0.5),
            (3, 76, 0.7),
            (4.5, 78, 0.5),
            (5.75, 71, 0.4),
            (6.5, 74, 0.6),
        ],
    ),
    "kincir": (
        116,
        "petik",
        "Kincir Kayu",
        "playful ceria komedi ringan main flofarana",
        [
            (43, 59, 62, 66, 71),
            (40, 59, 62, 66, 67),
            (36, 55, 59, 62, 64),
            (38, 57, 62, 64, 66),
        ],
        [
            (0.0, 74, 0.35),
            (0.5, 79, 0.3),
            (1.0, 78, 0.35),
            (1.75, 74, 0.4),
            (2.5, 71, 0.45),
            (4.0, 76, 0.35),
            (4.75, 79, 0.3),
            (5.5, 81, 0.5),
            (6.5, 78, 0.6),
        ],
    ),
    "detak": (
        102,
        "pulsa",
        "Detak Ruang",
        "tension tegang krisis mendesak drama hypoverum",
        [
            (38, 53, 57, 60, 64),
            (34, 53, 57, 62, 65),
            (31, 53, 55, 58, 62),
            (33, 52, 55, 58, 61),
        ],
        [
            (0.0, 74, 0.55),
            (1.0, 73, 0.35),
            (1.5, 74, 0.65),
            (3.0, 77, 0.5),
            (4.5, 76, 0.45),
            (5.5, 74, 0.45),
            (6.25, 70, 0.8),
        ],
    ),
    "senja": (
        74,
        "embun",
        "Cahaya Senja",
        "emotional haru hangat refleksi kisah manusia",
        [
            (39, 55, 58, 62, 65),
            (36, 55, 58, 62, 63),
            (32, 55, 56, 60, 63),
            (34, 53, 58, 60, 62),
        ],
        [
            (0.0, 70, 1.5),
            (2.0, 74, 0.8),
            (3.0, 75, 1.6),
            (5.0, 77, 0.9),
            (6.25, 74, 1.4),
        ],
    ),
    "prasasti": (
        86,
        "layar",
        "Prasasti",
        "historical sejarah peradaban arsip kronologi geografi geoverum",
        [
            (40, 55, 59, 62, 66),
            (33, 55, 59, 61, 64),
            (31, 55, 59, 62, 66),
            (35, 54, 57, 62, 64),
        ],
        [
            (0.0, 71, 1.2),
            (1.5, 74, 0.6),
            (2.25, 76, 1.1),
            (3.5, 73, 0.9),
            (4.75, 74, 0.6),
            (5.5, 71, 1.5),
        ],
    ),
    "embun": (
        72,
        "kaca",
        "Embun Pagi",
        "calm tenang narasi santai fokus latar",
        [
            (41, 57, 60, 64, 67),
            (38, 57, 60, 64, 65),
            (34, 57, 60, 62, 65),
            (36, 55, 60, 62, 64),
        ],
        [
            (0.5, 72, 1.4),
            (2.5, 76, 1.2),
            (4.5, 77, 1.3),
            (6.5, 74, 1.1),
        ],
    ),
    "fajar": (
        104,
        "kayu",
        "Titik Terang",
        "reveal jawaban penemuan solusi cerah penutup",
        [
            (33, 56, 59, 61, 64),
            (30, 56, 57, 61, 64),
            (38, 57, 61, 64, 66),
            (40, 56, 59, 61, 66),
        ],
        [
            (0.0, 73, 0.5),
            (0.75, 76, 0.45),
            (1.5, 80, 0.65),
            (2.5, 81, 0.8),
            (4.0, 78, 0.5),
            (4.75, 80, 0.5),
            (5.5, 85, 1.1),
        ],
    ),
}


def render(key):
    bpm, color, _, _, chords, motif = PIECES[key]
    beat = 60 / bpm
    bars = 16
    rng = np.random.default_rng(bpm * 37)
    size = round(SR * (bars * 4 * beat + 2))
    tracks = {name: np.zeros((size, 2), dtype=np.float64) for name in PARTS}
    sparse = color in ("embun", "kaca")
    short = color in ("kayu", "petik", "pulsa")

    def put(layer, at, signal, level, pan=0):
        start = max(0, round(at * beat * SR))
        n = min(len(signal), size - start)
        if n > 0:
            signal = signal[:n] * level * rng.uniform(0.91, 1.02)
            tracks[layer][start : start + n] += signal[:, None] * np.sqrt(
                [1 - pan, 1 + pan]
            )

    def note(layer, at, pitch, length, amp, voice, pan=0):
        hz = 440 * 2 ** ((pitch - 69) / 12)
        d = beat * length
        release = {"pad": 0.85, "bass": 0.11, "pluck": 0.2, "bell": 0.66, "reed": 0.35}[
            voice
        ]
        t = np.arange(round(SR * (d + release))) / SR
        phase = 2 * np.pi * hz * t
        attack = 0.005
        if voice == "pad":
            wavelet = (
                0.55 * np.sin(phase)
                + 0.36 * np.sin(phase * 1.002)
                + 0.12 * np.sin(phase * 1.997)
            )
            attack = 0.19
        elif voice == "bass":
            wavelet = (
                np.sin(phase)
                + 0.26 * np.sin(phase * 2) * np.exp(-t * 4)
                + 0.1 * np.sin(phase * 3) * np.exp(-t * 8)
            )
            attack = 0.012
        elif voice == "pluck":
            wavelet = (
                np.sin(phase)
                + 0.34 * np.sin(phase * 2.01) * np.exp(-t * 8)
                + 0.21 * np.sin(phase * 3.98) * np.exp(-t * 19)
            ) * np.exp(-t * (8 if color == "petik" else 4.5))
        elif voice == "bell":
            wavelet = np.sin(
                phase + 0.9 * np.sin(phase * 2.003) * np.exp(-7 * t)
            ) * np.exp(-2.3 * t)
        else:
            wavelet = np.sin(phase + 0.17 * np.sin(31 * t)) + 0.15 * np.sin(
                phase * 2.002
            )
            attack = 0.055
        env = (1 - np.exp(-t / attack)) * np.cos(
            np.clip((t - d) / release, 0, 1) * np.pi / 2
        ) ** 2
        put(layer, at, wavelet * env, amp, pan)

    t = np.arange(round(SR * 0.52)) / SR
    kick = np.sin(2 * np.pi * (54 * t + 2 * (1 - np.exp(-46 * t)))) * np.exp(-11 * t)
    for bar in range(bars):
        at = bar * 4
        root, *voicing = chords[bar % 4]
        last = bar == bars - 1
        if last:
            root, *voicing = chords[0]
        for j, pitch in enumerate(voicing):
            if short and not last:
                for beat_in_bar in (0.5, 2.5) if color == "petik" else (0, 2):
                    note(
                        "harmoni",
                        at + beat_in_bar + j * 0.024,
                        pitch,
                        0.83,
                        0.105,
                        "pluck",
                        (j - 1.5) * 0.36,
                    )
            else:
                note(
                    "harmoni",
                    at + j * 0.03,
                    pitch,
                    3.55,
                    0.051,
                    "pad",
                    (j - 1.5) * 0.37,
                )
        if color in ("pulsa", "layar") and 3 < bar < 14:
            for j, tone in enumerate([0, 2, 1, 3, 1, 2, 0, 1]):
                note(
                    "harmoni",
                    at + j * 0.5,
                    voicing[tone],
                    0.4,
                    0.059,
                    "pluck",
                    (-1) ** j * 0.39,
                )
        if bar or sparse:
            note("bas", at, root, 3.1 if sparse or last else 1.35, 0.22, "bass")
            if not sparse and not last:
                note("bas", at + 2.5, root + (7 if bar % 2 else 12), 0.68, 0.17, "bass")
        if not (bar % 2) and bar != 8:
            for j, (offset, pitch, length) in enumerate(motif):
                if (bar == 14 and offset >= 4) or (bar in (4, 10) and j % 3 == 1):
                    continue
                if bar % 4 == 2:
                    pitch = chords[(bar + int(offset // 4)) % 4][1 + (j + 1) % 4] + 12
                voice = (
                    "pluck"
                    if color in ("petik", "kayu")
                    else "reed"
                    if color == "layar"
                    else "bell"
                )
                note(
                    "melodi",
                    at + offset,
                    pitch,
                    length,
                    0.15 if voice != "reed" else 0.084,
                    voice,
                    0.14,
                )
        if bar < 2 or bar in (8, 15):
            continue
        for j in (0,) if sparse else (0, 2 if color != "petik" else 2.75):
            put("perkusi", at + j, kick, 0.145)
        for j in range(8):
            if sparse and j not in (2, 5, 7):
                continue
            snare = j in (2, 6)
            noise = sosfilt(
                butter(2, 1700 if snare else 6100, "high", fs=SR, output="sos"),
                rng.normal(size=len(t)),
            )
            hit = noise * np.exp(-t * (22 if snare else 49)) * np.minimum(t * 550, 1)
            put(
                "perkusi",
                at + 0.5 * j + (0.033 if j % 2 else 0),
                hit,
                0.044 if snare else 0.020,
                (-1) ** j * 0.37,
            )

    for layer in ("harmoni", "melodi"):
        x = tracks[layer]
        for seconds, gain in (
            (0.057, 0.105),
            (0.084, 0.075),
            (beat * 0.75, 0.135),
            (beat * 1.5, 0.060),
        ):
            n = round(SR * seconds)
            x[n:] += x[:-n, ::-1] * gain
    for x in tracks.values():
        x[-SR:] *= np.linspace(1, 0, SR)[:, None]
    tracks["utuh"] = sum(tracks.values())
    peak = max(np.abs(x).max() for x in tracks.values())
    return {
        name: np.rint(x * (26500 / peak)).astype("<i2") for name, x in tracks.items()
    }


def generate(root, names):
    folder = root / "audio/music"
    folder.mkdir(parents=True, exist_ok=True)
    metadata = root / "licenses/packs/musik.json"
    metadata.parent.mkdir(parents=True, exist_ok=True)
    entries = json.loads(metadata.read_text()) if metadata.exists() else {}
    for key in names:
        bpm, _, title, tags, *_ = PIECES[key]
        for part, values in render(key).items():
            slug = f"musik-{key}-{part}"
            path = folder / f"{slug}.wav"
            data = io.BytesIO()
            with wave.open(data, "wb") as writer:
                writer.setparams((2, 2, SR, 0, "NONE", ""))
                writer.writeframes(values.tobytes())
            digest = hashlib.sha256(data.getbuffer()).hexdigest()
            if path.exists():
                if (
                    path.is_symlink()
                    or hashlib.sha256(path.read_bytes()).hexdigest() != digest
                ):
                    raise ValueError(
                        f"Berkas berbeda, simpan dengan nama lain dahulu: {path}"
                    )
            else:
                with path.open("xb") as out:
                    out.write(data.getbuffer())
            entries[path.relative_to(root).as_posix()] = {
                "id": slug,
                "kind": "music",
                "group": title,
                "part": part,
                "bpm": bpm,
                "loop": False,
                "usage": f"{title} · {part} · {tags.replace(' ', ', ')}",
                "tags": tags.split() + [part],
                "license": "Orisinal",
                "source": "Sintesis lokal tanpa sampel pihak ketiga",
                "generator": "audio/musik.py",
                "sha256": digest,
            }
    metadata.write_text(
        json.dumps(entries, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    )
    print(f"{len(entries)} berkas dalam paket musik")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("root", type=Path)
    ap.add_argument("--lagu", choices=PIECES)
    args = ap.parse_args()
    generate(args.root, [args.lagu] if args.lagu else PIECES)
