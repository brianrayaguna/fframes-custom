//! Tokoh bertinta di ruang siang berbahan nyata. Jalankan dari `projects/<nama>` setelah mengikuti
//! bagian "Latar berbahan nyata" di README. Ganti isi `ruangan` sesuai narasi episode.
use std::{f32::consts::PI, process::ExitCode};

use fframes::{
    AudioMap, Color, Duration, FFramesContext, Frame, MediaDirectory, RenderOptions, Svgr, Video,
    cli, svgr, three_d::*,
};
use fframes_skia_renderer::{SkiaFFramesRenderer, SkiaPipelineConfig, metal::SkiaMetalCtx};
use hypoverum::{
    Kam, Kanvas, Taruh,
    latar::{self, Bahan, Jenis, Latar, Saat, Setelan, Sumber, Susun, isi_model},
    panggung::titik_3d,
    wajah::Raut,
};
use pustaka_bersama::muat;

#[rustfmt::skip]
#[path = "../src/daftar.rs"]
mod daftar;

const KOLEKSI: &str = "../aset-bersama";
/// Tinggi tokoh dalam meter.
const T: f32 = 1.7;
/// Kelompok cahaya kedua, dapat diredupkan tanpa hitung ulang.
const LAMPU: usize = 1;

fn kulit(nama: &str, ulang: f32, warna: Rgb) -> Bahan {
    let m = muat::kulit(format!("{KOLEKSI}/textures/polyhaven"), nama, 1.);
    Bahan::new(m.color(warna), ulang)
}

fn ruangan() -> Latar {
    let mut s = Susun::default();
    let lantai = kulit("herringbone_parquet", 0.7, Rgb::linear(0.9, 0.75, 0.6));
    let mut tembok = kulit("beige_wall_001", 0.5, Rgb::linear(0.95, 1.1, 1.0));
    tembok.m.normal_scale = 0.2;
    let kayu = kulit("wood_cabinet_worn_long", 0.9, Rgb::linear(1., 0.75, 0.55));

    // Lantai, dinding belakang berjendela, dinding kanan, dan langit-langit.
    s.batas = 0.05;
    s.kotak(vec3(5., 0.1, 5.), vec3(0., -0.05, 0.), &lantai, 0., false);
    s.batas = 0.1;
    let jendela = [-1.4, 0.9, -0.3, 2.4];
    s.dinding(
        vec3(5., 3., 0.15),
        vec3(0., 0., -2.),
        0.,
        &[jendela],
        &tembok,
    );
    s.dinding(vec3(5., 3., 0.15), vec3(2.5, 0., 0.), PI / 2., &[], &tembok);
    s.kotak(vec3(5., 0.1, 5.), vec3(0., 3.05, 0.), &tembok, 0., false);
    s.batas = 0.05;
    for x in [-1.4, -0.85, -0.3] {
        s.kotak(
            vec3(0.05, 1.5, 0.1),
            vec3(x, 1.65, -1.95),
            &kayu,
            0.006,
            false,
        );
    }
    for y in [0.9, 1.65, 2.4] {
        s.kotak(
            vec3(1.2, 0.06, 0.16),
            vec3(-0.85, y, -1.94),
            &kayu,
            0.006,
            false,
        );
    }
    let perabot = |nama: &str| {
        let m = muat::glb(format!("{KOLEKSI}/models/perabot/{nama}.glb"));
        isi_model(&m, Rgb::WHITE)
    };
    let diam = Quat::IDENTITY;
    s.model(&perabot("rak-buku"), vec3(1.2, 0., -1.7), diam, 1., false);
    s.model(
        &perabot("pot-besar"),
        vec3(-1.7, 0., -1.5),
        diam,
        0.9,
        false,
    );

    // Meja berada di antara kamera dan tokoh, jadi ditandai `depan`.
    s.batas = 0.025;
    s.kotak(
        vec3(1.7, 0.05, 0.5),
        vec3(0., 0.895, 0.35),
        &kayu.clone().baring(),
        0.01,
        true,
    );
    for x in [-0.78, 0.78] {
        s.kotak(
            vec3(0.07, 0.87, 0.42),
            vec3(x, 0.435, 0.35),
            &kayu,
            0.008,
            true,
        );
    }
    s.model(
        &perabot("lampu-meja"),
        vec3(0.6, 0.92, 0.35),
        Quat::from_rotation_y(-1.),
        0.75,
        true,
    );
    s.model(
        &perabot("koper"),
        vec3(-0.5, 0.92, 0.38),
        Quat::from_rotation_y(0.3),
        0.5,
        true,
    );

    // Badan sederhana di tempat tokoh supaya ada bayangan dan pantulan warna bajunya.
    let baju = Material::standard(Rgb::linear(0.35, 0.3, 0.2)).roughness(0.9);
    let badan = Node::mesh(Geometry::capsule(0.2, 1.0, 8, 24), baju.clone()).at(0., 0.85, 0.);
    s.tambah(&badan, Jenis::Hantu, false);
    for x in [-0.15, 0.15] {
        let sepatu = Node::mesh(
            Geometry::rounded_box(0.17, 0.1, 0.26, 0.04, 3),
            baju.clone(),
        );
        s.tambah(&sepatu.at(x, 0.06, 0.03), Jenis::Hantu, false);
    }

    let kuat = Vec3::new(1., 0.9, 0.75) * 11.;
    let dari = vec3(-0.35, 0.62, -0.75);
    s.cahaya(
        latar::TETAP,
        Sumber::Matahari {
            dari,
            kuat,
            lebar: 0.01,
        },
    );
    // Cahaya pengisi dari arah kamera menjaga sisi depan meja tetap terbaca.
    s.cahaya(
        latar::TETAP,
        Sumber::Panel {
            p: vec3(-0.5, 2.2, 3.2),
            ke: vec3(0., 0.9, 0.),
            ukuran: vec2(2.4, 1.6),
            radians: vec3(1., 0.95, 0.88) * 4.,
        },
    );
    s.cahaya(
        LAMPU,
        Sumber::Panel {
            p: vec3(0.5, 1.32, 0.38),
            ke: vec3(0.35, 0.92, 0.4),
            ukuran: vec2(0.08, 0.08),
            radians: vec3(1., 0.6, 0.27) * 900.,
        },
    );
    let langit = "kloofendal_48d_partly_cloudy_puresky.hdr";
    let atur = Setelan {
        langit: muat::langit(format!("{KOLEKSI}/langit/hdri/{langit}"), 1.5),
        pantul_di: vec3(0., 1.1, 0.9),
        arah: 96,
        ..Setelan::default()
    };
    Latar::new(s, &atur, "latar")
}

#[derive(Debug)]
struct RuangSiang {
    latar: Latar,
}

impl Video for RuangSiang {
    const FPS: usize = 60;
    const WIDTH: usize = 1440;
    const HEIGHT: usize = 2560;
    const BACKGROUND_COLOR: Color = Color::BLACK;

    fn duration(&self) -> Duration<'_> {
        Duration::Seconds(3.)
    }

    fn audio(&self) -> AudioMap<'_> {
        AudioMap::none()
    }

    fn render_frame<'a>(&'a self, frame: Frame, ctx: &FFramesContext<'a, '_>) -> Svgr<'a> {
        let t = frame.seconds();
        // Satu kamera untuk tokoh dan ruangan. Jarak ditulis dalam tinggi tokoh.
        let kam = Kam {
            kanvas: Kanvas::TEGAK,
            f: 1700.,
            x: -0.06 + 0.04 * t,
            y: -1.72 + 0.06 * t,
            z: 0.86,
            dongak: -5.,
            toleh: 0.,
            miring: 0.,
        };
        let titik = [0., 0., 0.];
        let fokus = titik_3d(titik, T).distance(titik_3d([kam.x, kam.y, 0.], T));
        let kamera = kam.kamera_3d(T).focus(fokus, 3.);
        let saat = Saat {
            terang: [1., if t < 1.5 { 1. } else { 0. }, 0.],
            ..Saat::default()
        };
        let film = Film {
            exposure: 0.95,
            ..latar::film()
        };
        let ukuran = (Self::WIDTH as u32, Self::HEIGHT as u32);
        let [ruang, depan] = self.latar.gambar(ukuran, &kamera, &saat, &film);
        let mimik = Raut::Bicara.pada(frame.index);
        let tokoh = daftar::KURIR_UTUH.taruh(ctx, &kam, titik, Taruh::default(), mimik, 1);
        svgr!(<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920"
            width={Self::WIDTH} height={Self::HEIGHT}>
            <defs><mask id="depan" maskUnits="userSpaceOnUse" x="0" y="0" width="1080" height="1920">
                <image href={depan.href()} x="0" y="0" width="1080" height="1920" />
            </mask></defs>
            <image href={ruang.href()} x="0" y="0" width="1080" height="1920" />
            <g mask="url(#depan)">{tokoh}</g>
        </svg>)
    }
}

fn main() -> Result<ExitCode, Box<dyn std::error::Error>> {
    let video = RuangSiang { latar: ruangan() };
    let gambar = MediaDirectory::read_folder("film")?;
    let film = gambar.process_media_source()?;
    let gpu = SkiaMetalCtx::new(RuangSiang::WIDTH, RuangSiang::HEIGHT)?;
    let backend = SkiaFFramesRenderer::new_metal(&gpu, SkiaPipelineConfig::default())?;
    let opsi = RenderOptions {
        media: Some(&film),
        ..Default::default()
    };
    Ok(cli::new(&video, opsi).backend(backend).run())
}
