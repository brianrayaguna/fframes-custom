//! Rumus gerak hasil pengukuran video acuan 60 fps. Semua waktu dalam detik.

/// Satu frame acuan.
pub const F: f32 = 1.0 / 60.0;
/// Tinggi terendah saat pose diganti: perubahan besar, sedang, dan ringan.
pub const BESAR: f32 = 0.59;
pub const SEDANG: f32 = 0.80;
pub const RINGAN: f32 = 0.90;

/// Bagian waktu yang sudah lewat antara `a` dan `b`, 0..1.
pub fn u(t: f32, a: f32, b: f32) -> f32 {
    ((t - a) / (b - a)).clamp(0.0, 1.0)
}

/// Lambat di awal dan akhir, untuk kamera.
pub fn halus(t: f32, a: f32, b: f32) -> f32 {
    let x = u(t, a, b);
    x * x * (3.0 - 2.0 * x)
}

pub fn antara(a: f32, b: f32, x: f32) -> f32 {
    a + (b - a) * x
}

/// Ganti pose: turun lurus 6 frame, tukar gambar, naik lurus 6 frame. Tanpa pegas.
/// Pose baru mulai lebih tinggi daripada titik terendah pose lama.
pub fn gepeng(t: f32, saat: f32, dalam: f32) -> f32 {
    let d = 6.0 * F;
    if t < saat - d || t >= saat + d {
        1.0
    } else if t < saat {
        antara(1.0, dalam, (t - saat + d) / d)
    } else {
        antara(1.0 - (1.0 - dalam) * 0.5, 1.0, (t - saat) / d)
    }
}

/// Benda atau teks muncul: tinggi 0 ke 1, lurus, 9 frame.
pub fn muncul(t: f32, saat: f32) -> f32 {
    u(t, saat, saat + 9.0 * F)
}

/// Tertawa atau bicara heboh: seluruh tubuh naik-turun 4,6 kali per detik.
pub fn guncang(t: f32, tinggi: f32) -> f32 {
    -(t * 4.6 * std::f32::consts::TAU).sin().max(-0.6) * tinggi
}

/// Nomor gambar untuk gerak berulang: berganti tiap 7 frame.
pub fn langkah(t: f32) -> i32 {
    (t / (7.0 * F) + 0.001).floor() as i32
}

/// Keluar cepat, sampai pelan.
pub fn cepat(t: f32, a: f32, b: f32) -> f32 {
    1.0 - (1.0 - u(t, a, b)).powi(3)
}

/// Lewat sedikit dari tujuan lalu kembali, untuk benda yang mendarat. `x` berjalan 0..1.
pub fn pantul(x: f32) -> f32 {
    if x <= 0.0 {
        return 0.0;
    }
    if x >= 1.0 {
        return 1.0;
    }
    1.0 - (-6.5 * x).exp() * (x * 11.0).cos() * (1.0 - x)
}

/// Guncangan kamera yang mereda dalam 0,45 detik: tambahan sudut miring dan tinggi.
pub fn getar(t: f32, saat: f32, kuat: f32) -> (f32, f32) {
    let u = t - saat;
    if !(0.0..0.45).contains(&u) {
        return (0.0, 0.0);
    }
    let k = (1.0 - u / 0.45).powi(2) * kuat;
    ((u * 71.0).sin() * k, (u * 93.0 + 1.0).cos() * k)
}

/// Angka acak tetap 0..1.
pub fn acak(n: i32) -> f32 {
    let x = (n as f32 * 12.9898).sin() * 43758.547;
    x - x.floor()
}

#[cfg(test)]
mod uji {
    use super::*;

    #[test]
    fn ganti_pose_mengikuti_acuan() {
        assert_eq!(gepeng(1.0 - 0.11, 1.0, BESAR), 1.0);
        assert!((gepeng(1.0 - F, 1.0, BESAR) - 0.658).abs() < 0.01);
        assert!((gepeng(1.0, 1.0, BESAR) - 0.795).abs() < 0.001);
        assert_eq!(gepeng(1.101, 1.0, BESAR), 1.0);
    }

    #[test]
    fn tidak_pernah_melebihi_tinggi_asli() {
        for i in 0..200 {
            let k = gepeng(i as f32 * 0.01, 1.0, SEDANG);
            assert!((SEDANG..=1.0).contains(&k));
        }
    }

    #[test]
    fn pantul_mulai_nol_dan_berakhir_tepat() {
        assert_eq!((pantul(0.0), pantul(1.0)), (0.0, 1.0));
        assert!((0..100).any(|i| pantul(i as f32 / 100.0) > 1.02));
    }
}
