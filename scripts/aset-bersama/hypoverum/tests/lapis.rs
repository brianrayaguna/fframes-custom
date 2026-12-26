use fframes::three_d::*;
use hypoverum::lapis::{Jangkau, Lapisan};

#[test]
fn penanda_tetap_di_peta_setelah_dilepas() {
    let target = vec3(0.3, -0.1, 0.2);
    let aksi = Jangkau {
        awal: vec3(-0.2, 0.1, 0.2),
        tujuan: target,
        mulai: 1.,
        kontak: 2.,
        selesai: 3.,
        tinggi: 0.15,
    };
    assert_eq!(aksi.tangan(0.), aksi.awal);
    assert_eq!(aksi.benda(1.5), aksi.tangan(1.5));
    assert!(aksi.tangan(1.5).y > 0.);
    assert_eq!(aksi.tangan(2.), target);
    assert_eq!(aksi.benda(2.5), target);
    assert_eq!(aksi.tangan(3.), aksi.awal);
}

#[test]
fn poros_tetap_di_bahu_saat_lengan_berputar() {
    let mut s = Scene::new();
    let bahu = vec3(0.1, 0., 0.);
    let lengan = Lapisan::baru(Texture::from_rgba8(2, 1, &[255; 8], true), 0.6, (0., 0.5));
    let id = lengan.pasang(&mut s, None, bahu, std::f32::consts::FRAC_PI_2);
    assert!((s.local_to_world(id, Vec3::ZERO) - bahu).length() < 1e-5);
    assert!((s.local_to_world(id, vec3(0.6, 0., 0.)) - vec3(0.1, 0.6, 0.)).length() < 1e-5);
}

#[test]
fn atlas_tidak_membaca_sel_tetangga() {
    let atlas = image::RgbaImage::from_fn(4, 2, |x, _| {
        if x < 2 {
            image::Rgba([255, 0, 0, 255])
        } else {
            image::Rgba([0, 255, 0, 255])
        }
    });
    assert!(Lapisan::potong(&atlas, [3, 0, 2, 2], 1., (0., 0.)).is_none());
    let tile = Lapisan::potong(&atlas, [0, 0, 2, 2], 1., (0.5, 0.5)).unwrap();
    let mut s = Scene::new();
    tile.pasang(&mut s, None, Vec3::ZERO, 0.);
    let camera = Camera::orthographic(2.).at(0., 0., 2.).look_at(Vec3::ZERO);
    let img = Renderer::new(64, 64)
        .cpu()
        .tone_mapping(ToneMapping::Linear)
        .render_pixels(&s, &camera);
    assert_eq!(img.get(32, 32), [255, 0, 0, 255]);
}

#[test]
fn ujung_lengan_mencapai_sasaran_di_kedua_sisi() {
    let mut s = Scene::new();
    let lengan = Lapisan::baru(Texture::from_rgba8(2, 1, &[255; 8], true), 0.6, (0.1, 0.5));
    for x in [-0.25, 0.25] {
        let tujuan = vec3(x, 0.3, 0.);
        let id = lengan.arahkan(&mut s, None, Vec3::ZERO, tujuan, 0.8);
        assert!((s.local_to_world(id, vec3(0.48, 0., 0.)) - tujuan).length() < 1e-5);
    }
}

#[test]
fn partikel_dapat_dicari_ulang_tanpa_riwayat_frame() {
    use hypoverum::lapis::Suasana;
    for efek in [Suasana::Asap, Suasana::Api, Suasana::KilauAir] {
        let a = efek.partikel(1.2, 24);
        let _ = efek.partikel(7.0, 24);
        assert_eq!(a, efek.partikel(1.2, 24));
        assert_ne!(a, efek.partikel(1.35, 24));
        assert_eq!(a.len(), 24);
        assert!(
            a.iter()
                .all(|p| p.position.is_finite() && (0.0..=1.).contains(&p.opacity) && p.size > 0.)
        );
    }
}

#[test]
fn dua_tokoh_berbagi_titik_serah_di_ruang_dunia() {
    let mut s = Scene::new();
    let tangan = Lapisan::baru(Texture::from_rgba8(1, 1, &[255; 4], true), 0.5, (0., 0.5));
    let sasaran = vec3(0., 0.3, 0.);
    for x in [-0.4, 0.4] {
        let akar = s.add(Node::group().at(x, 0., 0.).scaled(0.8));
        let lokal = s.world_matrix(akar).inverse().transform_point3(sasaran);
        let id = tangan.arahkan(&mut s, Some(akar), Vec3::ZERO, lokal, 1.);
        assert!((s.local_to_world(id, vec3(0.5, 0., 0.)) - sasaran).length() < 1e-5);
    }
}

#[test]
fn pemeriksaan_bingkai_menolak_tepi_dan_belakang_kamera() {
    use hypoverum::lapis::Bingkai;
    let c = Camera::perspective(40.).at(0., 0., 3.).look_at(Vec3::ZERO);
    let b = Bingkai {
        lebar: 1080.,
        tinggi: 1920.,
        tepi: 60.,
    };
    assert!(b.terlihat(&c, Vec3::ZERO, 0.1));
    assert!(!b.terlihat(&c, vec3(0., 0., 4.), 0.1));
    assert!(!b.terlihat(&c, vec3(0.54, 0., 0.), 0.12));
    assert!(!b.terlihat(&c, vec3(0., -1.3, 0.), 0.));
}

#[test]
fn fokus_hanya_mengaburkan_lapisan_pilihan() {
    let mut s = Scene::new();
    let mut img = image::RgbaImage::new(32, 32);
    for y in 0..32 {
        for x in 0..32 {
            img.put_pixel(x, y, image::Rgba([if x < 16 { 255 } else { 0 }, 0, 0, 255]));
        }
    }
    let lapis = Lapisan::baru(Texture::from_rgba8(32, 32, &img, true), 2., (0.5, 0.5));
    let id = lapis.pasang(&mut s, None, Vec3::ZERO, 0.);
    let fokus = hypoverum::lapis::Fokus::baru(&img, 3.);
    let c = Camera::orthographic(2.).at(0., 0., 3.).look_at(Vec3::ZERO);
    let renderer = Renderer::new(32, 32)
        .cpu()
        .tone_mapping(ToneMapping::Linear);
    let tajam = renderer.render_pixels(&s, &c).get(16, 16)[0];
    fokus.atur(&mut s, id, 1.);
    assert!(renderer.render_pixels(&s, &c).get(16, 16)[0] > tajam);
    fokus.atur(&mut s, id, 0.);
    assert_eq!(renderer.render_pixels(&s, &c).get(16, 16)[0], tajam);
}
