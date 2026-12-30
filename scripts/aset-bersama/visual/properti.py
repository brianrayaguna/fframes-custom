"""Pasang PNG properti dari pilihan CC0 Bioicons yang dikunci per revisi."""

import argparse
import json
import os
import re
import subprocess
import sys
from hashlib import sha256
from importlib.util import find_spec
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve()
PROOF = Path("licenses/properti")
LIMIT = 1_000_000


def read_source(cache, relative, url, digest):
    if cache is None:
        data = subprocess.check_output(
            [
                "curl",
                "--disable",
                "--proto",
                "=https",
                "--fail",
                "--silent",
                "--show-error",
                "--max-filesize",
                str(LIMIT),
                "--max-time",
                "40",
                "--retry",
                "2",
                url,
            ]
        )
    else:
        source = cache / relative
        if source.resolve() != source or not source.is_file():
            raise ValueError(f"Sumber lokal tidak sah atau hilang: {source}")
        with source.open("rb") as stream:
            data = stream.read(LIMIT + 1)
    if len(data) > LIMIT or sha256(data).hexdigest() != digest:
        raise ValueError(f"Ukuran atau SHA-256 tidak cocok: {relative}")
    return data


def rasterize(data, frame):
    from cairosvg.surface import PNGSurface
    from defusedxml.ElementTree import fromstring

    def reject_external(*args):
        raise ValueError("Rujukan SVG eksternal tidak diizinkan")

    root = fromstring(data, forbid_dtd=True)
    if root.tag != "{http://www.w3.org/2000/svg}svg":
        raise ValueError("Format harus SVG")
    for element in root.iter():
        if element.tag.split("}")[-1] in {"script", "image", "foreignObject"}:
            raise ValueError("Elemen SVG tidak diizinkan")
        if "@import" in (element.text or "").lower():
            raise ValueError("Impor CSS ke SVG tidak diizinkan")
        for key, value in element.attrib.items():
            name = key.split("}")[-1].lower()
            if re.fullmatch("on[a-z]+", name) or (
                name == "href" and not value.startswith("#")
            ):
                raise ValueError(
                    "Atribut aktif atau tautan SVG eksternal tidak diizinkan"
                )

    # Sebagian ilustrasi kecil berada di atas halaman A4 yang kosong.
    if frame:
        data = re.sub(rb'viewBox="[^"]+"', f'viewBox="{frame}"'.encode(), data, count=1)
    _, _, w, h = map(float, (frame or root.attrib["viewBox"]).split())
    scale = 1536 / max(w, h)
    return PNGSurface.convert(
        bytestring=data,
        output_width=round(w * scale),
        output_height=round(h * scale),
        url_fetcher=reject_external,
    )


def prepare(root, cache):
    manifest = json.loads(HERE.with_name("bioicons.json").read_text())
    revision = manifest["commit"]
    if not re.fullmatch("[0-9a-f]{40}", revision):
        raise ValueError("Revisi Bioicons harus dikunci")
    base = f"duerrsimon/bioicons/{revision}/static/icons/"
    remote = f"https://raw.githubusercontent.com/{base}"
    outputs = {}

    def source(name, upstream, digest):
        filename = PROOF / name
        origin = cache or (root if (root / filename).exists() else None)
        outputs[filename] = read_source(
            origin, filename, remote + quote(upstream), digest
        )
        return outputs[filename]

    index = source("indeks.json.bin", "icons.json", manifest["index_sha256"])
    approved = {
        f"{row['category']}/{row['author'].replace(' ', '_')}/{row['name']}.svg": row
        for row in json.loads(index)
        if row["license"] == "cc-0"
    }
    pack = {}
    for slug, item in manifest["icons"].items():
        original = item["file"]
        if not re.fullmatch("[a-z0-9-]+", slug) or original not in approved:
            raise ValueError(
                f"Nama tidak sah atau lisensi CC0 belum terkonfirmasi: {slug}"
            )
        info = approved[original]
        asset = f"cc-0/{original}"
        svg = source(f"{slug}.svg.bin", asset, item["sha256"])
        dest = Path(f"ready/properti/{slug}.png")
        png = rasterize(svg, item.get("frame"))
        outputs[dest] = png
        pack[dest.as_posix()] = {
            "id": f"properti-{slug}",
            "kind": "visual",
            "usage": item["usage"],
            "tags": item["tags"],
            "license": "CC0 1.0",
            "source": f"Bioicons · {info['author']} · {info['name']}",
            "page": f"https://github.com/duerrsimon/bioicons/blob/{revision}/static/icons/{quote(asset)}",
            "generator": "visual/properti.py",
            "sha256": sha256(png).hexdigest(),
            "source_sha256": item["sha256"],
        }
    outputs[Path("licenses/packs/visual.json")] = (
        json.dumps(pack, ensure_ascii=False, indent=2) + "\n"
    ).encode()
    return outputs


def install(root, outputs):
    pending = []
    for relative, data in outputs.items():
        dest = root / relative
        if dest.resolve() != dest:
            raise ValueError(f"Tujuan berupa tautan simbolis: {dest}")
        if not dest.exists():
            pending.append((dest, data))
        elif (
            not dest.is_file()
            or dest.stat().st_size != len(data)
            or dest.read_bytes() != data
        ):
            raise ValueError(f"Berkas berbeda sudah ada, pemasangan dibatalkan: {dest}")
    for dest, data in pending:
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("xb") as stream:
            stream.write(data)
    print(
        f"{sum(p.suffix == '.png' for p in outputs)} PNG CC0 · {len(pending)} berkas baru"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Folder koleksi tujuan")
    parser.add_argument(
        "--cache", type=Path, help="Pulihkan dari koleksi lain tanpa jaringan"
    )
    args = parser.parse_args()
    # Pakai lingkungan milik repositori bila dipanggil lewat Python sistem.
    if Path("/opt/homebrew/lib").is_dir():
        os.environ.setdefault("DYLD_FALLBACK_LIBRARY_PATH", "/opt/homebrew/lib")
    if not find_spec("cairosvg"):
        venv = (HERE.parent / "../../../projects/aset-bersama/.venv").resolve()
        if not (venv / "bin/python").is_file() or Path(sys.prefix) == venv:
            parser.error(
                "Jalankan dengan Python dari lingkungan aset bersama (CairoSVG)."
            )
        python = str(venv / "bin/python")
        os.execv(python, [python, str(HERE), *sys.argv[1:]])
    root = args.root.resolve()
    try:
        install(root, prepare(root, args.cache.resolve() if args.cache else None))
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
