//! Waktu gerak setiap lapisan pada 30 fps. Nomor frame dimulai dari nol.

/// Indeks pose dalam satu ayunan. Pose kelima juga menjadi posisi awal.
pub fn pose(frame: usize, mulai: usize) -> usize {
    let Some(f) = frame.checked_sub(mulai) else {
        return 4;
    };
    (f % 12 / 2).min(4)
}

/// Tinggi mata relatif terhadap bukaan penuh. Pada nol, hanya kelopak yang digambar.
pub fn bukaan(frame: usize, tutup: usize) -> f32 {
    match frame.abs_diff(tutup) {
        0 => 0.,
        1 => 0.38,
        2 => 0.70,
        _ => 1.,
    }
}

/// Tambahan searah gerak, dalam satuan jari-jari mata. Pupil lalu kembali ke sasaran.
pub fn simpangan(frame: usize, berhenti: usize) -> f32 {
    match frame.checked_sub(berhenti) {
        Some(0..=1) => 0.18,
        Some(2..=3) => -0.08,
        _ => 0.,
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn ayunan_dimulai_tepat_pada_aksen_meski_framenya_ganjil() {
        let perubahan: Vec<_> = (101..145)
            .filter(|&f| pose(f, 101) != pose(f - 1, 101))
            .collect();
        assert_eq!(
            perubahan,
            [
                101, 103, 105, 107, 109, 113, 115, 117, 119, 121, 125, 127, 129, 131, 133, 137,
                139, 141, 143
            ]
        );
        assert_eq!(pose(100, 101), pose(112, 101));
        assert_eq!(pose(101, 101), 0);
    }

    #[test]
    fn kedipan_ganda_menyisakan_jeda_terbuka() {
        let tinggi = |f| bukaan(f, 340).min(bukaan(f, 349));
        assert_eq!(
            (337..=343).map(tinggi).collect::<Vec<_>>(),
            [1., 0.70, 0.38, 0., 0.38, 0.70, 1.]
        );
        assert_eq!(
            (330..365).filter(|&f| tinggi(f) == 0.).collect::<Vec<_>>(),
            [340, 349]
        );
        assert!((343..=346).all(|f| tinggi(f) == 1.));
    }

    #[test]
    fn pupil_memantul_sekali_saat_gerak_berhenti() {
        assert_eq!(simpangan(49, 50), 0.);
        assert!(simpangan(50, 50) > 0.);
        assert!(simpangan(52, 50) < 0.);
        assert!(simpangan(52, 50).abs() < simpangan(50, 50));
        assert!((54..110).all(|f| simpangan(f, 50) == 0.));
    }
}
