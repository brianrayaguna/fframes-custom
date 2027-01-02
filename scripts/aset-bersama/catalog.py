"""Bangun katalog luring dari folder koleksi. Jalur lama tetap didukung."""

import csv
import json
from pathlib import Path

from katalog.indeks import KINDS, TOOLS, credit, digest, inspect, projects, save, write
from katalog.profil import profile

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
        "textures/paper/*.jpg",
        "textures/polyhaven/*.jpg",
        "langit/*.jpg",
        "langit/hdri/*.hdr",
    ],
    "Peta": ["maps/**/*." + ext for ext in ("zip", "tif", "jpg", "png", "gz")],
    "Font": ["fonts/*.ttf"],
    "Bendera": ["flags/**/*.svg"],
    "Ikon": ["icons/**/*.svg"],
    "PNG": ["ready/*.png"],
    "Hypoverum": ["hypoverum/*.png", "hypoverum/film/*.png"],
    "Model": ["models/**/*.glb", "manusia-cc0/3dobjs/base.obj"],
}


def groups_for(root, assets):
    root = root.resolve()
    groups = {"Pilihan": [], **{group: [] for group in KINDS.values()}}
    for group, patterns in GROUPS.items():
        groups[group] = sorted(
            file.relative_to(root).as_posix()
            for pattern in patterns
            for file in root.glob(pattern)
            if file.is_file() and file.resolve() == file
        )
    for path, info in assets.items():
        groups[KINDS[info["kind"]]].append(path)
    return {name: files for name, files in groups.items() if files}


def catalog_details(root, groups, assets):
    inventory = root / "licenses/inventory.csv"
    checked = {}
    if inventory.is_file():
        with inventory.open(encoding="utf-8") as stream:
            checked = {row["path"]: row for row in csv.DictReader(stream)}
    details = {}
    icons = {}
    for path in dict.fromkeys(p for files in groups.values() for p in files):
        info = assets.get(path, {})
        row = checked.get(path, {})
        stat = (root / path).stat()
        data = {"profile": profile(path, info)}
        if (
            row.get("mtime_ns") == str(stat.st_mtime_ns)
            and row.get("bytes") == str(stat.st_size)
            and (
                not info
                or (info["status"] == "siap" and row["sha256"] == info["sha256"])
            )
        ):
            data.update(quality=row["quality"], detail=row["detail"])
        if row.get("source") and not info:
            data.update(source=row["source"], page="licenses/README.md")
        if path.startswith("icons/"):
            first = icons.setdefault(digest(root / path), path)
            if first != path:
                details[first].setdefault("aliases", []).append(path)
                continue
        details[path] = data
    if icons:
        groups["Ikon"] = list(icons.values())
    return details


def build(root, assets=None):
    assets, errors = inspect(root) if assets is None else (assets, [])
    projects(root, assets)
    groups = groups_for(root, assets)
    details = catalog_details(root, groups, assets)
    audio, visual = {}, {}
    credits = [
        "# Audio koleksi bersama",
        "",
        "Salin kredit yang sesuai ke deskripsi video. Catat perubahan pada setiap lagu.",
    ]
    for path, info in assets.items():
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
    template = (TOOLS / "catalog.html").read_text()
    index = json.dumps(
        {"files": groups, "audio": audio, "visual": visual, "details": details},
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
