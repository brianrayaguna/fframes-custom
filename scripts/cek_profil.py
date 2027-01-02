#!/usr/bin/env python3
"""Periksa konsistensi panduan profil, tautan, tabel, fon baku, dan gerak.rs."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
AGENTS = ROOT / ".agents"
FONTS = ROOT / "projects/aset-bersama/fonts"
TOOLS = ROOT / "scripts/aset-bersama"
sys.path.insert(0, str(TOOLS))
from kontrak import PROFIL, modul_rust


def slug(heading: str) -> str:
    h = heading.strip().lower()
    h = re.sub(r"[`*_~]", "", h)
    h = re.sub(r"[^\w\s-]", "", h, flags=re.UNICODE)
    return re.sub(r"\s+", "-", h)


def headings(path: Path) -> set[str]:
    out = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^#{1,6}\s+(.+)$", line)
        if m:
            out.add(slug(m.group(1)))
    return out


def check_markdown() -> list[str]:
    errors: list[str] = []
    cache: dict[Path, set[str]] = {}
    docs = [ROOT / "AGENTS.md", ROOT / "README.md", TOOLS / "README.md"]
    docs.extend(AGENTS.rglob("*.md"))
    docs.extend((ROOT / "skills/fframes-video").rglob("*.md"))
    docs.extend(TOOLS.glob("*/README.md"))
    docs.append(ROOT / "research/perender/README.md")
    for md in sorted(docs):
        lines = md.read_text(encoding="utf-8").splitlines()
        rel = md.relative_to(ROOT)
        for i, line in enumerate(lines, 1):
            for m in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", line):
                raw = m.group(1)
                if raw.startswith(("http://", "https://", "mailto:")):
                    continue
                path_part, _, anc = raw.partition("#")
                target = md if not path_part else (md.parent / path_part).resolve()
                # Katalog lokal baru ada setelah koleksi dipulihkan.
                if target == ROOT / "projects/aset-bersama/katalog.html":
                    continue
                if not target.exists():
                    errors.append(f"{rel}:{i}: tautan tidak ditemukan: {raw}")
                    continue
                if anc:
                    if target not in cache:
                        cache[target] = headings(target)
                    if anc not in cache[target]:
                        errors.append(f"{rel}:{i}: anchor tidak ditemukan: {raw}")
        for i in range(1, len(lines) - 1):
            if lines[i].strip() == "" and lines[i - 1].startswith("|") and lines[i + 1].startswith("|"):
                if i + 2 < len(lines) and re.match(r"^\|\s*[-:]+", lines[i + 2]):
                    continue
                errors.append(f"{rel}:{i + 1}: baris kosong memutus tabel Markdown")
    return errors


def check_metadata_and_fonts() -> list[str]:
    errors: list[str] = []
    router = (ROOT / "AGENTS.md").read_text()
    if len(router.encode("utf-8")) > 32 * 1024:
        errors.append("AGENTS.md melewati 32 KiB. Pindahkan rincian teknis ke panduan terkait.")
    if (TOOLS / "profil.rs").read_text() != modul_rust():
        errors.append("profil.rs berbeda dari profil.json. Jalankan python3 scripts/aset-bersama/kontrak.py")
    guides = {s.parent.name for s in AGENTS.glob("skills/*/SKILL.md")}
    if guides != set(PROFIL):
        errors.append(f"Profil yang berbeda antara panduan dan profil.json: {sorted(guides ^ set(PROFIL))}")
    for name in sorted(guides & set(PROFIL)):
        folder = AGENTS / "skills" / name
        skill = (folder / "SKILL.md").read_text()
        if not skill.startswith(f"---\nname: {name}\n") or not re.search(r"^description: .+", skill, re.M):
            errors.append(f"{name}: periksa nama dan deskripsi SKILL.md")
        if f"(.agents/skills/{name}/SKILL.md)" not in router:
            errors.append(f"AGENTS.md: tautan profil {name} tidak ditemukan")
        yaml = folder / "agents/openai.yaml"
        if not yaml.is_file():
            errors.append(f"{name}: agents/openai.yaml tidak ditemukan")
            continue
        text = yaml.read_text()
        if f'display_name: "{name.title()}"' not in text or f"profil {name}" not in text:
            errors.append(f"{name}: nama atau perintah awal di openai.yaml tidak sesuai")
        if any(f"${profile}" in text for profile in PROFIL):
            errors.append(f"{yaml.relative_to(ROOT)}: sintaks $profil lama masih dipakai")
    for aturan in PROFIL.values():
        for font in aturan["fon"]:
            if FONTS.is_dir() and not (FONTS / font).is_file():
                errors.append(f"projects/aset-bersama/fonts/{font}: berkas fon tidak ditemukan")
    return errors


def check_tables() -> list[str]:
    """Bandingkan angka yang dibaca tim dengan setelan aktual, termasuk dua target LUFS."""
    errors = []
    for path in (AGENTS / "bersama/produksi.md", TOOLS / "audio/README.md"):
        rows = [list(map(str.strip, line.strip("|").split("|"))) for line in path.read_text().splitlines()
                if line.startswith("|")]
        for name, spec in PROFIL.items():
            matches = [r for r in rows if r[0] == name.title() and len(r) == 7]
            if len(matches) != 1:
                errors.append(f"{path.relative_to(ROOT)}: periksa baris {name}")
                continue
            row = matches[0]
            try:
                if path.name == "produksi.md":
                    formats = ["9:16" if f == "portrait" else "16:9" for f in spec["format"]]
                    expected = [" atau ".join(formats), f"{spec['fps']} fps", str(spec["kata"] or "—")]
                    if row[1:4] != expected or re.findall(r"`([^`]+\.ttf)`", row[4]) != spec["fon"]:
                        raise ValueError
                    values = row[5:7]
                else:
                    if int(row[1]) != spec["fps"]:
                        raise ValueError
                    values = [row[2], row[6]]
                levels = [float(v.replace("−", "-").replace(",", ".")) for v in values]
                if levels != [spec["narasi_lufs"], spec["akhir_lufs"]]:
                    raise ValueError
            except ValueError:
                errors.append(f"{path.relative_to(ROOT)}: setelan {name} berbeda dari profil.json")
    return errors


def check_gerak_rs() -> list[str]:
    errors: list[str] = []
    with tempfile.TemporaryDirectory() as tmp:
        for rs in sorted(AGENTS.glob("skills/*/assets/gerak.rs")):
            bin_path = Path(tmp) / f"{rs.parent.parent.name}_gerak"
            comp = subprocess.run(
                ["rustc", "--edition=2024", "--test", str(rs), "-o", str(bin_path)],
                capture_output=True,
                text=True,
            )
            if comp.returncode != 0:
                errors.append(f"{rs.relative_to(ROOT)}: gagal kompilasi:\n{comp.stderr.strip()}")
                continue
            run = subprocess.run([str(bin_path)], capture_output=True, text=True)
            if run.returncode != 0:
                errors.append(f"{rs.relative_to(ROOT)}: uji gagal:\n{run.stdout}{run.stderr}")
    return errors


def main() -> int:
    errors = check_markdown() + check_metadata_and_fonts() + check_tables() + check_gerak_rs()
    if errors:
        for err in errors:
            print(f"GAGAL: {err}", file=sys.stderr)
        return 1
    print("OK: panduan profil, tautan, tabel, fon baku, dan gerak.rs valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
