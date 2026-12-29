"""Dua petugas di loket. Ukuran kamera memakai tinggi satu tokoh sebagai satuan."""
KAIN = ["jas_kurir", "lengan_kurir", "jas_kepala", "lengan_kepala", "celana_jas"]

# Jarak, tinggi, dongak dalam derajat, piksel per tinggi tokoh, batas kiri, kanan, bawah, atas.
KAMERA = {
    "kurir:senang": (1.30, .72, 4, 4800, (-.27, .27, .48, 1.102)),
    "kepala:periksa": (1.20, .72, 5, 4600, (-.30, .30, .48, 1.105)),
    "kepala:teguran": (1.28, .57, 10, 3700, (-.51, .49, .35, 1.145)),
    "kurir:gugup": (1.35, .81, 1, 4350, (-.32, .32, .45, 1.11)),
}

# Pose, cahaya, geseran tinta dalam jari-jari kepala, skala tinta.
AKTING = {
    "kurir": ("kurir:senang", "netral", (-.075, .018), .98),
    "atasan": ("kepala:periksa", "netral", (.018, .040), 1.0),
    "teguran": ("kepala:teguran", "netral", (.06, .015), .98),
    "gugup": ("kurir:gugup", "netral", (-.05, .023), .98),
}

WAJAH = {}
ALAM = []
BENDA = []
