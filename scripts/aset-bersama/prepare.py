import shutil
import tarfile
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

for family, weights in [
    ("Inter", [500, 600, 700, 800]),
    ("Montserrat", [600, 700, 800, 900]),
    ("SourceSerif4", [400, 700]),
]:
    for w in weights:
        font = TTFont("fonts/" + family + "-Variable.ttf", recalcTimestamp=False)
        loc = {ax.axisTag: ax.defaultValue for ax in font["fvar"].axes}
        loc["wght"] = w
        instantiateVariableFont(font, loc, inplace=True, updateFontNames=True)
        name = {
            400: "Regular",
            500: "Medium",
            600: "SemiBold",
            700: "Bold",
            800: "ExtraBold",
            900: "Black",
        }[w]
        f = Path(f"fonts/{family}-{name}.ttf")
        font.save(f)
        print(
            f, font["name"].getBestFamilyName(), font["OS/2"].usWeightClass, flush=True
        )
        if (family, w) in [("Inter", 600), ("Montserrat", 800), ("SourceSerif4", 700)]:
            shutil.copyfile(f, "media/" + f.name)


def put(f, data):
    f = Path(f)
    if f.is_absolute() or ".." in f.parts:
        raise ValueError(f)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_bytes(data)


with ZipFile(".cache/flags-pinned.zip") as z:
    for f in z.namelist():
        if "/flags/" in f and f.endswith(".svg"):
            put("flags/" + f.split("/flags/")[1], z.read(f))
    put("licenses/flag-icons-MIT.txt", z.read(z.namelist()[0] + "LICENSE"))
with tarfile.open(".cache/tabler.tgz") as t:
    for m in t:
        if not m.isfile():
            continue
        if m.name.startswith(
            ("package/icons/filled/", "package/icons/outline/")
        ) and m.name.endswith(".svg"):
            put(m.name[8:], t.extractfile(m).read())
        if m.name == "package/LICENSE":
            put("licenses/tabler-MIT.txt", t.extractfile(m).read())
with ZipFile(".cache/Paper004.zip") as z:
    for f in z.namelist():
        if f.endswith(".jpg"):
            put("textures/paper/" + f, z.read(f))
for p in ["flags", "icons"]:
    print(p, Counter(x.parent.name for x in Path(p).rglob("*.svg")))

with ZipFile("maps/gebco/GEBCO_2026.zip") as z:
    put("licenses/GEBCO-2026.pdf", z.read("GEBCO_Grid_terms_of_use.pdf"))
