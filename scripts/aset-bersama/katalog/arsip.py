"""Cadangan folder yang dapat diperiksa tanpa membuka arsip dari luar."""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from .indeks import digest, read, save

OMIT = {
    ".DS_Store",
    ".venv",
    "__pycache__",
    ".ruff_cache",
    ".pytest_cache",
    "target",
    "node_modules",
}
CACHE = {"selat", "Paper004.zip", "tabler.tgz", "flags-pinned.zip"}


def paths(root, collection=False):
    if not root.is_dir() or root.is_symlink():
        raise ValueError(f"Folder tidak ditemukan atau berupa tautan: {root}")

    def walk(folder):
        for path in sorted(folder.iterdir()):
            if path.name == ".DS_Store":
                continue
            if collection and (
                path.name in OMIT
                or (folder == root / ".cache" and path.name not in CACHE)
            ):
                continue
            if path.is_symlink() or not (path.is_dir() or path.is_file()):
                raise ValueError(f"Berkas bukan data biasa: {path}")
            if path.is_dir():
                yield from walk(path)
            else:
                yield path.relative_to(root)

    yield from walk(root)


def snapshot(folder, collection=False):
    return {p.as_posix(): digest(folder / p) for p in paths(folder, collection)}


def verify(archive):
    manifest = archive / "manifest.json"
    if manifest.is_symlink():
        raise ValueError("Manifest cadangan tidak sah")
    expected = read(manifest)
    actual = snapshot(archive / "isi")
    if not actual or actual != expected:
        raise ValueError("Cadangan kosong, berubah, atau tidak lengkap")
    return expected


def copy_file(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    # APFS dapat berbagi blok baca-saja untuk salinan lokal berukuran besar.
    if sys.platform == "darwin" and source.stat().st_size > 16 * 1024**2:
        if (
            subprocess.run(
                ["/bin/cp", "-c", str(source), str(target)],
                check=False,
                stderr=subprocess.DEVNULL,
            ).returncode
            == 0
        ):
            return
    shutil.copy2(source, target)


def transfer(source, target, restore=False):
    source, target = source.resolve(), target.absolute()
    if target.is_symlink() or (
        target.exists() and (not target.is_dir() or any(target.iterdir()))
    ):
        raise ValueError(f"Tujuan harus kosong: {target}")
    if target.resolve().is_relative_to(source):
        raise ValueError("Tujuan harus di luar sumber")
    folder = source / "isi" if restore else source
    expected = verify(source) if restore else snapshot(source, collection=True)
    if not expected:
        raise ValueError("Sumber kosong")
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        stage = Path(tmp) / "data"
        dest = stage if restore else stage / "isi"
        for path in expected:
            copy_file(folder / path, dest / path)
        if snapshot(dest) != expected:
            raise ValueError("Hasil penyalinan berbeda")
        if not restore:
            save(stage / "manifest.json", expected)
        stage.rename(target)
    return len(expected)
