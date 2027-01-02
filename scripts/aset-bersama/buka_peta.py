"""Siapkan efek buka peta tanpa memotong puncak dekode MP3 di atas 0 dBFS."""

import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from fetch import MANIFEST, verify
from katalog.indeks import audio_format, child, digest, read, save


def prepare(root):
    key = "licenses/sumber/buka-peta.mp3"
    name = "audio/sfx/buka-peta.wav"
    source = read(MANIFEST)[key]
    raw = child(root, key)
    verify(raw, source)
    dest = child(root, name)
    pack = child(root, "licenses/packs/buka-peta.json")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=dest.parent) as folder:
        tmp = Path(folder) / dest.name
        subprocess.run(
            [
                "ffmpeg",
                "-nostdin",
                "-v",
                "error",
                "-xerror",
                "-i",
                str(raw),
                "-af",
                "volume=-4dB:precision=float,aresample=48000",
                "-c:a",
                "pcm_s24le",
                "-bitexact",
                "-map_metadata",
                "-1",
                str(tmp),
            ],
            check=True,
        )
        audio_format(tmp)
        checksum = digest(tmp)
        if dest.exists() and digest(dest) != checksum:
            raise ValueError(f"Salinan lokal berbeda: {dest}")
        info = {k: source[k] for k in ("license", "page", "usage", "credit")}
        info.update(
            id="sfx-buka-peta",
            kind="sfx",
            source="Breviceps, Freesound. Volume turun 4 dB, WAV 48 kHz.",
            source_sha256=source["sha256"],
            sha256=checksum,
        )
        if not dest.exists():
            tmp.replace(dest)
        save(pack, {name: info})


if __name__ == "__main__":
    prepare(Path.cwd())
