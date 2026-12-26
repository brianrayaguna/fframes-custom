//! A six-second animation study. See README for the local art and sound files.
use std::{error::Error, path::Path, process::ExitCode};

use fframes::three_d::*;
use fframes::{
    AudioMap, AudioTimestamp::*, AudioTrack, Color, Duration, FFramesContext, Frame,
    MediaDirectory, RenderOptions, Svgr, Video, cli, svgr,
};
use hypoverum::{
    Gerak, Naskah,
    gerak::{halus, kunci, lenting},
    lapis::{Bingkai, Boneka, Fokus, Jangkau, Lapisan, Pose, Sendi},
    papan,
};

const ASET: &str = concat!(
    env!("CARGO_MANIFEST_DIR"),
    "/../../../projects/aset-bersama/illustrations/teluk"
);
const KONTAK: f32 = 2.6;

#[derive(Debug)]
struct Teluk {
    latar: Scene,
    aktor: Boneka,
    ekspresi: Naskah,
    jangkau: Jangkau,
    fokus: Fokus,
    langit: NodeId,
    berkas: NodeId,
    bayang: NodeId,
    menara: NodeId,
    lampu: NodeId,
    render: Renderer,
}

fn mercusuar(s: &mut Scene) -> (NodeId, NodeId) {
    let id = s.add(Node::group());
    let gelap = 0x28213c;
    let merah = 0xd23432;
    let gading = 0xffeab6;
    for (y, atas, bawah, h, warna) in [
        (0.015, 0.126, 0.14, 0.03, gelap),
        (0.04, 0.115, 0.126, 0.025, 0xad6749),
        (0.075, 0.087, 0.097, 0.055, gelap),
        (0.135, 0.079, 0.087, 0.066, gading),
        (0.201, 0.071, 0.079, 0.066, merah),
        (0.267, 0.063, 0.071, 0.066, gading),
        (0.333, 0.055, 0.063, 0.066, merah),
        (0.372, 0.091, 0.072, 0.018, gelap),
        (0.39, 0.065, 0.065, 0.02, gading),
        (0.448, 0.05, 0.05, 0.096, 0xffae30),
        (0.50, 0.078, 0.078, 0.015, gelap),
        (0.535, 0.006, 0.08, 0.056, merah),
        (0.573, 0.006, 0.006, 0.04, gelap),
    ] {
        s.add_to(
            id,
            Node::mesh(
                Geometry::cylinder(atas, bawah, h, 32),
                Material::standard(warna),
            )
            .at(0., y, 0.),
        );
    }
    for i in 0..8 {
        let a = i as f32 * std::f32::consts::FRAC_PI_4;
        s.add_to(
            id,
            Node::mesh(
                Geometry::cylinder(0.004, 0.004, 0.105, 8),
                Material::unlit(gelap),
            )
            .at(a.cos() * 0.052, 0.45, a.sin() * 0.052),
        );
    }
    for (y, z) in [(0.13, 0.082), (0.267, 0.067)] {
        s.add_to(
            id,
            Node::mesh(
                Geometry::rounded_box(0.028, 0.044, 0.015, 0.006, 3),
                Material::unlit(gelap),
            )
            .at(0., y, z),
        );
    }
    let lampu = s.add_to(
        id,
        Node::mesh(Geometry::sphere(0.044, 24, 16), Material::unlit(0xfffacc)).at(0., 0.445, 0.026),
    );
    (id, lampu)
}

fn ukuran(t: f32) -> f32 {
    0.28 + 0.72 * lenting((t - 2.85) / 0.8)
}

impl Teluk {
    fn new(dir: &Path) -> Result<Self, Box<dyn Error>> {
        let atlas = image::open(dir.join("penjelajah.png"))?.into_rgba8();
        let bagian =
            |r, w, p| Lapisan::potong(&atlas, r, w, p).ok_or("Atlas penjelajah tidak sesuai");
        let aktor = Boneka {
            badan: bagian([662, 65, 585, 610], 0.48, (0.47, 0.34))?,
            kepala: bagian([0, 20, 625, 652], 0.68, (0.50, 0.915))?,
            tunjuk: bagian([5, 797, 613, 325], 0.55, (0.15, 0.48))?,
            genggam: bagian([634, 797, 620, 325], 0.55, (0.15, 0.48))?,
        };
        let mut s = Scene::new().environment(Environment::studio());
        let gambar = |nama: &str| -> Result<Texture, Box<dyn Error>> {
            Ok(Texture::decode(&std::fs::read(dir.join(nama))?)?)
        };
        let fokus = Fokus::baru(&image::open(dir.join("teluk.png"))?.into_rgba8(), 6.);
        let langit = Lapisan::baru(fokus.tajam(), 2.55, (0.5, 0.5)).pasang(
            &mut s,
            None,
            vec3(0., 0., -3.7),
            0.,
        );
        Lapisan::baru(gambar("meja.png")?, 1.85, (0.5, 0.5)).pasang(
            &mut s,
            None,
            vec3(0., -0.57, 0.12),
            0.,
        );
        s.add(Node::light(Light::sun(
            Rgb::hex(0xffdfa8),
            2.4,
            vec3(3., 6., 4.),
        )));
        let (menara, lampu) = mercusuar(&mut s);
        let berkas = s.add(
            Node::mesh(
                Geometry::cone(0.15, 1.3, 32)
                    .translate(0., -0.65, 0.)
                    .rotate_z(std::f32::consts::FRAC_PI_2),
                Material::unlit(0xffdc86).opacity(0.19).additive(),
            )
            .shadows(false, false),
        );
        let bayang = s.add(
            Node::mesh(
                Geometry::ring(0., 0.15, 48),
                Material::unlit(0x41172b).opacity(0.45),
            )
            .at(0.249, -0.414, 0.155),
        );
        Ok(Self {
            latar: s,
            aktor,
            ekspresi: Naskah::new([
                (0., Gerak::Berpikir),
                (1.2, Gerak::Menunjuk),
                (2.9, Gerak::Kaget),
                (4.45, Gerak::Senang),
            ]),
            jangkau: Jangkau {
                awal: vec3(0.255, 0.015, 0.21),
                tujuan: vec3(0.249, -0.414, 0.21),
                mulai: 1.45,
                kontak: KONTAK,
                selesai: 3.45,
                tinggi: 0.045,
            },
            fokus,
            langit,
            berkas,
            bayang,
            menara,
            lampu,
            render: Renderer::new(1080, 1920).tone_mapping(ToneMapping::Linear),
        })
    }

    fn adegan(&self, t: f32, ctx: &FFramesContext<'_, '_>) -> (Scene, Camera) {
        let mut s = self.latar.clone();
        let u = halus((t - 3.35) / 1.55);
        let hadir = lenting((t - 2.85) / 0.8);
        let badan = vec3(-0.11 - 0.018 * u, -0.104 + 0.009 * (4. * t).sin(), 0.);
        let aktor = s.add(Node::group().with_position(badan));
        let mut w = self.ekspresi.wajah(t);
        w.hadap = (
            kunci(
                t,
                &[
                    (0., -0.6),
                    (0.65, -0.4),
                    (0.93, 0.88),
                    (4.5, 0.8),
                    (5.3, 0.),
                ],
            ),
            kunci(t, &[(0., 0.54), (1., 0.), (2.4, 0.95), (3.4, 0.2)]),
        );
        w.bicara = None;
        let muka = papan::svg(
            ctx,
            svgr!(<svg xmlns="http://www.w3.org/2000/svg" viewBox="-100 -100 200 200" width="512" height="512">{w.gambar()}</svg>),
            512,
            512,
        );
        let putar = kunci(
            t,
            &[
                (0., 0.12),
                (1., -0.1),
                (2.6, -0.22),
                (3.3, 0.15),
                (5., -0.08),
            ],
        );
        let tangan = self
            .jangkau
            .tangan(t)
            .lerp(vec3(0.158, 0.177, 0.21), halus((t - 2.88) / 0.62))
            - badan;
        let pose = Pose {
            leher: vec3(0., 0.10 + 0.014 * hadir, 0.05),
            miring: putar,
            bahu: [vec3(-0.129, 0., 0.02), vec3(0.144, -0.014, 0.21)],
            tangan: [vec3(-0.23, -0.38, 0.02), tangan],
            menunjuk: [false, t > 3.0],
        };
        self.aktor.pasang(
            &mut s,
            aktor,
            pose,
            Sendi {
                ujung: 0.816,
                kepal: 0.643,
                muka: vec3(0., 0.187, 0.006),
                lebar_muka: 0.355,
            },
            muka,
        );
        let pos = self.jangkau.benda(t);
        s[self.menara].position = pos;
        let r = ukuran(t) * halus((t - 2.33) / 0.27);
        s[self.bayang].visible = r > 0.;
        s[self.bayang].scale = vec3(r, r * 0.21, 1.);
        s[self.menara].scale = Vec3::splat(ukuran(t));
        s[self.menara].rotation = euler(0.14, 0.7 * (1. - hadir) + 0.18 * (t * 2.).sin(), 0.);
        s[self.lampu].visible = t >= 3.5;
        self.fokus.atur(&mut s, self.langit, halus((t - 2.6) / 1.1));
        let senja = halus((t - 2.58) / 0.94);
        if let Some(m) = s[self.langit].material_mut() {
            m.color = Rgb::WHITE.lerp(Rgb::hex(0x5165a9), senja);
        }
        let sumber = s.local_to_world(self.lampu, Vec3::ZERO);
        s[self.berkas].visible = t >= 3.5;
        s[self.berkas].position = sumber;
        s[self.berkas].rotation = euler(0., -(t - 3.5) * 2.7, 0.);
        s.add(
            hypoverum::lapis::Suasana::KilauAir
                .simpul(t, 55)
                .at(0., -0.14, -3.65)
                .scaled(1.9),
        );
        s.add(
            hypoverum::lapis::Suasana::Asap
                .simpul(t, 21)
                .at(0.476, 1.50, -3.64),
        );
        let mut cahaya = Vec::new();
        if t >= 3.5 {
            let intensitas = 0.55 + 0.45 * (5. * (t - 3.5)).cos();
            cahaya.push(Particle::new(sumber + Vec3::Z * 0.09, 0.18, 0xffaf47).opacity(intensitas));
            for i in 0..36 {
                let a = i as f32 * 2.4;
                let v = (t - 3.5) * (0.55 + 0.013 * i as f32);
                if v < 1. {
                    let p = sumber
                        + vec3(
                            0.34 * a.cos() * v,
                            0.32 * a.sin() * v + 0.13 * v - 0.16 * v * v,
                            0.10,
                        );
                    cahaya.push(Particle::new(p, 0.009, 0xffdb6c).opacity(1. - v));
                }
            }
        }
        s.add(Node::particles(cahaya, Blending::Additive));
        (s, Self::kamera(t))
    }

    fn kamera(t: f32) -> Camera {
        let x = kunci(t, &[(0., -0.025), (1.55, 0.), (3.35, 0.), (4.9, 0.081)]);
        let y = kunci(t, &[(0., 0.087), (1.55, 0.), (3.35, 0.), (4.9, -0.095)]);
        let z = kunci(t, &[(0., 3.23), (1.55, 3.64), (3.35, 3.64), (4.9, 2.95)]);
        Camera::perspective(30.).at(x, y, z).look_at(vec3(x, y, 0.))
    }
}
impl Video for Teluk {
    const FPS: usize = 30;
    const WIDTH: usize = 1080;
    const HEIGHT: usize = 1920;
    const BACKGROUND_COLOR: Color = Color::BLACK;
    fn duration(&self) -> Duration<'_> {
        Duration::Seconds(6.)
    }
    fn audio(&self) -> AudioMap<'_> {
        AudioMap::from([
            AudioTrack::new("sea.wav", Second(0.)..Second(6.))
                .normalize_lufs(-23.)
                .fade_in(0.2)
                .fade_out(0.55),
            AudioTrack::new("stamp.wav", Second(KONTAK)..Eof).gain_db(-4.),
            AudioTrack::new("whoosh-short.wav", Second(2.91)..Eof).gain_db(-9.),
            AudioTrack::new("chime.wav", Second(3.5)..Eof).gain_db(-6.),
        ])
    }
    fn render_frame<'a>(&'a self, frame: Frame, ctx: &FFramesContext<'a, '_>) -> Svgr<'a> {
        let t = frame.index as f32 / 30.;
        let (s, c) = self.adegan(t, ctx);
        let gambar = self.render.render(&s, &c);
        let teks = if t < KONTAK {
            "APA GUNA"
        } else if t < 3.5 {
            "SAAT GELAP…"
        } else {
            "CAHAYANYA"
        };
        let kecil = if t < KONTAK {
            "mercusuar?"
        } else if t < 3.5 {
            ""
        } else {
            "memandu kapal"
        };
        svgr!(<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920">
            <image href={gambar.href()} width="1080" height="1920" />
            <g font-family="Montserrat" font-weight="900" text-anchor="middle" stroke-linejoin="round">
              <text x="540" y="1520" font-size="86" fill="#27182e" stroke="#27182e" stroke-width="19">{teks}</text>
              <text x="540" y="1520" font-size="86" fill="#ffde73">{teks}</text>
              <text x="540" y="1595" font-size="56" fill="#27182e" stroke="#27182e" stroke-width="13">{kecil}</text>
              <text x="540" y="1595" font-size="56" fill="#ffffff">{kecil}</text>
            </g>
        </svg>)
    }
}
fn main() -> Result<ExitCode, Box<dyn Error>> {
    let dir = Path::new(ASET);
    let folder = MediaDirectory::read_folder(dir.join("media"))?;
    let media = folder.process_media_source()?;
    let video = Teluk::new(dir)?;
    let batas = Bingkai {
        lebar: 1080.,
        tinggi: 1920.,
        tepi: 60.,
    };
    for f in 0..180 {
        let t = f as f32 / Teluk::FPS as f32;
        let skala = ukuran(t);
        let kaki = video.jangkau.benda(t);
        if !batas.terlihat(&Teluk::kamera(t), kaki, 0.28 * skala)
            || !batas.terlihat(
                &Teluk::kamera(t),
                kaki + Vec3::Y * 0.59 * skala,
                0.02 * skala,
            )
        {
            return Err(format!("Mercusuar di luar area aman pada F{f}").into());
        }
    }
    Ok(cli::new(
        &video,
        RenderOptions {
            media: Some(&media),
            ..Default::default()
        },
    )
    .run())
}
