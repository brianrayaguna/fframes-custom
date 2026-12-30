"""Salin ke gambar/daftar.py di proyek uji. Satu kamera untuk membandingkan tumpuan."""
KAIN = ["jas_kurir", "lengan_kurir", "celana_jas", "jas_kepala", "lengan_kepala",
        "seragam", "lengan_seragam", "lab", "lengan_lab", "jubah", "lengan_jubah", "kaki_polos"]
POSE = {
    "diam": ("kurir:periksa", "curiga"),
    "tunjuk": ("kurir:samping", "bicara"),
    "sorak": ("kurir:hore", "girang"),
    "pindah": ("kurir:tumpu", "datar"),
    "ayun": ("kurir:langkah", "datar"),
    "tiba": ("kurir:menapak", "datar"),
    "duduk": ("kurir:duduk", "senyum"),
    "dingin": ("kurir:gigil", "gigil"),
    "atasan": ("kepala:periksa", "angkuh"),
    "seragam": ("perwira:bangga", "senyum"),
    "lab": ("ilmuwan:hai", "senyum"),
    "jubah": ("warga:periksa", "girang"),
}
KAMERA = {nama: (3.2, .52, 0, 1000, (-.48, .52, -.06, 1.16)) for nama, _ in POSE.values()}
WAJAH = {kode: (nama, raut, 0, "netral") for kode, (nama, raut) in POSE.items()}
AKTING = {"bicara": ("kurir:periksa", "netral", (0, .07), .94)}
