"""Bangun katalog luring dari folder koleksi. Jalur lama tetap didukung."""

import json
from pathlib import Path

from katalog.indeks import KINDS, TOOLS, credit, inspect, projects, save, write

GROUPS = {
    "Pilihan": [
        "output/aset-bersama-v02.mp4",
        "output/karakter.png",
        "media/java-bali.jpg",
        "maps/sentinel-2/bali-4096.jpg",
        "maps/open-aerial-map/nusa-penida.png",
        "maps/elevation/bali-hillshade.png",
    ],
    "Karakter": ["characters/**/*.svg"],
    "Ilustrasi": ["illustrations/*.svg"],
    "Tekstur": [
        "textures/*.svg",
        "textures/paper/*Color.jpg",
        "textures/polyhaven/*.jpg",
        "langit/*.jpg",
        "langit/hdri/*.hdr",
    ],
    "Peta": ["maps/**/*." + ext for ext in ("zip", "tif", "jpg", "png", "gz")],
    "Font": ["fonts/*.ttf"],
    "Bendera": ["flags/**/*.svg"],
    "Ikon": ["icons/**/*.svg"],
    "PNG": ["ready/*.png"],
    "Hypoverum": ["hypoverum/ekspresi.png", "hypoverum/raut.png"]
    + [
        f"hypoverum/film/{name}.png" for name in ("atasan", "gugup", "kurir", "teguran")
    ],
    "Model": ["models/**/*.glb"],
}


def build(root, assets=None):
    assets, errors = inspect(root) if assets is None else (assets, [])
    projects(root, assets)
    groups = {"Pilihan": [], **{group: [] for group in KINDS.values()}}
    for group, patterns in GROUPS.items():
        groups[group] = sorted(
            file.relative_to(root).as_posix()
            for pattern in patterns
            for file in root.glob(pattern)
            if file.is_file() and not file.is_symlink()
        )
    audio, visual = {}, {}
    credits = [
        "# Audio koleksi bersama",
        "",
        "Salin kredit yang sesuai ke deskripsi video. Catat perubahan pada setiap lagu.",
    ]
    for path, info in assets.items():
        groups[KINDS[info["kind"]]].append(path)
        card = (
            dict(info, credit_text=credit(info))
            if info.get("credit") and info["status"] == "siap"
            else info
        )
        (visual if info["kind"] == "visual" else audio)[path] = card
        if path in audio and info.get("credit") and info["status"] == "siap":
            credits.extend(
                ["", f"## {Path(path).stem}", "", info["usage"], "", credit(info)]
            )
    groups = {name: files for name, files in groups.items() if files}
    template = (TOOLS / "catalog.html").read_text()
    index = json.dumps(
        {"files": groups, "audio": audio, "visual": visual},
        ensure_ascii=False,
        allow_nan=False,
    ).replace("<", r"\u003c")
    if template.count("ASSET_INDEX") != 1:
        raise ValueError("Templat katalog tidak memiliki satu tempat data")
    write(root / "katalog.html", template.replace("ASSET_INDEX", index))
    write(root / "licenses/audio.md", "\n".join(credits) + "\n")
    if not errors or not (root / "licenses/aset.json").exists():
        save(root / "licenses/aset.json", assets)
    print({name: len(files) for name, files in groups.items()})
    return errors


if __name__ == "__main__":
    for error in build(Path.cwd()):
        print(error)
