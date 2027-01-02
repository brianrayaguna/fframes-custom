//! Tokoh bertinta di tepi danau: api, asap, bara, air, ikan, dan lentera di tangan, semuanya nyata.
//! Siapkan seperti `contoh/latar.rs`. Pose `bawa` ada di `contoh/bawa.py`.
use std::process::ExitCode;

use fframes::{
    AudioMap, Color, Duration, FFramesContext, Frame, MediaDirectory, RenderOptions, Svgr, Video,
    cli, svgr, three_d::*,
};
use fframes_skia_renderer::{SkiaFFramesRenderer, SkiaPipelineConfig, metal::SkiaMetalCtx};
use hypoverum::{
    Kam, Kanvas, Taruh, efek,
    latar::{self, Bahan, Isi, Jenis, Latar, Saat, Setelan, Sumber, Susun, isi_model},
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
const UNGGUN: usize = 1;
const LENTERA: usize = 2;
/// Pangkal api unggun.
const API: Vec3 = vec3(-0.78, 0.06, 0.15);
/// Titik gagang di kepalan, sama dengan `GAGANG` di `gambar/tokoh_baru.py`.
const GAGANG: [f32; 3] = [0.285, -0.15, 0.46];
/// Alas lentera yang gagangnya masuk ke kepalan.
fn alas_lentera() -> Vec3 {
    titik_3d(GAGANG, T) - Vec3::Y * 0.325
}

fn kulit(nama: &str, ulang: f32, warna: Rgb) -> Bahan {
    let m = muat::kulit(format!("{KOLEKSI}/textures/polyhaven"), nama, 1.);
    Bahan::new(m.color(warna), ulang)
}

fn model(jalur: &str) -> Vec<Isi> {
    let m = muat::glb(format!("{KOLEKSI}/models/{jalur}.glb"));
    isi_model(&m, Rgb::WHITE)
}

fn danau() -> Latar {
    let mut s = Susun {
        batas: 0.12,
        ..Susun::default()
    };
    let tanah = kulit("brown_mud_leaves_01", 0.55, Rgb::linear(1., 0.95, 0.9));
    let mut g = pustaka_bersama::bentuk::grid(190, 130, |u, v| {
        (vec3(9. * (u - 0.5), 0., 6.4 * (v - 0.5)), vec2(u, v))
    });
    for q in &mut g.positions {
        // Tanah turun ke bawah permukaan air di belakang tokoh.
        let turun = f32::clamp((-0.55 - q.z) / 1.1, 0., 1.);
        let riak = (q.x * 2.3).sin() * (q.z * 1.9).cos() * 0.02;
        q.y = riak * q.z.abs().min(1.) - 0.35 * turun * turun;
    }
    g.compute_vertex_normals();
    s.taruh(&Node::mesh(tanah.petakan(g), tanah.m.clone()), false);

    let putar = Quat::from_rotation_y;
    s.batas = 1.;
    for (p, y, k) in [
        (vec3(-2.1, -0.15, -1.2), 0.6, 0.42),
        (vec3(1.9, -0.2, -1.5), 2.2, 0.5),
        (vec3(0.9, -0.22, -1.3), 4., 0.22),
    ] {
        s.model(&model("alam/batu-pantai"), p, putar(y), k, false);
    }
    s.model(
        &model("alam/pohon"),
        vec3(1.75, -0.03, -0.3),
        putar(0.8),
        0.9,
        false,
    );
    for i in 0..9 {
        let x = -2.2 + 0.55 * i as f32;
        let p = vec3(x, -0.02, -0.75 + 0.2 * (x * 5.).sin());
        s.model(&model("alam/rumput"), p, putar(i as f32), 0.8, false);
    }
    // Kayu bakar dan ikan di batang kayu dekat kamera.
    for (i, y) in [0.3_f32, 1.4, 2.5].into_iter().enumerate() {
        let p = vec3(API.x, 0.01 + 0.03 * i as f32, API.z);
        s.model(&model("alam/batang-kayu"), p, putar(y), 0.19, false);
    }
    s.batas = 0.05;
    s.model(
        &model("alam/batang-kayu"),
        vec3(0.15, 0., 0.85),
        putar(0.06),
        0.5,
        true,
    );
    let rebah = putar(1.35) * Quat::from_rotation_z(0.95);
    s.model(
        &model("alam/ikan"),
        vec3(0.12, 0.13, 0.90),
        rebah,
        0.55,
        true,
    );

    let baju = Material::standard(Rgb::linear(0.1, 0.14, 0.1)).roughness(0.9);
    let badan = Node::mesh(Geometry::capsule(0.24, 1.1, 8, 24), baju.clone()).at(0., 0.8, 0.);
    s.tambah(&badan, Jenis::Hantu, false);
    for x in [-0.15, 0.15] {
        let sepatu = Node::mesh(
            Geometry::rounded_box(0.17, 0.1, 0.26, 0.04, 3),
            baju.clone(),
        );
        s.tambah(&sepatu.at(x, 0.06, 0.03), Jenis::Hantu, false);
    }

    let jingga = vec3(1., 0.42, 0.12);
    let nyala = Sumber::Titik {
        p: API + Vec3::Y * 0.3,
        kuat: jingga * 2.6,
        jari: 0.14,
    };
    s.cahaya(UNGGUN, nyala);
    let p = alas_lentera() + Vec3::Y * 0.18;
    s.cahaya(
        LENTERA,
        Sumber::Titik {
            p,
            kuat: vec3(1., 0.6, 0.25) * 0.5,
            jari: 0.03,
        },
    );
    let atur = Setelan {
        langit: muat::langit(
            format!("{KOLEKSI}/langit/hdri/belfast_sunset_puresky.hdr"),
            0.35,
        ),
        pantul_di: vec3(0.35, 0.75, 0.6),
        arah: 96,
        ..Setelan::default()
    };
    Latar::new(s, &atur, "latar/danau")
}

#[derive(Debug)]
struct TepiDanau {
    latar: Latar,
    lentera: Vec<Node>,
}

impl Video for TepiDanau {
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
        let kam = Kam {
            kanvas: Kanvas::TEGAK,
            f: 1700.,
            x: 0.02 * t,
            y: -2.35 + 0.05 * t,
            z: 0.66,
            dongak: -5.,
            toleh: 0.,
            miring: 0.,
        };
        let titik = [0., 0., 0.];
        let mata = titik_3d([kam.x, kam.y, kam.z], T);
        let fokus = mata.distance(vec3(0., mata.y, 0.));
        let kamera = kam.kamera_3d(T).focus(fokus, 2.);
        let mut isi = efek::api(API, 0.62, t, 1, 2.2, mata);
        isi.push(efek::bara(API, 0.8, t, 40));
        let warna = Rgb::linear(0.16, 0.12, 0.11);
        isi.push(efek::asap(API + Vec3::Y * 0.4, 2., t, 1, 0.5, warna, mata));
        let gelap = Rgb::linear(0.010, 0.018, 0.020);
        isi.push(efek::air(
            vec3(0., -0.07, -16.),
            vec2(60., 31.),
            t,
            0.012,
            gelap,
        ));
        let saat = Saat {
            terang: [1., efek::kedip(t, 1), 1.],
            isi: &isi,
            ..Saat::default()
        };
        let film = Film {
            exposure: 0.8,
            ..latar::film()
        };
        let ukuran = (Self::WIDTH as u32, Self::HEIGHT as u32);
        let [danau, depan] = self.latar.gambar(ukuran, &kamera, &saat, &film);

        let mut bawa = self.lentera.clone();
        bawa.extend(efek::api(
            alas_lentera() + Vec3::Y * 0.135,
            0.07,
            t,
            5,
            4.,
            mata,
        ));
        let lentera = self.latar.benda(ukuran, &kamera, &saat, &film, &bawa);
        let (x, y, jarak) = kam.layar(GAGANG);
        let k = kam.f / jarak;
        let mimik = Raut::Girang.pada(frame.index);
        let tokoh = |id| daftar::KURIR_LENTERA.taruh(ctx, &kam, titik, Taruh::default(), mimik, id);
        svgr!(<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920"
            width={Self::WIDTH} height={Self::HEIGHT}>
            <defs>
                <mask id="depan" maskUnits="userSpaceOnUse" x="0" y="0" width="1080" height="1920">
                    <image href={depan.href()} x="0" y="0" width="1080" height="1920" />
                </mask>
                <clipPath id="kepal"><circle cx={x} cy={y - k * 0.012} r={k * 0.058} /></clipPath>
            </defs>
            <image href={danau.href()} x="0" y="0" width="1080" height="1920" />
            <g mask="url(#depan)">
                {tokoh(1)}
                <image href={lentera.href()} x="0" y="0" width="1080" height="1920" />
                <g clip-path="url(#kepal)">{tokoh(2)}</g>
            </g>
        </svg>)
    }
}

fn main() -> Result<ExitCode, Box<dyn std::error::Error>> {
    let lentera = (model("benda/lentera").into_iter())
        // Kaca bening supaya nyala di dalamnya terlihat.
        .map(|mut q| {
            if q.m.transparent || q.m.opacity < 1. {
                (q.m.map, q.m.color, q.m.opacity) = (None, Rgb::WHITE, 0.10);
                q.m.depth_write = false;
            }
            Node::mesh(q.g, q.m)
                .with_position(alas_lentera())
                .scaled(0.6)
        })
        .collect();
    let video = TepiDanau {
        latar: danau(),
        lentera,
    };
    let gambar = MediaDirectory::read_folder("film")?;
    let film = gambar.process_media_source()?;
    let gpu = SkiaMetalCtx::new(TepiDanau::WIDTH, TepiDanau::HEIGHT)?;
    let backend = SkiaFFramesRenderer::new_metal(&gpu, SkiaPipelineConfig::default())?;
    let opsi = RenderOptions {
        media: Some(&film),
        ..Default::default()
    };
    Ok(cli::new(&video, opsi).backend(backend).run())
}
