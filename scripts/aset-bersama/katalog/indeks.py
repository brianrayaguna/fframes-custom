"""Satu indeks untuk HTML, kredit, pencarian, dan pemilihan aset produksi."""

import hashlib
import json
import math
import re
import subprocess
import tempfile
import wave
from pathlib import Path
from urllib.parse import urlsplit

TOOLS = Path(__file__).resolve().parents[1]
ROOT = TOOLS.parents[1] / "projects/aset-bersama"
LICENSES = {
    "CC0 1.0": "https://creativecommons.org/publicdomain/zero/1.0/",
    "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/",
    "Orisinal": "",
}
KINDS = {"music": "Musik", "sfx": "Efek", "ambience": "Suasana", "visual": "Properti"}
FORMATS = {".mp3", ".wav"}
SLUG = re.compile("[a-z0-9]+(?:-[a-z0-9]+)*")


def read(path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def write(path, text):
    """Ganti hanya hasil turunan yang sudah selesai ditulis."""
    if path.is_symlink():
        raise ValueError(f"Tautan simbolis tidak diizinkan: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=path.parent, delete=False
    ) as out:
        out.write(text)
    Path(out.name).replace(path)


def save(path, data):
    write(
        path,
        json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False)
        + "\n",
    )


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def child(root, name):
    path = root / name
    if (
        not name
        or Path(name).is_absolute()
        or ".." in Path(name).parts
        or path.resolve() != path.absolute()
    ):
        raise ValueError(f"Jalur tidak aman: {name}")
    return path


def check_id(value):
    if not SLUG.fullmatch(value):
        raise ValueError(f"ID tidak valid: {value}")
    return value


def audio_format(path):
    if path.suffix.lower() == ".wav":
        with wave.open(str(path)) as w:
            rate = w.getframerate()
            channels = w.getnchannels()
            duration = w.getnframes() / rate
            if (
                rate != 48000
                or w.getsampwidth() not in (2, 3)
                or channels not in (1, 2)
            ):
                raise ValueError(
                    f"Gunakan WAV PCM 16/24 bit, 48 kHz, mono/stereo: {path}"
                )
            if w.getnframes():
                w.setpos(w.getnframes() - 1)
                if len(w.readframes(1)) != channels * w.getsampwidth():
                    raise ValueError(f"WAV terpotong: {path}")
    else:
        data = subprocess.check_output(
            [
                "ffprobe",
                "-protocol_whitelist",
                "file",
                "-f",
                "mp3",
                "-v",
                "error",
                "-select_streams",
                "a:0",
                "-show_entries",
                "stream=codec_name,sample_rate,channels:format=duration",
                "-of",
                "json",
                str(path),
            ]
        )
        probe = json.loads(data)
        stream = probe["streams"][0]
        if stream["codec_name"] != "mp3":
            raise ValueError(f"Bukan MP3: {path}")
        rate, channels, duration = (
            int(stream["sample_rate"]),
            stream["channels"],
            float(probe["format"]["duration"]),
        )
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError(f"Durasi tidak valid: {path}")
    return {"duration": round(duration, 6), "sample_rate": rate, "channels": channels}


def has_origin(info):
    license = info.get("license")
    if license == "Orisinal":
        return bool(info.get("source", "").strip())
    url = urlsplit(info.get("page", ""))
    return (
        license in LICENSES
        and url.scheme == "https"
        and bool(url.hostname)
        and (license != "CC BY 4.0" or bool(info.get("credit", "").strip()))
    )


def records(root):
    """Metadata terikat checksum. Berkas di luar paket tetap terlihat untuk ditinjau."""
    if not root.is_dir():
        raise ValueError(f"Koleksi tidak ditemukan: {root}")
    legacy = read(TOOLS / "metadata/audio.json")
    base = read(TOOLS / "sources.json")
    # Cadangan lama masih menyimpan rekaman mentah di folder efek.
    if (root / "audio/sfx/buka-peta.mp3").is_file():
        base["audio/sfx/buka-peta.mp3"] = base["licenses/sumber/buka-peta.mp3"]
    prior = read(child(root, "licenses/aset.json"))
    entries = {}
    # Sumber lama bersifat opsional di koleksi kecil. Setelah didaftarkan, kehilangan berkas adalah kesalahan.
    for key, info in (base | legacy).items():
        if key.startswith("audio/") and (key in prior or (root / key).is_file()):
            entries[key] = info
    for pack in sorted((root / "licenses/packs").glob("*.json")):
        child(root, pack.relative_to(root).as_posix())
        for key, info in read(pack).items():
            child(root, key)
            if key in entries:
                raise ValueError(f"Dua catatan untuk {key} di {pack}")
            if not key.startswith(("audio/", "ready/properti/")):
                raise ValueError(f"Lokasi aset tidak sesuai: {key}")
            entries[key] = info
    for key in prior:
        entries.setdefault(key, {})
    for folder, formats in [("audio", FORMATS), ("ready/properti", {".png"})]:
        for file in sorted((root / folder).rglob("*")):
            if file.is_file() and file.suffix.lower() in formats:
                entries.setdefault(file.relative_to(root).as_posix(), {})
    return entries


def inspect(root):
    """Tolak perubahan isi, identitas ganda dan metadata yang mustahil."""
    assets = {}
    errors = []
    names = {}
    hashes = {}
    for path, entry in sorted(records(root).items()):
        file = child(root, path)
        if not file.is_file():
            errors.append(f"Hilang: {path}")
            continue
        kind = entry.get(
            "kind", "visual" if path.startswith("ready/") else file.parent.name
        )
        if kind not in KINDS:
            if entry:
                raise ValueError(f"Jenis aset tidak dikenal: {kind}")
            kind = "sfx"
        if (kind == "visual") != path.startswith(
            "ready/"
        ) or file.suffix.lower() not in ({".png"} if kind == "visual" else FORMATS):
            raise ValueError(f"Jenis dan format tidak sesuai: {path}")
        stem = re.sub("[^a-z0-9]+", "-", file.stem.lower()).strip("-") or "aset"
        id_ = check_id(entry.get("id", kind + "-" + stem))
        if id_ in names:
            errors.append(f"ID ganda {id_}: {path} dan {names[id_]}")
        names[id_] = path
        checksum = digest(file)
        if checksum in hashes:
            errors.append(f"Duplikat: {path} dan {hashes[checksum]}")
        hashes[checksum] = path
        info = {
            k: v
            for k, v in entry.items()
            if k not in ("url", "bytes", "projects", "status")
        }
        info.update(kind=kind, id=id_)
        if kind != "visual":
            info.update(audio_format(file))
            if "accent" in info and not 0 <= info["accent"] < info["duration"]:
                errors.append(f"Aksen di luar durasi: {path}")
            if "bpm" in info and not 0 < info["bpm"] < 1000:
                errors.append(f"BPM tidak valid: {path}")
        if checksum != info.get("sha256"):
            errors.append(
                ("Isi berubah" if info.get("sha256") else "Belum didaftarkan")
                + f": {path}"
            )
        info.setdefault("tags", [info.get("usage", "").split(" · ")[0].lower()])
        ready = bool(
            info.get("usage") and checksum == info.get("sha256") and has_origin(info)
        )
        info["status"] = "siap" if ready else "tinjau"
        if not ready:
            info.setdefault("note", "Periksa sumber dan izin sebelum dipakai.")
        assets[path] = info
    return assets, errors


def verified(root):
    assets, errors = inspect(root)
    if errors:
        raise ValueError("\n".join(errors))
    return assets


def projects(root, assets):
    by_size = {}
    for name, info in assets.items():
        info["projects"] = []
        by_size.setdefault((root / name).stat().st_size, {})[info.get("sha256")] = info
    for project in sorted(root.parent.iterdir()):
        if (
            project == root
            or project.name == "aset-profil"
            or project.is_symlink()
            or project.name.startswith((".", "_"))
        ):
            continue
        for subdir in ("film", "media"):
            folder = project / subdir
            if folder.is_symlink():
                continue
            for file in folder.rglob("*"):
                if file.is_symlink() or not file.is_file():
                    continue
                pool = by_size.get(file.stat().st_size)
                info = pool and pool.get(digest(file))
                if info and project.name not in info["projects"]:
                    info["projects"].append(project.name)


def credit(info):
    if info.get("status") != "siap" or not has_origin(info):
        raise ValueError(f"Sumber belum siap: {info['id']}")
    license = info["license"]
    lines = [info.get("credit") or info.get("source") or info["id"]]
    if info.get("page", "").startswith("https://"):
        lines.append(info["page"])
    lines.append(f"{license} {LICENSES[license]}".strip())
    return " · ".join(lines)
