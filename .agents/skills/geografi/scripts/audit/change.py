"""Match large changes to the reviewed events in these five videos only."""

import sys
from pathlib import Path

from scene import read, write

PEAKS = [
    1,
    77,
    217,
    497,
    562,
    630,
    700,
    913,
    955,
    1025,
    1233,
    1270,
    1360,
    1377,
    1419,
    1457,
    1630,
    2080,
    2128,
    2179,
    432,
    29,
    45,
    478,
    1050,
    1431,
    1540,
    2340,
    372,
    441,
    728,
    777,
    1573,
    63,
    197,
    501,
    598,
    888,
    1097,
    1186,
    1399,
    2382,
]
classes = [
    """kamera|Mendekati lokasi dari peta benua.
kamera|Melewati awan sebelum titik tujuan.
ganti|Pulau menjadi interior kantor setelah gerak mendekat.
pan|Geser melintasi antrean.
pan|Kembali ke wajah presiden.
lapisan|Pose dibekukan dengan simbol jeda dan tepi gelap.
ganti|Kabur radial mengantar kembali ke pulau.
kamera|Masuk ke detail jalan dan permukiman.
kamera|Kembali ke tampak pulau dengan empat lencana.
lapisan|Stempel merah muncul besar lalu mengecil.
potong|Dari waktu tempuh ke polisi dan mobil.
kamera|Perlihatkan mobil di belakang polisi.
ganti|Kabur mengantar ke landasan.
kamera|Susuri daerah landasan.
kamera|Tambah pesawat sambil mengubah skala.
kamera|Pesawat bergeser saat pembanding populasi tiba.
kamera|Beralih dari perjalanan ke titik pulau.
potong|Titik pada laut berganti foto daratan.
potong|Foto dataran berganti foto batuan.
ganti|Kabur radial kembali ke pulau dan penanda dekade.""",
    """kamera|Dari hitungan pada gugus ke wilayah merah.""",
    """lapisan|Warna mengisi wilayah pertama.
lapisan|Warna kedua dan batas merevisi peta.
kamera|Panel persentase keluar lewat tepi atas.
ganti|Bingkai miring keluar dan tampak danau dekat.
bingkai|Lensa naik menutup peta.
bingkai|Lensa turun membuka peta badai.
lapisan|Judul masuk lagi di atas kelompok.""",
    """bingkai|Peta kertas masuk dari bawah.
bingkai|Kertas keluar miring untuk membuka peta.
lapisan|Pertanyaan besar masuk kembali.
kamera|Geser dari istilah ke cakupan negara.
ganti|Percakapan menghilang dan peta bahasa mengambil alih.""",
    """ganti|Peralihan bidang datar ke globe dengan titik yang sama.
potong|Dari globe ke pulau dan bendera.
potong|Dari kapal ke foto cuaca dan pelaut.
potong|Dari pelaut ke bendera di pulau.
bingkai|Tangan menarik peta lama.
kamera|Mundur dari peta kelas sampai bangku terlihat.
potong|Kelas berganti peta dan bendera.
kamera|Mendekat ke papan yang tertinggal.
potong|Sudut pandang rute kembali ke daratan.""",
]


def changes(pix):
    rows = []
    for v, notes in enumerate(classes, 1):
        groups = []
        for r in pix:
            if int(r["video"]) != v or float(r["ubah20_pct"] or 0) < 35:
                continue
            if not groups or int(r["frame"]) - int(groups[-1][-1]["frame"]) > 4:
                groups.append([])
            groups[-1].append(r)
        for group, note in zip(groups, notes.splitlines(), strict=True):
            peak = max(group, key=lambda r: float(r["ubah20_pct"]))
            kind, observation = note.split("|")
            rows.append(
                dict(
                    video=v,
                    mulai=group[0]["frame"],
                    akhir_eksklusif=int(group[-1]["frame"]) + 1,
                    puncak=peak["frame"],
                    ubah20_pct=peak["ubah20_pct"],
                    jenis=kind,
                    pengamatan=observation,
                )
            )
    if [int(r["puncak"]) for r in rows] != PEAKS:
        raise ValueError("Review changed frames before assigning observations")
    return rows


if __name__ == "__main__":
    out = Path(sys.argv[1])
    write(out / "perubahan.csv", changes(read(out / "piksel.csv")))
