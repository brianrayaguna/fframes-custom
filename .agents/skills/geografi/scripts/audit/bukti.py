"""Build a local gallery of selected original frames with optional measurements."""

import json
import sys
from pathlib import Path

import cv2 as cv
from scene import read


def gallery(root):
    entries = {}

    def item(v, f):
        key = (int(v), int(f))
        return entries.setdefault(
            key, dict(video=int(v), frame=int(f), title=[], notes=[], boxes=[])
        )

    for r in read(root / "fokus.csv"):
        o = item(r["video"], r["frame"])
        o["title"].append(r["bagian"] + " · " + r["subjek"])
        o["notes"].append(r["arahan"])
    for r in read(root / "perubahan.csv"):
        for frame, stage in [
            (int(r["mulai"]) - 1, "Sebelum"),
            (int(r["puncak"]), "Puncak"),
            (int(r["akhir_eksklusif"]), "Sesudah"),
        ]:
            o = item(r["video"], frame)
            o["title"].append(stage + " · " + r["jenis"])
            o["notes"].append(r["pengamatan"])
    for v, f in enumerate([14, 909, 222, 867, 162], 1):
        o = item(v, f)
        o["title"].append("Caption")
        o["notes"].append("Bandingkan bentuk huruf dengan tekstur di belakangnya.")
    for source in ["fokus", "rincian", "huruf", "warna", "pita"]:
        for r in read(root / (source + ".csv")):
            key = int(r["video"]), int(r["frame"])
            if source == "pita" and (
                key not in entries
                or "Caption" not in entries[key]["title"]
                or not int(r["x1"])
            ):
                continue
            o = item(*key)
            if not o["title"]:
                o["title"].append("Detail")
            if source == "huruf":
                x, y, w, h = [int(r[k]) for k in ("x", "y", "lebar", "tinggi")]
                name = "Tinta · " + r["sampel"] + " " + r["warna_inti"]
            elif source == "warna":
                x, y, w, h = int(r["x"]) - 10, int(r["y"]) - 10, 21, 21
                name = r["bidang"] + " " + r["hex_median"]
            else:
                x, y, end, bottom = [int(r[k]) for k in ("x0", "y0", "x1", "y1")]
                w, h = end - x, bottom - y
                if source == "fokus":
                    name = "Perkiraan fokus · " + r["subjek"]
                elif source == "pita":
                    name = "Kandidat teks"
                else:
                    name = r["subjek"] + " · " + r["bagian"] + " (" + r["metode"] + ")"
            o["boxes"].append([name, x, y, w, h])
    return [entries[k] for k in sorted(entries)]


def build(root, paths):
    out = root / "bukti"
    out.mkdir(exist_ok=True)
    entries = gallery(root)
    for v, path in enumerate(paths, 1):
        video = cv.VideoCapture(path, cv.CAP_FFMPEG)
        for o in entries:
            if o["video"] != v:
                continue
            frame = o["frame"]
            video.set(cv.CAP_PROP_POS_FRAMES, frame)
            ok, img = video.read()
            if (
                not ok
                or video.get(cv.CAP_PROP_POS_FRAMES) != frame + 1
                or img.shape != (1920, 1080, 3)
            ):
                raise ValueError((v, frame))
            if not cv.imwrite(str(out / f"{v}-{frame}.png"), img):
                raise OSError(out)
        video.release()
    template = Path(__file__).with_name("bukti.html").read_text()
    (out / "index.html").write_text(
        template.replace("/*FRAMES*/", json.dumps(entries).replace("<", r"\u003c"))
    )
    print(len(entries), "gambar lokal")


if __name__ == "__main__":
    if len(sys.argv) != 7:
        raise SystemExit("bukti.py RESEARCH VIDEO1 VIDEO2 VIDEO3 VIDEO4 VIDEO5")
    build(Path(sys.argv[1]), sys.argv[2:])
