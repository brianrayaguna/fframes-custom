//! Bukti gerak wajah pada jam lokal bidikan, dalam frame 60 fps.
use hypoverum::wajah::{Mimik, Raut};

#[test]
fn tiga_aksen_dan_satu_jeda_per_putaran() {
    for (f, px) in [
        (0, 9.),
        (3, 57.),
        (5, 89.),
        (10, 65.),
        (15, 88.),
        (20, 62.),
        (25, 87.),
        (26, 87.),
        (31, 30.),
        (40, 9.),
        (45, 89.),
    ] {
        assert!((Raut::Tawa.pada(f).buka * 89. - px).abs() < 0.01, "F{f}");
    }
    assert_eq!(Raut::Tawa.pada(25), Raut::Tawa.pada(65));
    assert_eq!(Raut::Senyum.pada(0), Raut::Senyum.pada(390));
}

#[test]
fn pulih_seusai_ganti_raut_tanpa_membuka_rahang() {
    for (f, px) in [0., 6., 12., 17., 21., 25.].into_iter().enumerate() {
        let a = Raut::Reda.pada(f);
        assert!(((1. - a.alis) * 25. - px).abs() < 0.01);
        assert_eq!(a.buka, 0.);
    }
    assert_eq!(Raut::Reda.pada(5), Raut::Reda.pada(120));
}

#[test]
fn lidah_mengayun_di_dalam_satu_bentuk_teriak() {
    let a = Raut::Teriak.pada(2);
    let b = Raut::Teriak.pada(8);
    let c = Raut::Teriak.pada(14);
    assert_eq!(a.buka, b.buka);
    assert!(a.lidah > 0.85 && b.lidah < -0.85 && c.lidah > 0.85);
    assert_eq!(a, Raut::Teriak.pada(27));
}

#[test]
fn keringat_menyusul_panik_lalu_berhenti() {
    assert_eq!(Raut::Panik.pada(6).keringat, 0.);
    let t = |f| Raut::Panik.pada(f).keringat;
    assert!(t(7) > 0. && t(7) < t(16) && t(16) < t(40));
    assert_eq!(t(67), 1.);
    assert_eq!(t(900), 1.);
}

#[test]
fn bicara_mengikuti_aktor_dan_tidak_berjalan_sendiri() {
    let diam = Raut::Bicara.pada(122);
    assert_eq!(diam.buka, 0.);
    let bicara = Mimik { buka: 0.76, ..diam };
    assert_eq!(bicara.alis, diam.alis);
    assert_eq!(bicara.raut, Raut::Bicara);
}

#[test]
fn patokan_kepala_tidak_mengubah_patokan_kaki_asal() {
    use hypoverum::{
        Lembar,
        wajah::{Kepala, Tokoh, Waktu},
    };
    let pemeran = Tokoh {
        lembar: Lembar {
            berkas: "tokoh.png",
            w: 300.,
            h: 500.,
            ax: 130.,
            ay: 475.,
            ppt: 500.,
        },
        kepala: Kepala {
            pusat: [156., 72.],
            r: 58.,
            miring: -8.,
            kumis: None,
            waktu: Waktu::Netral,
        },
    };
    let patokan = pemeran.dari_kepala();
    assert_eq!(patokan.lembar.ax, 156.);
    assert_eq!(patokan.lembar.ay, 72.);
    assert_eq!(patokan.geser_kepala(), [0., 0.]);
    assert_eq!(pemeran.geser_kepala(), [26., -403.]);
    assert_eq!(patokan.lembar.ppt, pemeran.lembar.ppt);
}

#[test]
fn semua_raut_bisa_digambar_bersamaan() {
    use hypoverum::wajah::{Kepala, Waktu};
    let k = Kepala {
        pusat: [120., 120.],
        r: 100.,
        miring: 4.,
        kumis: Some(["#45332d", "#ab784f"]),
        waktu: Waktu::Netral,
    };
    for (id, raut) in [
        Raut::Senyum,
        Raut::Tegas,
        Raut::Reda,
        Raut::Bicara,
        Raut::Girang,
        Raut::Murka,
        Raut::Teriak,
        Raut::Tawa,
        Raut::Panik,
    ]
    .into_iter()
    .enumerate()
    {
        let a = k.gambar(raut.pada(5), 300., id as u32);
        assert!(!a.as_subtree().is_empty());
    }
}

#[test]
fn pustaka_berisi_sembilan_raut_dengan_nama_berbeda() {
    use std::collections::HashSet;
    let nama = Raut::SEMUA.map(Raut::nama);
    assert_eq!(nama.len(), 9);
    assert_eq!(nama.into_iter().collect::<HashSet<_>>().len(), nama.len());
    assert_eq!(Raut::Girang.nama(), "Girang");
    assert_eq!(Raut::Teriak.nama(), "Teriak");
}

#[test]
fn lirik_atas_mempertahankan_pusat_jika_tidak_diarahkan() {
    let m = Raut::Murka.pada(0);
    assert_eq!((m.lirik, m.lirik_y), (0., 0.));
    let atas = Mimik { lirik_y: -1., ..m };
    assert_eq!(atas.buka, m.buka);
}
