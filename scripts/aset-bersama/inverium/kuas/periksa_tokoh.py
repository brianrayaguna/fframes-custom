"""Periksa umpan tokoh: panjang lengan, sendi tanpa garis potong, dan beda siluet.
python3 periksa_tokoh.py folder_umpan [nama ...]"""
import glob, itertools, json, math, os, sys
import cv2, numpy as np
SENDI = ("upperarm01.L", "upperarm01.R", "lowerarm01.L", "lowerarm01.R", "wrist.L", "wrist.R", "neck01")

def lengan(d):
    """Selisih terbesar panjang lengan kiri dan kanan dalam persen."""
    a, b = d["lengan"]["L"], d["lengan"]["R"]; return max(abs(x - y) / max(x, y) for x, y in zip([*a, sum(a)], [*b, sum(b)])) * 100
def potongan(umpan, n, d, r=.16):
    """Garis potong pada kulit di sekitar sendi: lompatan normal tanpa lompatan jarak. Kulit yang menyatu memberi nol."""
    baca = lambda j: cv2.cvtColor(cv2.imread(f"{umpan}/{n}_{j}.png", -1), cv2.COLOR_BGRA2RGBA).astype(np.float32) / 65535
    i, N, Z = baca("id"), baca("normal")[..., :3] * 2 - 1, baca("jarak")[..., 0] * 24; kulit = (np.rint(i[..., 0] * 20) == 1) & (i[..., 3] > .5); k = cv2.erode(kulit.astype(np.uint8), np.ones((7, 7))) > 0
    lompat = lambda A, t: np.maximum(np.abs(np.diff(A, axis=0, prepend=A[:1])), 0) if t else np.abs(np.diff(A, axis=1, prepend=A[:, :1]))
    bn = np.maximum(lompat(N, 1).max(2), lompat(N, 0).max(2)); bz = np.maximum(lompat(Z, 1), lompat(Z, 0)); bz = cv2.dilate(bz, np.ones((7, 7))); o = {}
    for s in SENDI:
        x, y = d["sendi2d"][s]; R = d["u"] * r; h, w = k.shape; yy, xx = np.ogrid[:h, :w]; m = k & ((xx - x) ** 2 + (yy - y) ** 2 < R * R) & (bz < .08)
        if s.startswith("wrist"):   # celah antarjari bukan sambungan: buang piksel yang lebih dekat ke ruas jari daripada ke pergelangan
            for n_, q in d["sendi2d"].items():
                if n_.startswith("finger") and n_.endswith(s[-2:]): m &= (xx - q[0]) ** 2 + (yy - q[1]) ** 2 > (xx - x) ** 2 + (yy - y) ** 2
        if m.sum() > 200: o[s] = float((bn[m] > .5).mean() * 100)
    return o
def bentuk(umpan, n):
    """Siluet disamakan tinggi dan pusatnya, 256 x 256."""
    m = (cv2.imread(f"{umpan}/{n}_id.png", -1)[..., 3] > 32000).astype(np.uint8); ys, xs = np.where(m); q = m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; s = 250 / max(q.shape); q = cv2.resize(q, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); o = np.zeros((256, 256), np.uint8); y, x = (256 - q.shape[0]) // 2, (256 - q.shape[1]) // 2; o[y:y + q.shape[0], x:x + q.shape[1]] = q; return o > 0
if __name__ == "__main__":
    U = sys.argv[1]; gagal = 0; diperiksa = 0
    for f in sorted(glob.glob(U + "/*_id.png")):
        n = os.path.basename(f)[:-7]
        if sys.argv[2:] and n not in sys.argv[2:]: continue
        d = json.load(open(f"{U}/{n}.json"))
        if "lengan" not in d: continue
        a, p = lengan(d), potongan(U, n, d)
        if not p:
            print(f"GAGAL {n}: tidak ada sendi yang dapat diukur")
            gagal += 1
            continue
        diperiksa += 1
        buruk = {s: round(v, 2) for s, v in p.items() if v > .5}; gagal += a >= 5 or bool(buruk); print(f"{'GAGAL' if a >= 5 or buruk else 'lulus'} {n}: selisih lengan {a:.3f}%, sendi diperiksa {len(p)}, garis potong {buruk or 0}")
    if not diperiksa: sys.exit("Tidak ada tokoh dengan data lengan dan sendi yang dapat diukur")
    B = {os.path.basename(f)[:-7]: bentuk(U, os.path.basename(f)[:-7]) for f in glob.glob(U + "/badan_*_id.png")}
    for a, b in itertools.combinations(sorted(B), 2): x = (B[a] & B[b]).sum() / (B[a] | B[b]).sum(); gagal += x > .75; print(f"{'GAGAL' if x > .75 else 'lulus'} siluet {a} / {b}: tumpang tindih {x:.2f}")
    sys.exit(bool(gagal))
