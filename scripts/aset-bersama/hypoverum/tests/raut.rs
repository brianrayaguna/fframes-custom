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
fn ganti_tumpuan_ke_tumit_mempertahankan_wajah_dan_ukuran() {
    use hypoverum::{
        Lembar,
        wajah::{Kepala, Tokoh, Waktu},
    };

    let pemeran = Tokoh {
        lembar: Lembar {
            berkas: "langkah.png",
            w: 400.,
            h: 700.,
            ax: 200.,
            ay: 670.,
            ppt: 680.,
        },
        kepala: Kepala {
            pusat: [167., 105.],
            r: 78.,
            miring: 4.,
            kumis: None,
            waktu: Waktu::Netral,
        },
    };
    let tumit = (128., 662.);
    let langkah = pemeran.dari_titik(tumit);
    assert_eq!(langkah.geser_kepala(), [39., -557.]);
    assert_eq!(pemeran.geser_kepala(), [-33., -565.]);
    assert_eq!(langkah.lembar.ppt, pemeran.lembar.ppt);
    let diam = pemeran.lembar.dari_titik(tumit);
    assert_eq!((diam.ax, diam.ay), tumit);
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

#[test]
fn bukaan_tawa_mengikuti_tiga_putaran_acuan() {
    let data = include_str!("../../../../research/hypoverum/ukur-akting/tertawa.csv");
    let mut n = 0;
    let mut galat = [0.0_f64; 2];
    for baris in data.lines().skip(1) {
        let kolom: Vec<_> = baris.split(',').collect();
        let f = kolom[0].parse::<usize>().unwrap();
        if !(66702..=66821).contains(&f) {
            continue;
        }
        assert_eq!(kolom[9], "uji");
        assert_eq!(f, 66702 + n);
        let ukur = kolom[4].parse::<f64>().unwrap();
        let dua = kolom[10].parse::<f64>().unwrap();
        let delapan = f64::from(Raut::Tawa.pada(f - 66662).buka) * 89.;
        assert!((delapan - kolom[11].parse::<f64>().unwrap()).abs() < 0.001);
        galat[0] += (dua - ukur).abs();
        galat[1] += (delapan - ukur).abs();
        n += 1;
    }
    assert_eq!(n, 120);
    assert!((galat[0] / n as f64 - 20.125).abs() < 0.001);
    assert!((galat[1] / n as f64 - 3.439).abs() < 0.001);
}
