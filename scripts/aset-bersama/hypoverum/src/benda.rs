//! Ukuran dan titik pijak gambar buatan `alam.py` dan `benda.py`.
use crate::panggung::{Dinding, Lantai, Lembar};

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

/// Latar dan perabot buatan `ruang.py` dan `benda.py`.
pub const DINDING_KANTOR: Lembar = l("dinding_kantor.png", 3200., 2200., 1600., 2200., 1000.);
pub const FASAD_KREM: Lembar = l("fasad_krem.png", 1700., 3000., 850., 2960., 1000.);
pub const FASAD_BATA: Lembar = l("fasad_bata.png", 1700., 3000., 850., 2960., 1000.);
pub const FASAD_BIRU: Lembar = l("fasad_biru.png", 1700., 3000., 850., 2960., 1000.);
pub const PILAR: Lembar = l("pilar.png", 700., 2600., 350., 2560., 1000.);
pub const TIRAI: Lembar = l("tirai.png", 900., 2600., 450., 2560., 1000.);
pub const BATANG_GELAP: [Lembar; 2] = [
    l("batang_gelap0.png", 1300., 2700., 650., 2640., 1000.),
    l("batang_gelap1.png", 1300., 2700., 650., 2640., 1000.),
];
pub const MEJA: Lembar = l("meja.png", 2000., 760., 1000., 715., 1500.);
/// Tinggi permukaan meja dalam T. Letakkan benda di `z` ini.
pub const MEJA_ATAS: f32 = 0.41;
pub const KURSI: Lembar = l("kursi.png", 1000., 1250., 500., 1170., 1250.);
pub const BUKU: Lembar = l("buku.png", 900., 620., 450., 560., 3000.);
pub const SURAT: Lembar = l("surat.png", 820., 600., 410., 510., 3200.);
pub const GULUNGAN: Lembar = l("gulungan.png", 1300., 800., 650., 730., 2600.);
pub const GLOBE: Lembar = l("globe.png", 800., 1080., 400., 1035., 3000.);
pub const PAPAN_NAMA: Lembar = l("papan_nama.png", 980., 330., 490., 295., 3600.);
pub const API: [Lembar; 4] = [
    l("api0.png", 900., 1100., 450., 1050., 1800.),
    l("api1.png", 900., 1100., 450., 1050., 1800.),
    l("api2.png", 900., 1100., 450., 1050., 1800.),
    l("api3.png", 900., 1100., 450., 1050., 1800.),
];
pub const ASAP: [Lembar; 4] = [
    l("asap0.png", 1400., 1400., 700., 700., 1400.),
    l("asap1.png", 1400., 1400., 700., 700., 1400.),
    l("asap2.png", 1400., 1400., 700., 700., 1400.),
    l("asap3.png", 1400., 1400., 700., 700., 1400.),
];

const fn lantai(besar: &'static str, kecil: &'static str, kabut: [f32; 4]) -> Lantai {
    Lantai {
        besar,
        kecil,
        sisi: 2400.,
        ppt: 1000.,
        ulang: true,
        kabut,
        jarak: (3., 12.),
    }
}
pub const LANTAI_PAPAN: Lantai = lantai(
    "lantai_papan.jpg",
    "lantai_papan_k.png",
    [0.17, 0.12, 0.15, 0.6],
);
pub const LANTAI_UBIN: Lantai = lantai(
    "lantai_ubin.jpg",
    "lantai_ubin_k.png",
    [0.20, 0.16, 0.22, 0.6],
);
pub const JALAN_BATU: Lantai = lantai(
    "jalan_batu.jpg",
    "jalan_batu_k.png",
    [0.93, 0.80, 0.55, 0.6],
);
/// Daun meja dari atas. Pakai kamera yang menunduk 60 sampai 85 derajat.
pub const DAUN_MEJA: Lantai = lantai("meja_atas.jpg", "meja_atas_k.png", [0.17, 0.12, 0.15, 0.0]);
pub const DINDING_SISI: Dinding = Dinding {
    besar: "dinding_sisi.png",
    kecil: "dinding_sisi_k.png",
    w: 2400.,
    h: 2200.,
    ppt: 1000.,
    kabut: [0.17, 0.12, 0.15, 0.6],
    jarak: (3., 12.),
};
pub const DINDING_AULA: Dinding = Dinding {
    besar: "dinding_aula.png",
    kecil: "dinding_aula_k.png",
    w: 2400.,
    h: 2600.,
    ppt: 1000.,
    kabut: [0.20, 0.16, 0.22, 0.6],
    jarak: (3., 12.),
};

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
