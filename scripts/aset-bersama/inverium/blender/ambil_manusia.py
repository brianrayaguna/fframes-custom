"""Unduh manusia dasar MakeHuman (CC0 1.0) ke projects/aset-bersama/manusia-cc0. Aman diulang: berkas yang sudah utuh dilewati."""
import json, os, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
COMMIT = "a8bc2d54ff0ac92e78ff71431b1023eda42bf482"; SUMBER = "makehumancommunity/makehuman"; T = "makehuman/data/targets/"
TUJUAN = os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 4, "projects/aset-bersama/manusia-cc0")
POKOK = ("LICENSE.ASSETS.md", "LICENSE.md", "makehuman/data/3dobjs/base.obj", "makehuman/data/rigs/default.mhskel", "makehuman/data/rigs/default_weights.mhw")
BAGIAN = {"head", "chin", "cheek", "nose", "forehead", "neck", "eyes", "mouth", "ears", "torso", "stomach", "eyebrows"}
def perlu(q):
    if q in POKOK: return True
    if not (q.startswith(T) and q.endswith(".target")): return False
    r = q[len(T):]; return r.startswith(("expression/units/asian/", "expression/units/caucasian/")) or (r.startswith("macrodetails/") and r.count("/") == 1) or r.split("/")[0] in BAGIAN
def ambil(x):
    o = os.path.join(TUJUAN, x["path"].replace("makehuman/data/", "")); os.makedirs(os.path.dirname(o), exist_ok=True)
    if os.path.exists(o) and os.path.getsize(o) == x["size"]: return None
    for _ in range(3):
        try: b = urllib.request.urlopen(f"https://raw.githubusercontent.com/{SUMBER}/{COMMIT}/{x['path']}", timeout=30).read()
        except OSError: continue
        if len(b) == x["size"]:
            with open(o, "wb") as f: f.write(b)
            return None
    return x["path"]
if __name__ == "__main__":
    d = json.load(urllib.request.urlopen(f"https://api.github.com/repos/{SUMBER}/git/trees/{COMMIT}?recursive=1", timeout=60)); L = [x for x in d["tree"] if x["type"] == "blob" and perlu(x["path"])]
    with ThreadPoolExecutor(12) as e: gagal = [x for x in e.map(ambil, L) if x]
    print(len(L), "berkas,", len(gagal), "gagal", *gagal[:5]); sys.exit(bool(gagal))
