//! Gerak lapisan peta Geoverum. Gunakan nomor frame pada satu garis waktu.

/// Kemajuan gerak dari 0 ke 1. Durasi nol memindahkan objek tepat pada `mulai`.
pub fn kemajuan(frame: usize, mulai: usize, durasi: usize) -> f32 {
    let Some(lewat) = frame.checked_sub(mulai) else {
        return 0.;
    };
    if lewat >= durasi {
        return 1.;
    }
    let t = lewat as f32 / durasi as f32;
    t * t * (3. - 2. * t)
}

/// Sebelum `mulai`, sembunyikan warna wilayah dan lapisan putih.
/// Mulai frame itu, gambar warna wilayah. Pakai hasilnya sebagai opasitas lapisan putih.
pub fn sorotan(frame: usize, mulai: usize, naik: usize, pudar: usize) -> Option<f32> {
    let lewat = frame.checked_sub(mulai)?;
    Some(if lewat < naik {
        kemajuan(lewat, 0, naik)
    } else {
        1. - kemajuan(lewat, naik, pudar)
    })
}

/// Posisi tepi kiri latar baru sebagai bagian dari lebar layar.
/// Nilai 1 menandai tepi kanan dan 0 menandai tepi kiri.
pub fn sapuan(frame: usize, mulai: usize, durasi: usize) -> f32 {
    let Some(lewat) = frame.checked_sub(mulai) else {
        return 1.;
    };
    if lewat >= durasi {
        return 0.;
    }
    // Gunakan titik tengah tiap frame agar garis terlihat sepanjang sapuan.
    1. - (lewat as f32 + 0.5) / durasi as f32
}

/// Hitung naik dari nol. Tampilkan nilai akhir untuk pertama kali pada `jawaban`.
/// Jika jawabannya nol, sembunyikan angka sampai saat itu.
pub fn hitungan(frame: usize, mulai: usize, jawaban: usize, nilai: u32) -> Option<u32> {
    if frame >= jawaban {
        return Some(nilai);
    }
    if frame < mulai || nilai == 0 {
        return None;
    }
    let t = kemajuan(frame, mulai, jawaban - mulai);
    let angka = (nilai as f64 * f64::from(t)).round() as u32;
    Some(angka.min(nilai - 1))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn lintasan_bisa_berjalan_saat_tujuan_masih_tersembunyi() {
        assert_eq!(kemajuan(80, 70, 20), 0.5);
        assert_eq!(sorotan(80, 81, 3, 18), None);
        assert_eq!(sorotan(81, 81, 3, 18), Some(0.));
        assert_eq!(sorotan(84, 81, 3, 18), Some(1.));
        assert_eq!(sorotan(93, 81, 3, 18), Some(0.5));
        assert_eq!(sorotan(102, 81, 3, 18), Some(0.));
    }

    #[test]
    fn potongan_langsung_tidak_menyisakan_kilau() {
        assert_eq!(kemajuan(10, 11, 0), 0.);
        assert_eq!(kemajuan(11, 11, 0), 1.);
        assert_eq!(sorotan(11, 11, 0, 0), Some(0.));
        assert_eq!(sorotan(11, 11, 0, 4), Some(1.));
    }

    #[test]
    fn sapuan_tampak_hanya_selama_jumlah_frame_yang_dipilih() {
        assert_eq!(sapuan(11, 12, 2), 1.);
        assert_eq!(sapuan(12, 12, 2), 0.75);
        assert_eq!(sapuan(13, 12, 2), 0.25);
        assert_eq!(sapuan(14, 12, 2), 0.);
        assert_eq!(sapuan(12, 12, 0), 0.);
    }

    #[test]
    fn pembulatan_tidak_membocorkan_jawaban() {
        assert_eq!(hitungan(9, 10, 44, 5), None);
        assert_eq!(hitungan(27, 10, 44, 5), Some(3));
        assert_eq!(hitungan(43, 10, 44, 5), Some(4));
        assert_eq!(hitungan(44, 10, 44, 5), Some(5));
        assert_eq!(hitungan(55, 10, 44, 5), Some(5));
    }

    #[test]
    fn nilai_nol_atau_tanpa_ancang_ancang_langsung_muncul_pada_kata_jawaban() {
        assert_eq!(hitungan(40, 10, 44, 0), None);
        assert_eq!(hitungan(44, 10, 44, 0), Some(0));
        assert_eq!(hitungan(44, 44, 44, 185), Some(185));
    }
}
