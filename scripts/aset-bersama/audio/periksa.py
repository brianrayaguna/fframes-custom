"""Audit float stems from fframes. Only review files are written here."""

import argparse
import hashlib
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from scipy import signal
from scipy.io import wavfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kontrak import PROFIL

TARGET = {nama: aturan["akhir_lufs"] for nama, aturan in PROFIL.items()}
RATE = 48000
BLOCK = RATE // 10
STEMS = ("voice", "music", "effects", "ambience", "master")
# BS.1770 K-weighting coefficients at the production rate.
K = np.array(
    [
        [
            1.53512485958697,
            -2.69169618940638,
            1.19839281085285,
            1,
            -1.69065929318241,
            0.73248077421585,
        ],
        [1, -2, 1, 1, -1.99004745483398, 0.99007225036621],
    ]
)
BAND = signal.butter(3, [1000, 4000], fs=RATE, btype="band", output="sos")


def db(power):
    return 10 * np.log10(np.maximum(power, 1e-14))


def loudness(power, size=4):
    return db(np.convolve(power, np.ones(size) / size, "valid")) - 0.691


def integrated(power):
    values = loudness(power)
    live = values[values > -70]
    if not live.size:
        return None
    energy = 10 ** (live / 10)
    return round(float(db(energy[energy > energy.mean() / 10].mean())), 2)


def spans(mask, minimum=3):
    edges = np.diff(np.r_[0, mask, 0])
    return [
        (int(a) / 10, int(b) / 10)
        for a, b in zip(np.where(edges == 1)[0], np.where(edges == -1)[0])
        if b - a >= minimum
    ]


def interval(text):
    a, b = map(float, text.split(".."))
    if not 0 <= a < b or not math.isfinite(b):
        raise ValueError("Rentang harus berupa detik awal..akhir")
    return a, b


def load_stems(folder):
    info = json.loads((folder / "tracks.json").read_text())
    waves = {}
    for name in STEMS:
        rate, x = wavfile.read(folder / (name + ".wav"), mmap=True)
        if (
            rate != RATE
            or info["sample_rate"] != rate
            or x.dtype != np.float32
            or x.shape != (info["samples"], 2)
            or len(x) < BLOCK * 4
        ):
            raise ValueError(
                f"{name} perlu WAV float stereo 48 kHz yang sejajar, minimal 400 ms"
            )
        waves[name] = x
    return info["tracks"], waves


def measure(waves, cache):
    # Cache compact energies, never PCM. Any edit of a sample or the meter invalidates it.
    digest = hashlib.sha256(Path(__file__).read_bytes())
    for x in waves.values():
        digest.update(memoryview(x).cast("B"))
    key = digest.hexdigest()
    if cache.is_file():
        with np.load(cache, allow_pickle=False) as saved:
            if str(saved["key"]) == key:
                return {k: saved[k] for k in saved.files if k != "key"}
    state, chunks = {}, {}

    def add(name, data):
        chunks.setdefault(name, []).append(data)

    def energy(name, x, sos):
        y, state[name] = signal.sosfilt(
            sos, x, axis=0, zi=state.get(name, np.zeros((len(sos), 2, 2)))
        )
        add(name, (y * y).sum(axis=1).reshape(-1, BLOCK).mean(axis=1))

    frames = len(waves["master"])
    for start in range(0, frames, 20 * BLOCK):
        block = {k: v[start : start + 20 * BLOCK] for k, v in waves.items()}
        block["bg"] = block["music"] + block["effects"] + block["ambience"]
        block["raw"] = block["bg"] + block["voice"]
        for name, x in block.items():
            if not np.isfinite(x).all():
                raise ValueError(f"Sampel tidak valid pada {name}")
            add(name + "_peak", [np.abs(x).max()])
            x = x[: len(x) // BLOCK * BLOCK]
            if not len(x):
                continue
            energy(name, x, K)
            if name in ("voice", "bg"):
                energy(name + "_band", x, BAND)
            if name == "master":
                mid = x.mean(axis=1)
                add("mono", (mid * mid).reshape(-1, BLOCK).mean(axis=1))
                add("stereo", (x * x).reshape(-1, BLOCK * 2).mean(axis=1))
    result = {k: np.concatenate(v) for k, v in chunks.items()}
    np.savez(cache, key=key, **result)
    return result


def review(power, tracks, cues, silence):
    m = {k: loudness(power[k]) for k in (*STEMS, "bg", "raw")}
    active = m["voice"] >= -30
    margin = m["voice"] - m["bg"]
    risk = active & (margin < 6)
    band = db(power["voice_band"]) > -40
    band_risk = band & (power["bg_band"] >= power["voice_band"])
    quiet = db(power["bg"]) - 0.691 < -45
    for start, end in silence:
        quiet[round(start * 10) : round(end * 10)] = False
    gaps = spans(quiet) if np.max(m["bg"]) > -70 else []
    words = [w for c in cues for w in (c.get("words") or [c])]

    def distances(a, b):
        result = {}
        for group in ("music", "ambience", "effects"):
            bed = m[group][a:b]
            both = active[a:b] & (bed > -50)
            delta = m["voice"][a:b][both] - bed[both]
            result[group] = round(float(np.median(delta)), 1) if delta.size else None
        return result

    def context(i):
        a, b = i / 10, (i + 4) / 10
        text = " ".join(w["text"] for w in words if w["start"] < b and w["end"] > a)
        candidates = [
            t
            for t in tracks
            if t["start_seconds"] < b
            and t["end_seconds"] > a
            and not t["mix"].get("voice")
        ]
        files = list(dict.fromkeys(t["file"] for t in candidates))
        return {
            "awal": a,
            "akhir": b,
            "kata": text,
            "trek": files,
            "aksen": [
                t["file"] for t in candidates if t["mix"].get("role") == "accent"
            ],
            "dominan": max(("music", "effects", "ambience"), key=lambda k: m[k][i]),
            "margin_lu": round(float(margin[i]), 2) if m["bg"][i] > -100 else None,
        }

    def worst(mask, score):
        chosen = []
        for i in np.argsort(score):
            if mask[i] and all(abs(i - j) >= 10 for j in chosen):
                chosen.append(int(i))
                if len(chosen) == 5:
                    break
        return [context(i) for i in chosen]

    phrases = []
    for cue in cues:
        start, end = cue["start"], cue["end"]
        if not 0 <= start < end:
            raise ValueError("Waktu caption tidak valid")
        a = max(0, int(start * 10) - 3)
        b = min(len(active), math.ceil(end * 10))
        if b <= a or not active[a:b].any():
            continue
        i = a + int(np.argmin(np.where(active[a:b], margin[a:b], np.inf)))
        phrases.append(
            {
                "mulai": start,
                "akhir": end,
                "jarak_lu": distances(a, b),
                "terlemah": context(i),
            }
        )
    over = m["raw"] - m["master"]
    hottest = int(np.argmax(over))
    short = loudness(power["master"], 30) if len(power["master"]) >= 30 else None
    return {
        "lufs_i": {k: integrated(power[k]) for k in (*STEMS, "bg")},
        "puncak_sampel_dbfs": {
            k: round(float(db(power[k + "_peak"].max() ** 2)), 2)
            for k in ("raw", "voice", "master")
        },
        "maksimum_3s_lufs": round(float(short.max()), 2) if short is not None else None,
        "tanpa_narasi": not bool(active.any()),
        "median_jarak_lu": distances(0, len(active)),
        "median_margin_lu": round(
            float(np.median(margin[active & (m["bg"] > -100)])), 1
        )
        if (active & (m["bg"] > -100)).any()
        else None,
        "risiko_persen": round(float(100 * risk.sum() / active.sum()), 1)
        if active.any()
        else None,
        "benturan": worst(risk, margin),
        "frasa": phrases,
        "blok_pita_berisiko": int(band_risk.sum()),
        "blok_pita_aktif": int(band.sum()),
        "pita_1_4_khz": spans(band_risk, 1),
        "penurunan_master": {
            "awal": hottest / 10,
            "lu": round(float(over[hottest]), 2),
        },
        "jeda_latar": gaps,
        "jeda_master": spans(db(power["master"]) - 0.691 < -45),
        "perubahan_mono_db": round(
            float(db(power["mono"].mean()) - db(power["stereo"].mean())), 2
        ),
        "duck_positif": sorted(
            {
                t["file"]
                for t in tracks
                if (t["mix"].get("duck") or {}).get("depth_db", 0) > 0
            }
        ),
        "utuh_dan_lapisan": overlapping_music(tracks),
    }


def overlapping_music(tracks):
    pairs = []
    for full in tracks:
        if not full["file"].endswith("-utuh.wav"):
            continue
        for part in tracks:
            prefix = full["file"].removesuffix("utuh.wav")
            if (
                part["file"]
                in [
                    prefix + k + ".wav" for k in ("bas", "melodi", "harmoni", "perkusi")
                ]
                and full["start_seconds"] < part["end_seconds"]
                and part["start_seconds"] < full["end_seconds"]
            ):
                pairs.append([full["file"], part["file"]])
    return pairs


def measure_export(file):
    stream = json.loads(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "a:0",
                "-show_entries",
                "stream=sample_rate,channels,duration,codec_name,profile",
                "-of",
                "json",
                file,
            ]
        )
    )["streams"]
    if not stream:
        raise ValueError("Ekspor tidak memiliki trek audio")
    audio = stream[0]
    result = subprocess.run(
        [
            "ffmpeg",
            "-nostats",
            "-hide_banner",
            "-i",
            file,
            "-map",
            "0:a:0",
            "-af",
            "loudnorm=print_format=json",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
        check=True,
    ).stderr
    info = json.loads(result[result.rfind("{") : result.rfind("}") + 1])
    levels = {
        k: float(info[k]) if math.isfinite(float(info[k])) else None
        for k in ("input_i", "input_tp", "input_lra")
    }
    return dict(
        levels,
        kanal=audio["channels"],
        laju=int(audio["sample_rate"]),
        durasi=float(audio.get("duration", 0)),
        codec=audio["codec_name"],
        profil=audio.get("profile"),
    )


def listen(folder, waves, span, source, compare):
    start, end = span
    if (
        end - start > 60
        or end > len(waves["master"]) / RATE + 1e-6
        or end - start < 0.4
    ):
        raise ValueError("Pilih cuplikan 0,4–60 detik di dalam episode")
    take = slice(round(start * RATE), round(end * RATE))
    clips = {}
    for name, path in [("sumber", source), ("pembanding", compare)]:
        if path:
            raw = subprocess.check_output(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-ss",
                    str(start),
                    "-i",
                    path,
                    "-t",
                    str(end - start),
                    "-vn",
                    "-ac",
                    "1",
                    "-ar",
                    str(RATE),
                    "-f",
                    "f32le",
                    "-",
                ]
            )
            clips[name] = np.frombuffer(raw, "<f4").copy()
    for stem in ("voice", "master"):
        clips[stem] = waves[stem][take].mean(axis=1)
    # One common playback level with peak headroom, including very dynamic sources.
    levels = {}
    for name, x in clips.items():
        if len(x) < 4 * BLOCK:
            raise ValueError(f"Cuplikan {name} terlalu pendek")
        edge = np.sin(np.linspace(0, np.pi / 2, 960)) ** 2
        x[:960] *= edge
        x[-960:] *= edge[::-1]
        y = signal.sosfilt(K, x[: len(x) // BLOCK * BLOCK])
        level = integrated((y * y).reshape(-1, BLOCK).mean(axis=1))
        if level is not None:
            levels[name] = level
    if not levels:
        raise ValueError("Seluruh cuplikan hening")
    target = min(
        [-20.0]
        + [lu - float(db(np.max(clips[k] ** 2))) - 3 for k, lu in levels.items()]
    )
    output, markers, pos = [], {}, 0
    for key, level in levels.items():
        markers[key] = round(pos / RATE, 3)
        audio = clips[key] * 10 ** ((target - level) / 20)
        output.extend((audio, np.zeros(33600)))
        pos += len(audio) + 33600
    wavfile.write(
        folder / "dengar.wav",
        RATE,
        np.rint(np.concatenate(output[:-1]) * 32767).astype("<i2"),
    )
    return {"awal_detik": markers, "target_mono": round(target, 2)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("proyek", type=Path)
    p.add_argument("profil", choices=TARGET)
    p.add_argument(
        "--stems", type=Path, help="Gunakan keluaran audio stems yang sudah ada"
    )
    p.add_argument(
        "--simpan", action="store_true", help="Simpan kelima WAV untuk tinjauan"
    )
    p.add_argument("--ambience", help="Berkas suasana lama, pisahkan dengan koma")
    p.add_argument("--music", help="Berkas musik lama, pisahkan dengan koma")
    p.add_argument("--hening", action="append", type=interval, default=[])
    p.add_argument("--dengar", type=interval, help="Awal..akhir dalam detik")
    p.add_argument("--target", type=float)
    for opt in ("caption", "output", "sumber", "banding", "final"):
        p.add_argument("--" + opt, type=Path)
    args = p.parse_args()
    if args.stems and (args.ambience or args.music or args.simpan):
        p.error("Tentukan peran dan penyimpanan saat membuat stems")
    if (args.sumber or args.banding) and not args.dengar:
        p.error("--sumber dan --banding memerlukan --dengar")
    root = args.proyek.resolve()
    if not root.is_dir():
        p.error("Direktori proyek tidak ditemukan")
    out = args.output or root / "tinjauan/audio"
    out.mkdir(parents=True, exist_ok=True)
    out = out.resolve()
    caption = args.caption or (
        root / "media/caption.json"
        if (root / "media/caption.json").is_file()
        else root / "media/captions.json"
    )
    cues = (
        json.loads(caption.read_text())["cues"]
        if args.caption or caption.is_file()
        else []
    )
    target = TARGET[args.profil] if args.target is None else args.target
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        folder = args.stems or (out / "stems" if args.simpan else Path(tmp))
        if not args.stems:
            cmd = ["cargo", "run", "--release", "--", "audio", "stems", "-o", folder]
            for opt, files in [("--ambience", args.ambience), ("--music", args.music)]:
                if files:
                    cmd.extend([opt, files])
            subprocess.run(cmd, cwd=root, check=True)
        tracks, waves = load_stems(folder)
        power = measure(waves, out / "energi.npz")
        report = review(power, tracks, cues, args.hening)
        report["durasi"] = len(waves["master"]) / RATE
        report.update(
            profil=args.profil, target_lufs=target, hening_disengaja=args.hening
        )
        if args.dengar:
            report["dengar"] = listen(
                out, waves, args.dengar, args.sumber, args.banding
            )
        if args.final:
            report["ekspor"] = measure_export(args.final)
    warnings = []
    if report["tanpa_narasi"]:
        warnings.append(
            "Tidak ada narasi aktif. Periksa penanda voice atau maksud adegan."
        )
    if report["duck_positif"]:
        warnings.append(
            "Ducking menaikkan level pada " + ", ".join(report["duck_positif"])
        )
    if report["utuh_dan_lapisan"]:
        warnings.append("Musik utuh bertumpuk dengan lapisannya")
    if report["penurunan_master"]["lu"] > 3:
        warnings.append("Dengarkan lonjakan yang menarik turun seluruh campuran")
    if report["jeda_latar"]:
        warnings.append(f"Periksa {len(report['jeda_latar'])} jeda latar")
    if report["jeda_master"]:
        warnings.append(
            f"Periksa {len(report['jeda_master'])} bagian hening pada master"
        )
    if report["lufs_i"]["bg"] is None:
        warnings.append(
            "Tidak ada latar terukur. Periksa trek musik, efek dan suasana."
        )
    if not cues:
        warnings.append(
            "Waktu kata tidak tersedia. Gunakan --caption untuk laporan per frasa."
        )
    value = report["lufs_i"]["master"]
    if args.final:
        audio = report["ekspor"]
        value = audio["input_i"]
        peak = audio["input_tp"]
        if (
            audio["kanal"] != 2
            or audio["laju"] != RATE
            or audio["codec"] != "aac"
            or audio["profil"] != "LC"
        ):
            warnings.append("Periksa format ekspor, sasaran AAC-LC stereo 48 kHz")
        if abs(audio["durasi"] - report["durasi"]) > 0.05:
            warnings.append("Periksa durasi audio ekspor terhadap campuran")
        if peak is None or peak >= -1:
            warnings.append(
                "Puncak sejati ekspor tidak memenuhi batas di bawah −1 dBTP"
            )
    if value is None or abs(value - target) > 1:
        warnings.append("Periksa kenyaringan terhadap target proyek")
    report["perhatian"] = warnings
    (out / "laporan.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    )
    print(f"{args.profil} · {value} LUFS · target {target} · {out}/laporan.json")
    if args.final:
        print(f"Puncak sejati {peak} dBTP")
    for line in warnings:
        print("•", line)
    for item in report["benturan"]:
        print(
            f"{item['awal']:.1f}s  {item['margin_lu']:+.1f} LU  {item['kata']}  "
            f"{item['dominan']}  {', '.join(item['trek'])}"
        )
    if "dengar" in report:
        print("dengar.wav", report["dengar"])


if __name__ == "__main__":
    main()
