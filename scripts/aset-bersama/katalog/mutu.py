"""Pemeriksaan teknis untuk inventaris produksi. Izin pakai dinilai terpisah."""

import json
import struct
import subprocess

import numpy as np


def glb(path):
    data = path.read_bytes()
    magic, version, length, size, kind = struct.unpack_from("<4sIII4s", data)
    if (magic, version, length, kind) != (b"glTF", 2, len(data), b"JSON"):
        raise ValueError(f"Header GLB rusak: {path}")
    model = json.loads(data[20 : 20 + size])
    length, kind = struct.unpack_from("<I4s", data, 20 + size)
    if kind != b"BIN\0" or len(data) != 28 + size + length:
        raise ValueError(f"Data GLB terpotong: {path}")
    for view in model["bufferViews"]:
        if (
            view["buffer"] != 0
            or view.get("byteOffset", 0) + view["byteLength"] > length
        ):
            raise ValueError(f"Buffer GLB di luar berkas: {path}")
    meshes = model.get("meshes", [])
    animations = model.get("animations", [])
    if path.parent.name == "gerak":
        if not animations or not all(
            a["channels"] and a["samplers"] for a in animations
        ):
            raise ValueError(f"Klip tanpa gerakan: {path}")
    elif not meshes or not all(m["primitives"] for m in meshes):
        raise ValueError(f"Model tanpa geometri: {path}")
    for mesh in meshes:
        for primitive in mesh["primitives"]:
            positions = model["accessors"][primitive["attributes"]["POSITION"]]
            if positions["count"] < 3 or positions["type"] != "VEC3":
                raise ValueError(f"Posisi simpul tidak sah: {path}")
    return f"{len(meshes)} jala, {len(animations)} animasi"


def audio(path):
    data = subprocess.check_output(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-xerror",
            "-i",
            str(path),
            "-map",
            "0:a:0",
            "-f",
            "f32le",
            "-",
        ]
    )
    peak = float(np.max(np.abs(np.frombuffer(data, dtype="<f4"))))
    if not np.isfinite(peak) or peak == 0:
        return "perbaiki", "Sampel kosong atau tidak sah"
    return (
        "perbaiki" if peak >= 1 else "lulus"
    ), f"Puncak sampel {20 * np.log10(peak):.2f} dBFS"


def raster(path, image):
    width, height = image.size
    detail = f"{width} × {height} px"
    if path.parts[0] == "ready":
        if not image.getbbox():
            return "perbaiki", "Gambar kosong"
        if path.parent.name == "properti":
            if max(width, height) < 1536:
                return "perbaiki", detail
        elif width < 1024:
            return "perbaiki", detail
    return "lulus", detail


def origin(path, info):
    if info:
        return info.get("source") or info.get("credit") or info.get("page", "")
    name = path.as_posix()
    if name.startswith(("flags/", "ready/4x3-")):
        return "flag-icons · MIT"
    if name.startswith(("icons/", "ready/outline-", "ready/filled-")):
        return "Tabler Icons · MIT"
    if name.startswith(("characters/flags/", "ready/flags-")):
        return "art.py dan flag-icons · MIT untuk bendera"
    if name.startswith(
        ("characters/", "illustrations/", "textures/", "ready/", "output/")
    ):
        if name.startswith("textures/paper/"):
            return "ambientCG Paper004 · CC0"
        if name.startswith("textures/polyhaven/"):
            return "Poly Haven · CC0"
        return "Ilustrasi lokal · art.py"
    if path.suffix == ".ttf":
        return "Google Fonts · " + path.stem.split("-")[0]
    if name.startswith("hypoverum/"):
        return "Pustaka Hypoverum · Blender dan Skia"
    if name.startswith("manusia-cc0/"):
        return "MakeHuman · CC0 dan data olahan lokal"
    if name.startswith("models/"):
        if path.parent.name in ("tokoh", "gerak"):
            return "Microsoft Rocketbox · MIT"
        if path.parent.name == "karang":
            return "Smithsonian · CC0"
        if path.name == "ikan.glb":
            return "Khronos BarramundiFish · CC0"
        if path.name in ("pesawat.glb", "kain.glb"):
            return "Model lokal"
        return "Lihat licenses/tambahan.md"
    if name.startswith("langit/"):
        return "Poly Haven · CC0"
    if name.startswith("maps/"):
        return path.parts[1] + " · licenses/README.md"
    if name == "media/java-bali.jpg":
        return "Blue Marble · NASA dan Natural Earth"
    return "Lihat licenses/README.md"
