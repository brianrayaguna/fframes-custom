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
    for md in sorted(AGENTS.rglob("*.md")):
        lines = md.read_text(encoding="utf-8").splitlines()
        rel = md.relative_to(ROOT)
        for i, line in enumerate(lines, 1):
            for m in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", line):
                raw = m.group(1)
                if raw.startswith(("http://", "https://", "mailto:")):
                    continue
                path_part, _, anc = raw.partition("#")
                target = md if not path_part else (md.parent / path_part).resolve()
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
    for yaml in sorted(AGENTS.rglob("openai.yaml")):
        text = yaml.read_text(encoding="utf-8")
        if re.search(r"\$(flofarana|geoverum|hypoverum|inverium)\b", text):
            errors.append(f"{yaml.relative_to(ROOT)}: sintaks $profil lama masih dipakai")

    produksi = (AGENTS / "bersama/produksi.md").read_text(encoding="utf-8")
    fonts_needed = sorted(set(re.findall(r"`([A-Za-z0-9_-]+\.ttf)`", produksi)))
    if not fonts_needed:
        errors.append(".agents/bersama/produksi.md: tidak ada fon .ttf baku tercatat")
    elif FONTS.is_dir():
        for font in fonts_needed:
            if not (FONTS / font).is_file():
                errors.append(f"projects/aset-bersama/fonts/{font}: berkas fon tidak ditemukan")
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
    errors = check_markdown() + check_metadata_and_fonts() + check_gerak_rs()
    if errors:
        for err in errors:
            print(f"GAGAL: {err}", file=sys.stderr)
        return 1
    print("OK: panduan profil, tautan, tabel, fon baku, dan gerak.rs valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
