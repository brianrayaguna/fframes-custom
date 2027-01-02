"""Setelan episode yang dipakai oleh generator dan pemeriksa."""
import json
from pathlib import Path
import re

PROFIL = json.loads(Path(__file__).with_name("profil.json").read_text(encoding="utf-8"))
EKSPOR = {"portrait": (1440, 2560), "landscape": (2560, 1440)}


def ekspor_terakhir(akar: Path) -> tuple[int, Path | None]:
    """Nomor terbesar milik proyek ini, termasuk sesudah v99."""
    folder = akar / "output"
    pola = re.compile(re.escape(akar.name) + r"-v([0-9]+)\.mp4")
    versi = ((int(m[1]), p) for p in folder.glob("*.mp4") if (m := pola.fullmatch(p.name)) and p.is_file())
    return max(versi, default=(0, None))


def modul_rust():
    """Modul mandiri untuk proyek Rust yang menyertakan audio/produksi.rs lewat #[path]."""
    baris = [
        "// Dibuat dari profil.json. Jalankan python3 scripts/aset-bersama/kontrak.py setelah menyuntingnya.",
        "/// Profil produksi untuk episode bernarasi.",
        "#[derive(Clone, Copy)]",
        "pub enum Profil {",
        *(f"    {nama.title()}," for nama in PROFIL),
        "}", "", "impl Profil {",
    ]
    for kunci, tipe, arti in (("fps", "usize", "Jumlah frame per detik."),
                              ("narasi_lufs", "f32", "Kenyaringan narasi sebelum dicampur.")):
        baris += [f"    /// {arti}", f"    pub const fn {kunci}(self) -> {tipe} {{", "        match self {"]
        for nama, aturan in PROFIL.items():
            nilai = aturan[kunci] if tipe == "usize" else float(aturan[kunci])
            baris.append(f"            Self::{nama.title()} => {nilai},")
        baris += ["        }", "    }"]
    return "\n".join([*baris, "}", ""])


if __name__ == "__main__":
    Path(__file__).with_name("profil.rs").write_text(modul_rust(), encoding="utf-8")
