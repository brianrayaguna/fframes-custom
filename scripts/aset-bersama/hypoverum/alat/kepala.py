"""Bentuk lokal dalam satuan jari-jari. Sumbu y positif mengarah ke depan muka."""


def bentuk_kepala(x, y, z):
    """Beri isi pada pipi, lalu bentuk rahang dan ujung dagu di bawah pelipis."""
    if z >= 0:
        return x, y, z
    t = -z
    # Turunan di pelipis nol. Dua pipi memiliki puncak yang sedikit berbeda.
    pipi = 16 * t * t * (1 - t) ** 2
    dagu = t ** 3
    lebar = 1 + (0.025 - 0.018 * x) * pipi - 0.015 * dagu
    return (x * lebar - 0.038 * dagu,
            y * (1 - 0.08 * dagu) + 0.057 * dagu,
            z + 0.031 * dagu)
