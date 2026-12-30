"""Tumpuan dalam satuan T. Kiri dan kanan mengikuti layar. Lantai berada di z = 0."""
from dataclasses import dataclass
import math

Titik = tuple[float, float, float]
PAHA, BETIS = .149, .128
PINGGUL, MATA_KAKI = .310, .034


@dataclass(frozen=True)
class Pijak:
    """Titik di bawah pergelangan. Arah tekuk dalam derajat, positif ke kanan dari depan."""
    x: float
    y: float = 0.
    z: float = 0.
    arah: float = 0.


@dataclass(frozen=True)
class Tungkai:
    pangkal: Titik
    lutut: Titik
    pergelangan: Titik


def _lutut(p, q, arah):
    """Perpotongan dua bola pada bidang tekuk. Jaga sisi lutut saat kaki hampir lurus."""
    jarak = math.dist(p, q)
    if not abs(PAHA - BETIS) < jarak < PAHA + BETIS:
        raise ValueError("Pergelangan di luar jangkauan paha dan betis")
    sumbu = tuple((b - a) / jarak for a, b in zip(p, q))
    sudut = math.radians(arah)
    depan = (math.sin(sudut), -math.cos(sudut), 0.)
    sejajar = sum(a * b for a, b in zip(depan, sumbu))
    tekuk = tuple(a - sejajar * b for a, b in zip(depan, sumbu))
    panjang = math.hypot(*tekuk)
    if panjang < 1e-6:
        raise ValueError("Arah tekuk sejajar dengan tungkai")
    sepanjang = (PAHA ** 2 - BETIS ** 2 + jarak ** 2) / (2 * jarak)
    keluar = math.sqrt(max(0., PAHA ** 2 - sepanjang ** 2)) / panjang
    return tuple(a + sepanjang * b + keluar * c for a, b, c in zip(p, sumbu, tekuk))


@dataclass(frozen=True)
class Tumpuan:
    """Kedua pijakan tetap di ruang adegan saat panggul dan dada berpindah."""
    kiri: Pijak
    kanan: Pijak
    geser: Titik = (0., 0., 0.)

    @classmethod
    def berdiri(cls, rapat=1.):
        return cls(Pijak(-.094 * rapat), Pijak(.094 * rapat))

    def hitung(self, lebar=.160):
        """Turunkan panggul seperlunya agar dua telapak terjangkau tanpa meregangkan ruas."""
        x, y, z = self.geser
        sisi = {-1: self.kiri, 1: self.kanan}
        if lebar <= 0 or not all(map(math.isfinite, (*self.geser, lebar))):
            raise ValueError("Ukuran atau letak panggul tidak sah")
        for s, kaki in sisi.items():
            if kaki.z < 0 or not all(map(math.isfinite, (kaki.x, kaki.y, kaki.z, kaki.arah))):
                raise ValueError("Letak atau arah pijakan tidak sah")
            datar = math.hypot(kaki.x - x - s * lebar / 2, kaki.y - y)
            jangkauan = PAHA + BETIS - .0001
            if datar >= jangkauan:
                raise ValueError("Langkah terlalu lebar untuk panjang tungkai")
            tinggi = math.sqrt(jangkauan ** 2 - datar ** 2)
            z = min(z, kaki.z + MATA_KAKI + tinggi - PINGGUL)
        hasil = {}
        for s, kaki in sisi.items():
            p = (x + s * lebar / 2, y, PINGGUL + z)
            q = (kaki.x, kaki.y, MATA_KAKI + kaki.z)
            if p[2] <= q[2]:
                raise ValueError("Letakkan panggul di atas pergelangan")
            hasil[s] = Tungkai(p, _lutut(p, q, kaki.arah), q)
        return (x, y, z), hasil
