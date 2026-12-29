//! Ukuran dan titik pijak gambar buatan `alam.py` dan `benda.py`.
use crate::panggung::{Lantai, Lembar};

const fn l(berkas: &'static str, w: f32, h: f32, ax: f32, ay: f32, ppt: f32) -> Lembar {
    Lembar {
        berkas,
        w,
        h,
        ax,
        ay,
        ppt,
    }
}

pub const POHON_HIJAU: Lembar = l("pohon_hijau.png", 2500., 2560., 1250., 2475., 1000.);
pub const POHON_RIMBUN: Lembar = l("pohon_rimbun.png", 2500., 2560., 1250., 2475., 1000.);
pub const POHON_RANTING: Lembar = l("pohon_ranting.png", 2500., 2560., 1250., 2475., 1000.);
/// Salinan kecil berkabut untuk barisan jauh.
pub const JAUH_HIJAU: Lembar = l("pohon_hijau_k.png", 700., 717., 350., 693., 280.);
pub const JAUH_RIMBUN: Lembar = l("pohon_rimbun_k.png", 700., 717., 350., 693., 280.);
pub const LENTERA: Lembar = l("lentera.png", 760., 2000., 384., 1960., 1200.);

pub const TANAH_MALAM: Lantai = Lantai {
    besar: "tanah_malam.jpg",
    kecil: "tanah_malam_k.png",
    sisi: 3000.,
    ppt: 1000.,
    ulang: true,
    kabut: [0.50, 0.68, 0.76, 0.85],
    jarak: (2.5, 16.),
};
pub const TANAH_SIANG: Lantai = Lantai {
    besar: "tanah_siang.jpg",
    kecil: "tanah_siang_k.png",
    sisi: 3000.,
    ppt: 1000.,
    ulang: true,
    kabut: [0.86, 0.86, 0.50, 0.75],
    jarak: (3., 18.),
};
