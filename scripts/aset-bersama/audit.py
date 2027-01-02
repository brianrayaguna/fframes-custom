"""Validate the local collection and produce a reusable integrity manifest."""

import csv
import gzip
import hashlib
import json
import subprocess
import wave
import zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

import numpy as np
import rasterio as rio
from fontTools.ttLib import TTFont
from katalog.indeks import audio_format, verified
from katalog.mutu import audio, glb, origin, raster
from katalog.profil import profile
from PIL import Image

Image.MAX_IMAGE_PIXELS = 500_000_000
files = sorted(
    p
    for root in [
        "maps",
        "audio",
        "fonts",
        "flags",
        "icons",
        "textures",
        "characters",
        "illustrations",
        "ready",
        "media",
        "models",
        "langit",
        "hypoverum",
        "manusia-cc0",
        "output",
    ]
    for p in Path(root).rglob("*")
    if p.is_file()
    and p.name != ".DS_Store"
    and (root != "output" or p.name == "karakter.png")
)
assets = verified(Path.cwd())
problems = []
index = []
for f in files:
    suffix = f.suffix
    quality, detail = "lulus", ""
    if f.resolve() != f.absolute():
        raise ValueError(f"Tautan di koleksi: {f}")
    if suffix == ".glb":
        detail = glb(f)
    if suffix == ".hdr":
        subprocess.run(["magick", "-regard-warnings", str(f), "null:"], check=True)
    if suffix in {".json", ".mhskel", ".mhw"}:
        json.loads(f.read_text())
    if suffix == ".npz":
        with np.load(f, allow_pickle=False) as archive:
            assert archive.files and all(archive[k].size for k in archive.files), f
    if suffix == ".obj":
        lines = f.read_text().splitlines()
        assert any(l.startswith("v ") for l in lines) and any(
            l.startswith("f ") for l in lines
        ), f
    if suffix == ".target":
        for line in f.read_text().splitlines():
            if line.strip() and not line.startswith("#"):
                i, x, y, z = line.split()
                assert int(i) >= 0 and all(np.isfinite(float(v)) for v in (x, y, z)), f
    if suffix in (".wav", ".mp3"):
        quality, detail = audio(f)
    if suffix not in {
        ".glb",
        ".hdr",
        ".obj",
        ".target",
        ".wav",
        ".mp3",
        ".svg",
        ".zip",
        ".ttf",
        ".gz",
        ".tif",
        ".jpg",
        ".png",
        ".npz",
        ".mhskel",
        ".mhw",
    }:
        quality = "belum"
    assert f.stat().st_size > 0 and suffix != ".part", f
    if suffix == ".svg":
        assert ET.parse(f).getroot().tag.endswith("svg"), f
    if suffix == ".zip":
        with zipfile.ZipFile(f) as z:
            assert z.testzip() is None, f
            if f.parent.name == "natural-earth":
                assert any(n.endswith(".shp") for n in z.namelist())
    if suffix == ".ttf":
        ft = TTFont(f)
        assert ft.getBestCmap().get(65) and ft["name"].getBestFamilyName()
        if "Variable" not in f.stem:
            assert "fvar" not in ft
    if suffix == ".wav":
        audio_format(f)
        with wave.open(str(f)) as src:
            width, channels = src.getsampwidth(), src.getnchannels()
            assert (
                src.getnframes() > 0
                and len(src.readframes(src.getnframes()))
                == width * channels * src.getnframes()
            )
    if suffix == ".gz":
        with gzip.open(f) as stream:
            assert len(stream.read()) == 3601 * 3601 * 2
    if suffix == ".tif":
        with rio.open(f) as ds:
            assert ds.crs and ds.width > 10000
            for _, window in ds.block_windows(1):
                ds.read(window=window)
    if suffix in (".jpg", ".png"):
        with Image.open(f) as im:
            if "21600x21600" in f.name:
                assert im.size == (21600, 21600)
            detail = f"{im.width} × {im.height} px"
            if "blue-marble" in f.parts:
                im.verify()
            else:
                im.load()
                quality, detail = raster(f, im)
        if "blue-marble" in f.parts:
            subprocess.run(
                [
                    "magick",
                    "-regard-warnings",
                    "-define",
                    "jpeg:size=1200x1200",
                    str(f),
                    "null:",
                ],
                check=True,
            )
    with f.open("rb") as stream:
        checksum = hashlib.file_digest(stream, "sha256").hexdigest()
    info = assets.get(str(f), {})
    stat = f.stat()
    if quality == "perbaiki":
        problems.append(f"{f} · {detail}")
    index.append(
        (
            str(f),
            stat.st_size,
            checksum,
            stat.st_mtime_ns,
            profile(str(f), info),
            quality,
            detail,
            origin(f, info),
        )
    )
with open("licenses/inventory.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(
        [
            "path",
            "bytes",
            "sha256",
            "mtime_ns",
            "profile",
            "quality",
            "detail",
            "source",
        ]
    )
    w.writerows(index)
print("Inventaris", len(files), Counter(row[5] for row in index))
if problems:
    raise SystemExit("\n".join(problems))
