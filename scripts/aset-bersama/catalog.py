import json
from pathlib import Path

assets = {
    "Pilihan": [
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
    "Peta": [
        "maps/**/*.zip",
        "maps/**/*.tif",
        "maps/**/*.jpg",
        "maps/**/*.png",
        "maps/**/*.gz",
    ],
    "Font": ["fonts/*.ttf"],
    "Musik": ["audio/music/*.mp3", "audio/music/*.wav"],
    "Efek": ["audio/sfx/*.mp3", "audio/sfx/*.wav", "audio/tambahan/*"],
    "Suasana": ["audio/ambience/*.mp3", "audio/ambience/*.wav"],
    "Bendera": ["flags/**/*.svg"],
    "Ikon": ["icons/**/*.svg"],
    "PNG": ["ready/*.png"],
}
data = {
    k: sorted(str(f) for pattern in pats for f in Path(".").glob(pattern))
    for k, pats in assets.items()
}
assert all(data.values()) and len(data["Pilihan"]) == 5
# Hanya lembar pilihan dan pose dari contoh dua tokoh yang masuk koleksi.
hypoverum = [
    str(path)
    for path in map(Path, (
        "hypoverum/ekspresi.png",
        "hypoverum/film/atasan.png",
        "hypoverum/film/gugup.png",
        "hypoverum/film/kurir.png",
        "hypoverum/film/teguran.png",
        "hypoverum/raut.png",
    ))
    if path.is_file()
]
if hypoverum:
    data["Hypoverum"] = hypoverum
models = sorted(str(f) for f in Path("models").glob("**/*.glb"))
if models:
    data["Model"] = models
demo = Path("output/aset-bersama-v02.mp4")
if demo.exists():
    data["Pilihan"].insert(0, str(demo))

sources = json.loads(Path("licenses/sources.json").read_text())
audio = {path: info for path, info in sources.items() if path.startswith("audio/")}
synth = {
    "bubble": "Ilustrasi air · Dua gelembung",
    "cash-register": "Transaksi · Mesin kasir",
    "chime": "Penanda · Hasil perbandingan",
    "egg-splat": "Komedi · Telur pecah",
    "flyby": "Gerak · Lintasan ilustratif",
    "impact": "Penekanan · Benturan bas",
    "paper-flip": "Kartografi · Pergantian halaman",
    "pencil": "Kartografi · Arsiran berulang",
    "pop": "Penanda · Objek muncul",
    "punch": "Komedi · Pukulan",
    "record-scratch": "Komedi · Interupsi",
    "splash": "Ilustrasi air · Percikan",
    "stamp": "Dokumen · Stempel",
    "sword-clash": "Sejarah · Benturan pedang",
    "thunder": "Cuaca · Guntur",
    "tick": "Penanda · Langkah hitungan",
    "whoosh-long": "Kamera · Perpindahan jauh",
    "whoosh-short": "Kamera · Gerak cepat",
    "zoom-in": "Kamera · Mendekat",
    "zoom-out": "Kamera · Menjauh",
    "sea": "Pesisir · Ombak ilustratif",
    "ship": "Pelayaran · Mesin dan ombak menyatu",
    "storm": "Cuaca · Badai ilustratif",
}
for path in data["Efek"] + data["Suasana"]:
    if path.endswith(".wav") and path not in audio:
        audio[path] = {"usage": synth.get(Path(path).stem, "Efek lokal")}

tambahan = {
    "api": "Suasana · Api unggun",
    "bawah-air": "Suasana · Bawah air",
    "bendera": "Benda · Bendera berkibar",
    "cangkang": "Benda · Cangkang udang beradu",
    "dentum": "Penekanan · Tumbukan rendah",
    "derit": "Benda · Kayu berderit",
    "dingin": "Penanda · Suhu turun",
    "garam": "Benda · Butiran garam",
    "gemertak": "Benda · Gemertak",
    "gemuruh": "Alam · Gemuruh",
    "guntur": "Cuaca · Guntur",
    "hujan-atap": "Cuaca · Hujan di atap",
    "isi-air": "Benda · Air dituang",
    "kabin": "Penerbangan · Dalam kabin pesawat",
    "kain": "Benda · Kain bergerak",
    "kapur": "Benda · Kapur di papan tulis",
    "kayu": "Benda · Ketukan kayu",
    "kembang-api": "Benda · Kembang api",
    "ketik": "Dokumen · Tombol mesin tik",
    "lintas": "Penerbangan · Pesawat melintas dekat",
    "lintas-jauh": "Penerbangan · Pesawat melintas jauh",
    "lumpur": "Benda · Langkah di lumpur",
    "malam": "Suasana · Malam di desa",
    "mesin": "Penerbangan · Mesin pesawat baling-baling",
    "nyala": "Benda · Lampu menyala",
    "padam": "Benda · Lampu padam",
    "padi": "Alam · Gesekan padi",
    "payung": "Benda · Payung dibuka",
    "ping": "Penanda · Sonar",
    "tetes": "Alam · Tetes air",
    "tonggeret": "Suasana · Tonggeret",
}
for path in data["Efek"]:
    if path.startswith("audio/tambahan/"):
        audio[path] = {"usage": tambahan.get(Path(path).stem, "Efek tambahan")}
        if path.endswith(".mp3"):
            audio[path] |= {
                "license": "CC0 1.0",
                "page": "licenses/tambahan.md",
            }

credits = [
    "# Audio koleksi bersama",
    "",
    "Salin kredit musik ke deskripsi video. Sertakan tautan sumber dan lisensi.",
    "Jelaskan perubahan seperti pemotongan, pengaturan volume dan pencampuran.",
    "",
    (
        "[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · "
        "[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)"
    ),
]
for path, info in audio.items():
    if "credit" not in info:
        continue
    credits.extend(
        [
            "",
            f"## {Path(path).stem}",
            "",
            info["usage"],
            "",
            info["credit"],
            "",
            f"{info['page']} · {info['license']}",
        ]
    )
Path("licenses/audio.md").write_text("\n".join(credits) + "\n")
template = Path(__file__).with_name("catalog.html").read_text()
index = json.dumps({"files": data, "audio": audio}, ensure_ascii=False).replace(
    "<", r"\u003c"
)
Path("katalog.html").write_text(template.replace("ASSET_INDEX", index))
print({k: len(v) for k, v in data.items()})
