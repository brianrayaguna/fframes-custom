"""Validate the local collection and produce a reusable integrity manifest."""

import csv
import gzip
import hashlib
import subprocess
import wave
import zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

import rasterio as rio
from fontTools.ttLib import TTFont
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
    ]
    for p in Path(root).rglob("*")
    if p.is_file()
)
index = []
for f in files:
    suffix = f.suffix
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
        with wave.open(str(f)) as src:
            width, channels = (
                (2, 2) if f.parent.name in ("music", "tambahan") else (3, 1)
            )
            assert (src.getframerate(), src.getsampwidth(), src.getnchannels()) == (
                48000,
                width,
                channels,
            )
            assert (
                src.getnframes() > 0
                and len(src.readframes(src.getnframes()))
                == width * channels * src.getnframes()
            )
    if suffix == ".mp3":
        subprocess.run(
            ["ffmpeg", "-v", "error", "-xerror", "-i", str(f), "-f", "null", "-"],
            check=True,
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
            if "ready" in f.parts:
                assert im.getbbox(), f
            else:
                im.verify()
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
    index.append((str(f), f.stat().st_size, checksum))
with open("licenses/inventory.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(["path", "bytes", "sha256"])
    w.writerows(index)
print("Verified", len(files), Counter(f.parts[0] for f in files))
