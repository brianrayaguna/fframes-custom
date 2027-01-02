"""Pembagian koleksi untuk katalog, pencarian, dan folder profil."""

import os
from collections import Counter
from pathlib import Path

from kontrak import PROFIL
from .indeks import child, read, save

PROFILES = tuple(PROFIL)
# Fon mengikuti kontrak produksi. Peta dasar dan bahan serbaguna tetap bersama.
SPECIAL = {
    "flofarana": (
        "audio/sfx/baru-goyang.wav",
        "audio/sfx/baru-kedip.wav",
        "audio/sfx/baru-ciut.wav",
        "audio/sfx/baru-pegas.wav",
        "audio/sfx/baru-melorot.wav",
    ),
    "geoverum": (
        "characters/flags/",
        "ready/flags-",
        "ready/4x3-",
        "audio/sfx/buka-peta.",
        "audio/sfx/garis-pensil.mp3",
        "audio/tambahan/bendera.wav",
        "media/java-bali.jpg",
    ),
    "hypoverum": ("hypoverum/",),
    "inverium": (
        "manusia-cc0/",
        "fonts/PermanentMarker-Regular.ttf",
        "fonts/RockSalt-Regular.ttf",
        "audio/sfx/baru-halaman.wav",
        "audio/tambahan/ketik.wav",
        "audio/music/musik-senja-",
    ),
}
for nama, aturan in PROFIL.items():
    SPECIAL[nama] += tuple(f"fonts/{fon}" for fon in aturan["fon"])


def profile(path, info):
    tags = info.get("tags", [])
    matches = [
        name for name in PROFILES if name in tags or path.startswith(SPECIAL[name])
    ]
    return matches[0] if len(matches) == 1 else "bersama"


def publish(root, files, assets):
    """Perbarui hanya tautan milik indeks ini. Jangan timpa berkas pengguna."""
    base = root.with_name("aset-profil")
    if base.is_symlink() or base == root:
        raise ValueError(f"Folder profil tidak sah: {base}")
    manifest = child(base, "indeks.json")
    previous = read(manifest)
    if previous and previous.get("sumber") != root.name:
        raise ValueError(f"Folder profil sudah dipakai oleh koleksi lain: {base}")
    # Pertahankan folder pendamping rig dan patokan tubuh di samping gambarnya.
    files = set(files)
    files.update(
        p for p in ("manusia-cc0", "hypoverum/daftar.rs") if (root / p).exists()
    )
    links = {}
    for path in sorted(files):
        if path.startswith("manusia-cc0/"):
            continue
        name = profile(
            path + "/" if path == "manusia-cc0" else path, assets.get(path, {})
        )
        if name != "bersama":
            local = path.removeprefix("hypoverum/")
            links[f"{name}/{local}"] = path
    old = previous.get("tautan", {})
    for key, source in (old | links).items():
        if Path(key).parts[0] not in PROFILES or len(Path(key).parts) < 2:
            raise ValueError(f"Jalur di luar folder profil: {key}")
        # Periksa direktori induk sebelum membaca atau menghapus tautan terakhir.
        parent = child(base, str(Path(key).parent))
        dest = parent / Path(key).name
        target = os.path.relpath(child(root, source), parent)
        if dest.is_symlink():
            if os.readlink(dest) != target:
                raise ValueError(f"Tautan lain di {dest}")
        elif dest.exists():
            raise ValueError(f"Berkas lain di {dest}")
    for name in PROFILES:
        child(base, name).mkdir(parents=True, exist_ok=True)
    for key, source in links.items():
        dest = base / key
        if not dest.is_symlink():
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.symlink_to(os.path.relpath(root / source, dest.parent))
    for key in old.keys() - links.keys():
        dest = base / key
        if dest.is_symlink():
            dest.unlink()
    save(manifest, {"sumber": root.name, "tautan": links})
    return dict(Counter(Path(key).parts[0] for key in links))
