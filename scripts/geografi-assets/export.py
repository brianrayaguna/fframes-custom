"""Rasterize any library SVG for use in a project's media directory."""

import argparse
import re
from pathlib import Path
from xml.etree import ElementTree as ET

import cairosvg

p = argparse.ArgumentParser()
p.add_argument("source", nargs="+", type=Path)
p.add_argument("--width", type=int, default=1600)
p.add_argument("--out", type=Path, default=Path("ready"))
p.add_argument("--ink", default="#102d46")
a = p.parse_args()
assert re.fullmatch(r"#[A-Fa-f0-9]{6}", a.ink)
a.out.mkdir(parents=True, exist_ok=True)
for f in a.source:
    if not f.resolve().is_relative_to(Path.cwd()) or f.suffix != ".svg":
        raise ValueError(f)
    data = f.read_text().replace("currentColor", a.ink)
    e = ET.fromstring(data)
    w, h = map(float, e.attrib["viewBox"].replace(",", " ").split()[-2:])
    name = "-".join(f.parts[-2:]) + ".png"
    cairosvg.svg2png(
        bytestring=data.encode(),
        write_to=str(a.out / name.replace(".svg.png", ".png")),
        output_width=a.width,
        output_height=round(a.width * h / w),
    )
