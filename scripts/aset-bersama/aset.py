"""Kelola koleksi aset dan salinan per episode, tanpa mengubah mesin fframes."""

import argparse
import shutil
import subprocess
import sys
import wave
from pathlib import Path

from catalog import build, groups_for
from katalog import arsip
from katalog.indeks import (
    FORMATS,
    LICENSES,
    ROOT,
    audio_format,
    check_id,
    child,
    credit,
    digest,
    has_origin,
    inspect,
    read,
    save,
    verified,
)
from katalog.profil import PROFILES, profile, publish


def episode_folder(root, name):
    path = Path(name)
    if not path.is_absolute():
        path = root.parent / name
    if (
        not path.is_dir()
        or path.is_symlink()
        or path.resolve().is_relative_to(root)
        or path.resolve().is_relative_to(root.with_name("aset-profil"))
    ):
        raise ValueError(f"Proyek tidak ditemukan atau tidak valid: {path}")
    return path.resolve()


def prepare(project):
    for folder in ("media", "film", "gambar", "suara", "sumber", "tinjauan", "output"):
        child(project, folder).mkdir(exist_ok=True)
    register = child(project, "aset.json")
    if not register.exists():
        save(register, {})


def use(root, project, ids, changes, folder):
    assets = verified(root)
    by_id = {info["id"]: (name, info) for name, info in assets.items()}
    register = child(project, "aset.json")
    entries = read(register)
    # Seluruh permintaan diperiksa sebelum menyalin berkas pertama.
    pending = {}
    for id_ in ids:
        if id_ not in by_id:
            raise ValueError(f"ID tidak ditemukan: {id_}")
        key, info = by_id[id_]
        credit(info)
        name = f"{folder}/{Path(key).name}"
        dest = child(project, name)
        if dest.exists() and digest(dest) != info["sha256"]:
            raise ValueError(f"Salinan proyek berbeda: {dest}")
        if name in pending and pending[name] != key:
            raise ValueError(f"Nama bertabrakan: {name}")
        previous = entries.get(id_, {})
        if previous and (
            previous.get("sha256") != info["sha256"] or previous.get("file") != name
        ):
            raise ValueError(f"Entri proyek berbeda: {id_}")
        pending[name] = key
        entries[id_] = {
            k: info[k]
            for k in ("id", "credit", "page", "license", "source", "status", "sha256", "accent")
            if k in info
        }
        entries[id_].update(
            file=name, origin=key, changes=changes or previous.get("changes", "")
        )
    for name, key in pending.items():
        dest = child(project, name)
        if not dest.exists():
            dest.parent.mkdir(exist_ok=True)
            with (root / key).open("rb") as src, dest.open("xb") as out:
                shutil.copyfileobj(src, out)
        if digest(dest) != assets[key]["sha256"]:
            raise ValueError(f"Gagal menyalin {dest}")
    save(register, entries)
    build(root, assets)
    print(f"{len(pending)} aset di {project.name}")


def credits(project):
    register = child(project, "aset.json")
    if not register.is_file():
        raise ValueError("Belum ada daftar aset proyek")
    result = []
    for entry in read(register).values():
        if digest(child(project, entry["file"])) != entry["sha256"]:
            raise ValueError(f"Salinan berubah: {entry['file']}")
        line = credit(entry)
        if entry.get("credit") or entry.get("license") == "CC BY 4.0":
            if entry.get("changes"):
                line += f" · {entry['changes']}"
            elif entry["license"] == "CC BY 4.0":
                line += " · [Isi perubahan jika ada]"
            result.append(line)
    print(
        "\n\n".join(dict.fromkeys(result))
        or "Tidak ada kredit wajib dalam daftar aset ini."
    )


def add(root, args):
    assets = verified(root)
    id_ = check_id(args.id)
    file = args.berkas.resolve(strict=True)
    ext = file.suffix.lower()
    if ext not in FORMATS:
        raise ValueError("Pilih berkas .mp3 atau .wav")
    data = {
        "id": id_,
        "kind": args.jenis,
        "license": args.lisensi,
        "usage": args.guna.strip(),
        "source": args.sumber.strip(),
        "tags": args.tag,
        "sha256": digest(file),
    }
    if args.lisensi != "Orisinal":
        data["page"] = data["source"]
    if args.kredit:
        data["credit"] = args.kredit.strip()
    if not has_origin(data) or not data["usage"]:
        raise ValueError("Lengkapi kegunaan, sumber https dan kredit jika diwajibkan")
    if any(i["sha256"] == data["sha256"] or i["id"] == id_ for i in assets.values()):
        raise ValueError("Isi atau ID sudah ada")
    duration = audio_format(file)["duration"]
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-nostdin",
            "-protocol_whitelist",
            "file",
            "-f",
            ext[1:],
            "-i",
            str(file),
            "-map",
            "0:a:0",
            "-f",
            "null",
            "-",
        ],
        check=True,
    )
    if args.aksen is not None:
        if not 0 <= args.aksen < duration:
            raise ValueError("Aksen di luar durasi")
        data["accent"] = args.aksen
    if args.bpm is not None:
        if not 0 < args.bpm < 1000:
            raise ValueError("BPM tidak valid")
        data["bpm"] = args.bpm
    if args.loop:
        data["loop"] = True
    path = f"audio/{args.jenis}/{id_}{ext}"
    out = child(root, path)
    out.parent.mkdir(parents=True, exist_ok=True)
    pack = child(root, "licenses/packs/impor.json")
    imports = read(pack)
    with file.open("rb") as src, out.open("xb") as dest:
        shutil.copyfileobj(src, dest)
    if digest(out) != data["sha256"]:
        raise ValueError(f"Berkas berubah saat disalin: {file}")
    imports[path] = data
    save(pack, imports)
    build(root)
    print(id_)


def cli():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="Lokasi koleksi")
    cmds = parser.add_subparsers(dest="cmd", required=True)
    cmds.add_parser("katalog", help="Perbarui HTML, JSON dan kredit")
    cmds.add_parser("profil", help="Perbarui tautan khusus tiap profil")
    check = cmds.add_parser("cek", help="Periksa checksum, duplikasi dan sumber")
    check.add_argument(
        "--ketat",
        action="store_true",
        help="Gagal juga bila ada sumber yang perlu ditinjau",
    )
    search = cmds.add_parser("cari", help="Cari ID siap pakai")
    search.add_argument("teks", nargs="?", default="")
    search.add_argument("--profil", choices=(*PROFILES, "bersama"))
    for cmd in ("siapkan", "kredit", "pakai"):
        p = cmds.add_parser(cmd)
        p.add_argument("proyek")
        if cmd == "pakai":
            p.add_argument("id", nargs="+")
            p.add_argument("--folder", choices=("media", "film"), default="media")
            p.add_argument("--perubahan")
    p = cmds.add_parser(
        "tambah", help="Impor audio lokal sesudah memeriksa izin dan sumber"
    )
    p.add_argument("berkas", type=Path)
    p.add_argument("--id", required=True)
    p.add_argument("--jenis", choices=["music", "sfx", "ambience"], required=True)
    p.add_argument("--guna", required=True)
    p.add_argument("--tag", action="append", default=[])
    p.add_argument("--lisensi", choices=LICENSES, required=True)
    p.add_argument("--sumber", required=True)
    p.add_argument("--kredit")
    p.add_argument("--aksen", type=float)
    p.add_argument("--bpm", type=float)
    p.add_argument("--loop", action="store_true")
    for cmd in ("cadangkan", "periksa-cadangan", "pulihkan"):
        p = cmds.add_parser(cmd)
        p.add_argument("cadangan", type=Path)
        if cmd == "periksa-cadangan":
            p.add_argument(
                "--bandingkan",
                action="store_true",
                help="Bandingkan dengan koleksi saat ini",
            )
        if cmd == "pulihkan":
            p.add_argument("tujuan", type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    if args.cmd == "katalog":
        errors = build(root)
        if errors:
            raise ValueError("\n".join(errors))
    elif args.cmd == "profil":
        assets = verified(root)
        groups = groups_for(root, assets)
        print(publish(root, (p for paths in groups.values() for p in paths), assets))
    elif args.cmd == "cek":
        assets, errors = inspect(root)
        review = [k for k, v in assets.items() if v["status"] != "siap"]
        print(f"{len(assets)} aset terkelola, {len(review)} perlu ditinjau")
        for item in review:
            print("Tinjau", item)
        if errors or (args.ketat and review):
            raise ValueError("\n".join(errors) or "Ada sumber yang belum lengkap")
    elif args.cmd == "cari":
        for path, item in verified(root).items():
            if args.profil and profile(path, item) != args.profil:
                continue
            if (
                item["status"] == "siap"
                and args.teks.casefold()
                in " ".join([item["id"], item["usage"], *item["tags"]]).casefold()
            ):
                print(item["id"], item["license"], item["usage"], sep=" · ")
    elif args.cmd == "tambah":
        add(root, args)
    elif args.cmd == "cadangkan":
        print(arsip.transfer(root, args.cadangan), "berkas dicadangkan")
    elif args.cmd == "periksa-cadangan":
        expected = arsip.verify(args.cadangan)
        if args.bandingkan:
            current = arsip.snapshot(root, collection=True)
            different = sorted(
                k
                for k in current.keys() | expected.keys()
                if current.get(k) != expected.get(k)
            )
            if different:
                raise ValueError(
                    f"{len(different)} berkas berbeda dengan koleksi saat ini\n"
                    + "\n".join(different[:15])
                )
        print(len(expected), "berkas cocok")
    elif args.cmd == "pulihkan":
        print(
            arsip.transfer(args.cadangan, args.tujuan, restore=True),
            "berkas dipulihkan",
        )
    else:
        project = episode_folder(root, args.proyek)
        if args.cmd == "siapkan":
            prepare(project)
        if args.cmd == "pakai":
            use(root, project, args.id, args.perubahan, args.folder)
        if args.cmd == "kredit":
            credits(project)


if __name__ == "__main__":
    try:
        cli()
    except (
        OSError,
        ValueError,
        EOFError,
        wave.Error,
        subprocess.CalledProcessError,
    ) as exc:
        sys.exit(f"Gagal: {exc}")
