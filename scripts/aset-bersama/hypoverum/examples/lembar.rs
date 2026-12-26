//! Sheets of the character: `cargo run --release --example lembar -- --lembar gerak frame 1s`.
use fframes::cli::{self, clap};
use fframes::three_d::*;
use fframes::{
    AudioMap, AudioTrack, Color, Duration, FFramesContext, Frame, RenderOptions, Svgr, Video, svgr,
};
use hypoverum::kostum::{Atasan, Kepala, Kostum, Muka};
use hypoverum::{Gerak, Naskah, Tokoh};

const KOLEKSI: &str = concat!(
    env!("CARGO_MANIFEST_DIR"),
    "/../../../projects/aset-bersama"
);

#[derive(Debug, Clone, Copy, PartialEq, clap::ValueEnum)]
enum Isi {
    Gerak,
    Kostum,
    /// Front, side and back.
    Sisi,
    /// Large figures.
    Dekat,
    /// One movement per row in small steps: gaits, a jump and changes of pose.
    Rangkai,
    /// Every thing for the hand.
    Benda,
}
#[derive(Debug, clap::Args)]
struct Args {
    #[arg(long, value_enum, default_value = "gerak", global = true)]
    lembar: Isi,
}
struct Sel {
    nama: String,
    tokoh: usize,
    naskah: Naskah,
    yaw: f32,
    benda: Option<hypoverum::benda::Isi>,
}
struct Lembar {
    tokoh: Vec<Tokoh>,
    sel: Vec<Sel>,
    dasar: Scene,
    kolom: usize,
}
impl std::fmt::Debug for Lembar {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.write_str("Lembar")
    }
}
fn kostum() -> Vec<(&'static str, Kostum)> {
    let k = Kostum::default;
    vec![
        ("polos", k()),
        ("pemandu", Kostum::pemandu()),
        ("ilmuwan", Kostum::ilmuwan()),
        ("dokter", Kostum::dokter()),
        ("kapten", Kostum::kapten()),
        ("tukang", Kostum::tukang()),
        ("koki", Kostum::koki()),
        ("petani", Kostum::petani()),
        ("detektif", Kostum::detektif()),
        ("raja", Kostum::raja()),
        ("antariksa", Kostum::antariksa()),
        ("pelajar", Kostum::pelajar()),
        ("sarjana", Kostum::sarjana()),
        ("penjelajah", Kostum::penjelajah()),
        ("musim_dingin", Kostum::musim_dingin()),
        (
            "rambut pendek",
            k().kepala(Kepala::RambutPendek(0x4a2f20))
                .muka(Muka::KacamataHitam),
        ),
        (
            "rambut panjang",
            Kostum {
                warna: 0x7b4fa0,
                ..k()
            }
            .kepala(Kepala::RambutPanjang(0x8a5a35)),
        ),
        (
            "peci",
            Kostum {
                atasan: Atasan::Kemeja,
                warna: 0xe8e2d4,
                ..k()
            }
            .kepala(Kepala::Peci(0x26262b))
            .muka(Muka::Kumis(0x2c2522)),
        ),
    ]
}
impl Lembar {
    #[allow(clippy::type_complexity)]
    fn new(l: Isi) -> Self {
        let sel = |nama: String, tokoh, g, yaw| Sel {
            nama,
            tokoh,
            naskah: Naskah::new([(0., g)]),
            yaw,
            benda: None,
        };
        let polos = || Tokoh::new(KOLEKSI, &Kostum::default());
        let (tokoh, sel) = match l {
            Isi::Gerak => (
                vec![polos()],
                Gerak::SEMUA
                    .iter()
                    .map(|g| {
                        let yaw = if matches!(
                            g,
                            Gerak::Jalan
                                | Gerak::JalanPelan
                                | Gerak::Lari
                                | Gerak::Duduk
                                | Gerak::Jatuh
                        ) {
                            0.9
                        } else {
                            0.
                        };
                        sel(format!("{g:?}"), 0, *g, yaw)
                    })
                    .collect(),
            ),
            Isi::Kostum => {
                let k = kostum();
                (
                    k.iter().map(|k| Tokoh::new(KOLEKSI, &k.1)).collect(),
                    k.iter()
                        .enumerate()
                        .map(|(i, k)| {
                            sel(
                                k.0.to_owned(),
                                i,
                                [Gerak::Diam, Gerak::Menjelaskan, Gerak::Menunjuk][i % 3],
                                0.,
                            )
                        })
                        .collect(),
                )
            }
            Isi::Dekat => {
                let k = [
                    Kostum::default(),
                    Kostum::pemandu(),
                    Kostum::ilmuwan(),
                    Kostum::pelajar(),
                    Kostum::tukang(),
                    Kostum::penjelajah(),
                ];
                let g = [
                    Gerak::Damai,
                    Gerak::Menunjuk,
                    Gerak::Menjelaskan,
                    Gerak::Melambai,
                    Gerak::Jempol,
                    Gerak::Berpikir,
                ];
                (
                    k.iter().map(|k| Tokoh::new(KOLEKSI, k)).collect(),
                    g.into_iter()
                        .enumerate()
                        .map(|(i, g)| sel(format!("{g:?}"), i, g, 0.))
                        .collect(),
                )
            }
            Isi::Rangkai => {
                let baris: [(&str, f32, f32, &[(f32, Gerak)]); 5] = [
                    ("jalan", 0.14, 1.2, &[(0., Gerak::Jalan)]),
                    ("lari", 0.10, 1.2, &[(0., Gerak::Lari)]),
                    (
                        "lompat",
                        0.16,
                        0.4,
                        &[(0., Gerak::Diam), (1., Gerak::Lompat)],
                    ),
                    (
                        "diam ke menunjuk",
                        0.07,
                        0.,
                        &[(0., Gerak::Diam), (1., Gerak::Menunjuk)],
                    ),
                    (
                        "silang ke kaget",
                        0.07,
                        0.,
                        &[(0., Gerak::SilangTangan), (1., Gerak::Kaget)],
                    ),
                ];
                let sel = baris.iter().flat_map(|(n, langkah, yaw, g)| {
                    (0..6).map(move |i| Sel {
                        nama: format!("{n} {:.2}", i as f32 * langkah),
                        tokoh: 0,
                        naskah: Naskah::new(
                            g.iter()
                                .map(|q| (q.0 - i as f32 * langkah, q.1))
                                .collect::<Vec<_>>(),
                        ),
                        yaw: *yaw,
                        benda: None,
                    })
                });
                (vec![polos()], sel.collect())
            }
            Isi::Benda => {
                use hypoverum::Benda::*;
                let k = hypoverum::Koleksi::new(KOLEKSI);
                let b = [
                    KacaPembesar,
                    Mikrofon,
                    Buku(0xb83a34),
                    Ponsel,
                    PapanJepit,
                    PengerasSuara,
                    Palu,
                    Teropong,
                    Koper,
                    Bohlam,
                    JamSaku,
                    Kompas,
                    Lentera,
                    Labu(0x35c08a),
                    Tongkat,
                    Bendera(0xe02020, 0xffffff),
                    Cangkir(0x3f78c8),
                ];
                let sel = b.into_iter().map(|b| Sel {
                    nama: format!("{b:?}"),
                    tokoh: 0,
                    naskah: Naskah::new([(
                        0.,
                        if b == Koper || b == Lentera {
                            Gerak::Diam
                        } else {
                            Gerak::Memegang
                        },
                    )]),
                    yaw: 0.,
                    benda: Some(b.muat(&k)),
                });
                (vec![polos()], sel.collect())
            }
            Isi::Sisi => (
                vec![
                    polos(),
                    Tokoh::new(KOLEKSI, &Kostum::pemandu()),
                    Tokoh::new(KOLEKSI, &Kostum::pelajar()),
                ],
                (0..18)
                    .map(|i| {
                        sel(
                            format!("{}", i % 6 * 60),
                            i / 6,
                            Gerak::Diam,
                            (i % 6) as f32 * std::f32::consts::FRAC_PI_3,
                        )
                    })
                    .collect(),
            ),
        };
        let mut dasar = Scene::new()
            .environment(Environment::studio().intensity(0.75))
            .background(Background::Color(Rgb::hex(0xcdbfae)));
        dasar.add(Node::light(Light::sun(
            Rgb::hex(0xfff0dc),
            2.4,
            vec3(-2.5, 4., 4.),
        )));
        dasar.add(
            Node::mesh(
                Geometry::floor(30., 30.),
                Material::standard(0xb8a68f).roughness(0.9),
            )
            .shadows(false, true),
        );
        Self {
            tokoh,
            sel,
            dasar,
            kolom: if l == Isi::Dekat { 3 } else { 6 },
        }
    }
}
impl Video for Lembar {
    const FPS: usize = 30;
    const WIDTH: usize = 2400;
    const HEIGHT: usize = 2400;
    const BACKGROUND_COLOR: Color = Color::WHITE;
    fn duration(&self) -> Duration<'_> {
        Duration::Seconds(4.)
    }
    fn audio(&self) -> AudioMap<'_> {
        AudioMap::from(Vec::<AudioTrack>::new())
    }
    fn render_frame<'a>(&'a self, frame: Frame, ctx: &FFramesContext<'a, '_>) -> Svgr<'a> {
        let t = frame.index as f32 / 30.;
        let sel = self.sel.iter().enumerate().map(|(i, q)| {
            let l = 2400 / self.kolom as u32;
            let h = l * 6 / 5;
            let (x, y) = ((i % self.kolom) as f32 * l as f32, (i / self.kolom) as f32 * h as f32);
            let mut s = self.dasar.clone();
            let tokoh = &self.tokoh[q.tokoh];
            let o = tokoh.pasang(&mut s, &q.naskah, t, Vec3::ZERO, q.yaw);
            tokoh.wajah(&mut s, &o, ctx, None);
            if let Some(b) = &q.benda {
                if q.nama == "Koper" || q.nama == "Lentera" {
                    tokoh.jinjing(&mut s, &o, true, b, 0.5);
                } else {
                    tokoh.genggam(&mut s, &o, true, b, Quat::IDENTITY);
                }
            }
            let kamera = Camera::perspective(24.).orbit(vec3(0., 0.62, 0.), 3.9, 8., 6.);
            let g = Renderer::new(l, h).render(&s, &kamera);
            svgr!(<g>
                <image href={g.href()} x={x} y={y} width={l} height={h} />
                <text x={x + 12.} y={y + 26.} font-family="Montserrat" font-weight="900" font-size="20" fill="#38251d">{q.nama.as_str()}</text>
            </g>)
        }).collect::<Vec<_>>();
        svgr!(<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2400 2400" width="2400" height="2400">{sel}</svg>)
    }
}
fn main() -> std::process::ExitCode {
    let args = cli::parse::<Args>();
    let video = Lembar::new(args.app.lembar);
    cli::new(
        &video,
        RenderOptions {
            load_system_fonts: true,
            ..Default::default()
        },
    )
    .args(args)
    .renderers(fframes_skia_renderer::cli::SkiaRenderers::default())
    .run()
}
