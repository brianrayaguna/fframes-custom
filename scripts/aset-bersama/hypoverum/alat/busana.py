"""Potongan baju, celana dan sepatu pada rangka dua tungkai Hypoverum."""
import numpy as np

from bentuk import bagian, goresan_kain, sambung, tabung
from tungkai import MATA_KAKI


# Penampang (z, jari-jari samping, jari-jari depan). Dada dan leher tetap
# di tempat saat panjang pakaian berubah. Sabuk seragam mempersempit pinggang.
_POTONGAN = {
    "jas": ((.515, .132, .113), (.402, .174, .147), (.334, .179, .151), (.304, .165, .140)),
    "seragam": ((.516, .137, .120), (.426, .153, .132), (.388, .150, .130), (.299, .189, .158)),
    "lab": ((.500, .134, .120), (.380, .166, .149), (.278, .184, .162), (.196, .190, .169)),
    "jubah": ((.500, .137, .123), (.380, .171, .155), (.255, .193, .165), (.135, .207, .182)),
    None: ((.500, .134, .120), (.380, .168, .148), (.270, .180, .152), (.195, .158, .130)),
}


def badan(potongan, pindah, depan, kaki):
    """Lebarkan kain panjang di sekitar lutut yang maju atau membuka."""
    profil = [(0, 0, .765, .040, .036), (0, 0, .715, .066, .055), (0, -.002, .62, .100, .085)]
    panjang = potongan in ("lab", "jubah")
    kelim = _POTONGAN[potongan][-1][0]
    if panjang:
        # Saat duduk, pendekkan bagian di bawah pinggang agar kelim tetap di atas sepatu.
        batas = .086 if potongan == "jubah" else .122
        naik = max(0., batas - pindah((0, 0, kelim))[2])
    for z, rx, ry in _POTONGAN[potongan]:
        if panjang and z < .38:
            z += naik * (.38 - z) / (.38 - kelim)
        profil.append((0, -.01, z, rx, ry))
    tubuh = bagian([pindah(q) for q in profil], depan=depan, nu=90)
    if panjang:
        _sampir(tubuh[0][:-2].reshape(90, 72, 3), kaki)
    return tubuh


def _sampir(cincin, kaki):
    """Rentangkan setiap penampang mengelilingi kaki tanpa menggembungkan sisi lainnya."""
    sudut = np.linspace(0, 2 * np.pi, 48, endpoint=False)
    arah = np.stack((np.cos(sudut), np.sin(sudut)))
    xy = cincin[:, :, :2]
    pusat = xy.mean(axis=1)
    z = cincin[:, :, 2].mean(axis=1)
    # Batas luar kain pada tiap arah adalah garis singgung terjauh dari
    # badan, lutut, atau pergelangan. Kain kembali ke betis secara bertahap.
    proyeksi = (xy - pusat[:, None]) @ arah
    batas = proyeksi.max(axis=1)
    for k in kaki.values():
        for sendi, r in ((k.lutut, .093), (k.pergelangan, .078)):
            dz = z - sendi[2]
            ruang = r - np.where(dz > 0, 7., 2.) * dz ** 2
            luar = (sendi[:2] - pusat) @ arah + ruang[:, None]
            # Haluskan pertemuan dua lengkung tanpa memotong volume lutut.
            dekat = np.maximum(0., .042 - np.abs(batas - luar))
            batas = np.maximum(batas, luar) + dekat ** 2 / (4 * .042)
    # Pertahankan arah setiap simpul beserta koordinat teksturnya.
    skala = (batas[:, None] / np.maximum(proyeksi, 1e-9)).min(axis=2)
    xy += (xy - pusat[:, None]) * (skala[:, :, None] - 1.)
    for k in kaki.values():
        x, _, h = k.pergelangan
        if h > MATA_KAKI:
            # Tarikan ke atas paling kuat di tepi kain di depan kaki yang terangkat.
            tarik = np.exp(-((xy[:, :, 0] - x) / .135) ** 2 - ((z[:, None] - z[-1]) / .11) ** 2)
            cincin[:, :, 2] += min(.018, .28 * (h - MATA_KAKI)) * tarik


def _celana(k):
    a, b, c = map(np.asarray, (k.pangkal, k.lutut, k.pergelangan))
    return [(*a, .088, .101), (*(a * .55 + b * .45), .079, .092),
            (*b, .068, .078), (*(b * .53 + c * .47), .063, .071), (*c, .053, .062)]


def _lipatan(lap, ob, s, k):
    """Tarik garis setrika saat lurus. Pada tekukan, letakkan kerut di sisi dalam lutut."""
    a, b, c = map(np.asarray, (k.pangkal, k.lutut, k.pergelangan))
    tepi = [c + (u, -.062, .007 + .007 * (u / .055) ** 2) for u in (-.048, -.024, 0, .024, .048)]
    goresan_kain(lap, f"kelim{s}", ob, tepi, .003, .55)
    tekuk = b - (a + c) / 2
    if np.linalg.norm(tekuk) < .035:
        jejak = [a + (0, -.09, -.02), b + (-s * .015, -.078, .036),
                 b + (-s * .012, -.078, -.024), c + (-s * .018, -.062, .033)]
        goresan_kain(lap, f"setrika{s}", ob, jejak, .0021, .5)
    else:
        sisi = np.sign(tekuk[0]) if abs(tekuk[0]) > .02 else s
        for i, lipat in enumerate((((.056, .002), (.031, .005), (.010, .014), (-.013, .024)),
                                   ((.050, -.009), (.024, -.017), (.005, -.018)))):
            jejak = [b + (-sisi * u, -.066, z) for u, z in lipat]
            goresan_kain(lap, f"lutut{s}_{i}", ob, jejak, .0032 if not i else .0022, .20)


def pakaikan(lap, potongan, depan, kaki, geser, sepatu, kain, titik):
    """Proyeksikan patokan dari tapak yang sama dengan model, termasuk saat kaki terangkat."""
    arah = np.array([depan[0], depan[1], 0.])
    arah /= np.linalg.norm(arah)
    paha = []
    for s, sisi in ((-1, "kiri"), (1, "kanan")):
        k = kaki[s]
        x, y, h = k.pergelangan
        pusat = np.array([x, y, h - MATA_KAKI]) + .008 * arah
        sol = ((.057, .039, .044), (.035, .041, .050), (.015, .039, .056), (0, .036, .055))
        tabung(lap, f"sepatu{s}", [(*(pusat + (0, 0, z)), rx, ry) for z, rx, ry in sol],
               sepatu, arah, pangkat=.79)
        titik[f"tumit_{sisi}"] = pusat - arah * .055
        titik[f"ujung_{sisi}"] = pusat + arah * .055
        titik[f"lutut_{sisi}"] = k.lutut
        if potongan == "jubah":
            tabung(lap, f"kaki{s}", _celana(k), kain, depan)
        else:
            paha.append(bagian(_celana(k), depan=depan))

    if not paha:
        return
    # Panggul dan dua paha membentuk satu permukaan. Jas tetap lepas di atasnya.
    profil = ((.396, .124, .104), (.337, .153, .125), (.295, .163, .134),
              (.248, .134, .113), (.227, .086, .077), (.217, .012, .012))
    pinggul = bagian([(*(geser + (0, 0, z)), rx, ry) for z, rx, ry in profil], depan=depan)
    ob = sambung(lap, "celana", pinggul, paha, kain, k=.006, voxel=.0026)
    # Saat paha mendekati kamera, proyeksi jahitan panggul bisa jatuh di atas lutut.
    if potongan in ("jas", "seragam") and all(k.lutut[2] < k.pangkal[2] - .075 for k in kaki.values()):
        for i, jejak in enumerate((
            [(-.091, -.058, .254), (-.057, -.090, .240), (-.015, -.10, .230), (.037, -.090, .232), (.096, -.05, .248)],
            [(.037, -.094, .333), (.038, -.116, .287), (.038, -.116, .245), (.049, -.094, .234)],
        )):
            goresan_kain(lap, f"jahit{i}", ob, np.asarray(jejak) + geser, .0028, .53)
    if potongan:
        for s, k in kaki.items():
            _lipatan(lap, ob, s, k)
