"""Pose tokoh. Dipakai oleh tokoh.py di dalam Blender.

Satuan T, tinggi tokoh = 1: x ke kanan layar, y menjauh dari kamera, z ke atas. Tiap lengan berisi titik
(x, y, z, jari-jari x, jari-jari y) dari bahu ke pergelangan, lalu arah jari, arah punggung tangan, bentuk
tangan (`buka`, `genggam`, `tunjuk`, `telapak`), dan True untuk tangan di kanan layar.
"""
import numpy as np
from bentuk import n

_b = [(-.004, .012, .690, .046, .046), (-.10, -.004, .650, .054, .054)]
BAHU = {-1: _b, 1: [(-x, *r) for x, *r in _b]}  # -1 kiri layar, 1 kanan layar
baris = lambda *q: list(q)


def sikap(muka, lengan, depan=(.12, -1, 0), condong=(0, 0), rapat=1, silang=False):
    """`muka` = arah pandang dan arah atas kepala, `depan` = arah dada, `condong` = geseran dada ke (x, y),
    `rapat` = jarak kaki, `silang` = True jika lengan menyentuh badan selain di bahu.
    Tanpa itu, lengan dan badan ikut melebur di titik sentuhnya."""
    return dict(muka=muka, lengan=lengan, depan=depan, condong=condong, rapat=rapat, silang=silang)


def pegang(p, sumbu, jari, kanan, k):
    """Letak pergelangan supaya benda sepanjang `sumbu` menembus lubang kepalan di titik `p`."""
    y = n(sumbu); x = np.asarray(jari, float); x = n(x - y * (x @ y)); z = np.cross(x, y) * (-1 if kanan else 1)
    return np.asarray(p, float) - k * (x * .42 - z * .12), x, z


POSE = {
    # memeluk badan
    "gigil": sikap(muka=((0.3, -1, 0.02), (0.06, -0.05, 1)), condong=(0, -0.07), rapat=.7, silang=True, lengan={-1: (BAHU[-1] + baris((-.150, -.075, .545, .056, .056), (-.070, -.165, .545, .048, .048), (.015, -.185, .585, .042, .042)), (1, -.05, .35), (0, -1, .25), "telapak", False), 1: (BAHU[1] + baris((.150, -.060, .500, .056, .056), (.080, -.160, .470, .048, .048), (.0, -.185, .490, .042, .042)), (-1, -.05, .30), (0, -1, .2), "telapak", True)}),
    # satu tangan di pinggang, satu melambai
    "hai": sikap(muka=((0.22, -1, 0.42), (0.1, 0.35, 1)), silang=True, lengan={-1: (BAHU[-1] + baris((-.205, -.01, .560, .056, .056), (-.215, -.05, .475, .049, .049), (-.170, -.10, .425, .042, .042)), (.8, -.25, -.35), (-.2, -1, .3), "genggam", False), 1: (BAHU[1] + baris((.215, -.03, .640, .056, .056), (.270, -.05, .735, .049, .049), (.285, -.06, .820, .042, .042)), (.1, 0, 1), (0, 1, 0), "buka", True)}),
    # dua tangan di pinggang
    "bangga": sikap(muka=((0.3, -1, 0.16), (-0.12, 0.16, 1)), condong=(-0.02, 0.05), silang=True, lengan={s: (q + [(s * abs(x), *r) for x, *r in ((.205, -.01, .560, .056, .056), (.220, -.05, .475, .049, .049), (.172, -.10, .425, .042, .042))], (-s * .8, -.25, -.35), (s * .2, -1, .3), "genggam", s > 0) for s, q in ((-1, BAHU[-1]), (1, BAHU[1]))}),
    # dua tangan di pipi
    "pipi": sikap(muka=((0.24, -1, -0.03), (0.08, 0, 1)), condong=(0.0, 0.03), silang=True, lengan={s: (q + [(s * x, *r) for x, *r in ((.185, -.075, .590, .055, .055), (.183, -.158, .680, .046, .046), (.139, -.215, .766, .040, .040))], (-s * .245, -.12, 1), (s * .8, -1, 0), "telapak", s < 0) for s, q in ((-1, BAHU[-1]), (1, BAHU[1]))}),
    # dua tangan di atas kepala
    "hore": sikap(muka=((0.2, -1, 0.1), (-0.1, 0.1, 1)), condong=(0, 0.02), lengan={s: (q[:1] + [(s * x, *r) for x, *r in ((.105, .0, .690, .054, .054), (.200, -.02, .735, .056, .056), (.262, -.03, .840, .049, .049), (.285, -.035, .935, .042, .042))], (s * .2, 0, 1), (0, 1, 0), "buka", s > 0) for s, q in ((-1, BAHU[-1]), (1, BAHU[1]))}),
    # dua lengan menggantung
    "lemas": sikap(muka=((0.22, -1, 0.02), (0.03, 0, 1)), condong=(0, -0.03), silang=True, lengan={s: (q + [(s * x, *r) for x, *r in ((.190, -.01, .530, .055, .055), (.215, -.04, .420, .048, .048), (.215, -.07, .335, .042, .042))], (0, -.12, -1), (s * .5, -1, 0), "telapak", s < 0) for s, q in ((-1, BAHU[-1]), (1, BAHU[1]))}),
    # menunjuk benda di kanan layar, tangan lain di pinggang
    "samping": sikap(muka=((.40, -1, .05), (.05, 0, 1)), silang=True, lengan={-1: (BAHU[-1] + baris((-.205, -.01, .560, .056, .056), (-.220, -.05, .475, .049, .049), (-.172, -.10, .425, .042, .042)), (.8, -.25, -.35), (-.2, -1, .3), "genggam", False), 1: (BAHU[1] + baris((.215, -.03, .600, .056, .056), (.300, -.06, .640, .049, .049), (.375, -.08, .690, .042, .042)), (1, -.10, .35), (0, 0, 1), "tunjuk", True)}),
    # menunjuk ke arah kamera
    "tuding": sikap(muka=((0.06, -1, -0.06), (-0.05, 0, 1)), depan=(0, -1, 0), condong=(0, -0.12), lengan={-1: (BAHU[-1] + baris((-.235, -.05, .600, .056, .056), (-.300, -.13, .685, .049, .049), (-.325, -.19, .790, .042, .042)), (-.1, -.25, 1), (0, 1, .2), "buka", False), 1: (BAHU[1] + baris((.235, -.08, .600, .056, .056), (.300, -.20, .650, .049, .049), (.315, -.26, .745, .042, .042)), (-.05, -.22, 1), (.25, 1, .2), "tunjuk", True)}),
    # satu tangan menutup mulut, satu di pinggang
    "bisik": sikap(muka=((0.3, -1, 0), (-0.16, 0, 1)), depan=(0.18, -1, 0), condong=(-0.05, -0.05), silang=True, lengan={-1: (BAHU[-1] + baris((-.190, -.09, .560, .056, .056), (-.195, -.175, .655, .048, .048), (-.150, -.200, .735, .041, .041)), (.12, -.05, 1), (-1, -.55, 0), "telapak", True), 1: (BAHU[1] + baris((.200, -.01, .555, .056, .056), (.205, -.06, .450, .049, .049), (.165, -.10, .400, .042, .042)), (-.8, -.25, -.3), (.2, -1, .3), "genggam", True)}),
}

# Di loket, arah kepala dan condong dada mengikuti orang di seberang meja.
POSE.update({
    "senang": dict(POSE["bangga"], muka=((-0.10, -1, .03), (-.145, -.02, 1)), condong=(-.02, 0)),
    "periksa": dict(POSE["lemas"], muka=((0, -1, 0), (.016, 0, 1)), condong=(0, -.012)),
    "teguran": dict(POSE["tuding"], muka=((.15, -1, -.03), (-.06, 0, 1)), condong=(0, 0)),
    "gugup": dict(POSE["pipi"], muka=((-0.05, -1, -.03), (-.08, 0, 1)), condong=(0, .02)),
})
