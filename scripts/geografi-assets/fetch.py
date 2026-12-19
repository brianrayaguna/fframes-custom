"""Fetch the recorded sources and verify them before any extraction."""

import argparse
import hashlib
import json
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

MANIFEST = Path(__file__).with_name("sources.json")


def verify(path, source):
    if path.stat().st_size != source["bytes"]:
        raise ValueError(f"Wrong size for {path}")
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != source["sha256"]:
            raise ValueError(f"SHA-256 mismatch for {path}")


def download(part, source):
    # Resume interrupted transfers, including the multi-GB GEBCO archive.
    for attempt in range(6):
        offset = part.stat().st_size if part.exists() else 0
        if offset >= source["bytes"]:
            return
        result = subprocess.run(
            [
                "curl",
                "--fail",
                "--silent",
                "--show-error",
                "--location",
                "--proto",
                "=https",
                "--connect-timeout",
                "30",
                "--speed-limit",
                "1024",
                "--speed-time",
                "90",
                "--continue-at",
                "-",
                "--output",
                str(part),
                source["url"],
            ],
            check=False,
        )
        if result.returncode == 0:
            return
        if result.returncode in (22, 33) or attempt == 5:
            result.check_returncode()


def fetch(path, source, cache=None, check=False):
    if path.is_absolute() or ".." in path.parts:
        raise ValueError(path)
    if path.exists() or check:
        verify(path, source)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_name(path.name + ".part")
    if cache:
        shutil.copyfile(cache / path, part)
    else:
        download(part, source)
    try:
        verify(part, source)
    except ValueError:
        part.unlink()
        raise
    part.rename(path)
    print("OK", path, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--cache", type=Path, help="Use an existing collection instead of the network"
    )
    mode.add_argument("--check", action="store_true", help="Check existing files only")
    args = parser.parse_args()
    sources = json.loads(MANIFEST.read_text())
    with ThreadPoolExecutor(max_workers=4) as pool:
        tasks = [
            pool.submit(fetch, Path(p), s, args.cache, args.check)
            for p, s in sources.items()
        ]
        for task in tasks:
            task.result()
    print(f"Verified {len(sources)} sources")
