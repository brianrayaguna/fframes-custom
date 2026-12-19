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
    "Tekstur": ["textures/*.svg", "textures/paper/*Color.jpg"],
    "Peta": [
        "maps/**/*.zip",
        "maps/**/*.tif",
        "maps/**/*.jpg",
        "maps/**/*.png",
        "maps/**/*.gz",
    ],
    "Font": ["fonts/*.ttf"],
    "Musik": ["audio/music/*.mp3"],
    "Efek": ["audio/sfx/*.wav"],
    "Suasana": ["audio/ambience/*.wav"],
    "Bendera": ["flags/**/*.svg"],
    "Ikon": ["icons/**/*.svg"],
    "PNG": ["ready/*.png"],
}
data = {
    k: sorted(str(f) for pattern in pats for f in Path(".").glob(pattern))
    for k, pats in assets.items()
}
assert all(data.values()) and len(data["Pilihan"]) == 5
template = Path(__file__).with_name("catalog.html").read_text()
index = json.dumps(data, ensure_ascii=False).replace("<", r"\u003c")
Path("katalog.html").write_text(template.replace("ASSET_INDEX", index))
print({k: len(v) for k, v in data.items()})
