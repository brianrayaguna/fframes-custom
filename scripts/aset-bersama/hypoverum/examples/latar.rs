//! Places with the character in them: `cargo run --release --example latar -- frame 1s`.
//! Second 0 to 1 shows the first eight, 1 to 2 the next.
use fframes::cli;
use fframes::three_d::*;
use fframes::{
    AudioMap, AudioTrack, Color, Duration, FFramesContext, Frame, RenderOptions, Svgr, Video, svgr,
};
use hypoverum::papan::{self, Batang};
use hypoverum::tempat::{self, BawahLaut, Laut, Waktu};
use hypoverum::{Benda, Gerak, Kamera, Koleksi, Kostum, Naskah, Tokoh};
use std::sync::Arc;

const KOLEKSI: &str = concat!(
    env!("CARGO_MANIFEST_DIR"),
    "/../../../projects/aset-bersama"
);
const MONTSERRAT: &str = concat!(
    env!("CARGO_MANIFEST_DIR"),
    "/../../../projects/aset-bersama/fonts/Montserrat-Black.ttf"
);

struct Lembar {
    tempat: Vec<(&'static str, Scene, usize, Gerak)>,
    tokoh: Vec<Tokoh>,
    laut: Laut,
    bawah: BawahLaut,
    font: Vec<u8>,
    lukisan: Arc<Texture>,
    benda: Vec<hypoverum::benda::Isi>,
}
impl std::fmt::Debug for Lembar {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.write_str("Lembar")
    }
}
impl Lembar {
    fn new() -> Self {
        let k = Koleksi::new(KOLEKSI);
        let bawah = BawahLaut::new(&k);
        let kostum = [
            Kostum::pemandu(),
            Kostum::ilmuwan(),
            Kostum::penjelajah(),
            Kostum::musim_dingin(),
            Kostum::antariksa(),
            Kostum::pelajar(),
            Kostum::kapten(),
        ];
        Self {
            tempat: vec![
                (
                    "museum",
                    tempat::museum(&k, 0x9c4a3c),
                    0,
                    Gerak::Menjelaskan,
                ),
                ("ruang kerja", tempat::ruang_kerja(&k), 5, Gerak::Berpikir),
                ("kelas", tempat::kelas(&k), 5, Gerak::Memegang),
                ("lab", tempat::lab(&k), 1, Gerak::Menunjuk),
                ("studio", tempat::studio(&k, 0xe8b04a), 0, Gerak::Diam),
                (
                    "alam siang",
                    tempat::alam(&k, Waktu::Siang),
                    2,
                    Gerak::Mengangkat,
                ),
                (
                    "alam senja",
                    tempat::alam(&k, Waktu::Senja),
                    2,
                    Gerak::Melambai,
                ),
                (
                    "alam malam",
                    tempat::alam(&k, Waktu::Malam),
                    2,
                    Gerak::Takut,
                ),
                ("salju", tempat::salju(&k), 3, Gerak::Senang),
                ("bulan", tempat::bulan(&k), 4, Gerak::Melambai),
                (
                    "jalan siang",
                    tempat::jalan(&k, Waktu::Siang),
                    5,
                    Gerak::MenunjukSamping,
                ),
                (
                    "jalan malam",
                    tempat::jalan(&k, Waktu::Malam),
                    5,
                    Gerak::Kaget,
                ),
                ("laut siang", Laut::langit(&k, Waktu::Siang), 6, Gerak::Diam),
                (
                    "laut badai",
                    Laut::langit(&k, Waktu::Mendung),
                    6,
                    Gerak::Diam,
                ),
                ("bawah laut", bawah.dasar.clone(), 4, Gerak::Menjelaskan),
                ("tanda", tempat::studio(&k, 0x3c6a8c), 1, Gerak::AngkatBahu),
            ],
            tokoh: kostum.iter().map(|q| Tokoh::new(KOLEKSI, q)).collect(),
            laut: Laut::new(),
            bawah,
            font: std::fs::read(MONTSERRAT).unwrap_or_default(),
            lukisan: Arc::new(
                Texture::decode(
                    &std::fs::read(format!("{KOLEKSI}/langit/langit-senja.jpg"))
                        .unwrap_or_default(),
                )
                .unwrap_or_else(|_| Texture::from_fn(2, 2, |_, _| Rgb::WHITE)),
            ),
            benda: [Benda::Buku(0xb83a34), Benda::KacaPembesar]
                .map(|b| b.muat(&k))
                .to_vec(),
        }
    }
}
impl Video for Lembar {
    const FPS: usize = 30;
    const WIDTH: usize = 2160;
    const HEIGHT: usize = 1920;
    const BACKGROUND_COLOR: Color = Color::WHITE;
    fn duration(&self) -> Duration<'_> {
        Duration::Seconds(8.)
    }
    fn audio(&self) -> AudioMap<'_> {
        AudioMap::from(Vec::<AudioTrack>::new())
    }
    fn render_frame<'a>(&'a self, frame: Frame, ctx: &FFramesContext<'a, '_>) -> Svgr<'a> {
        let t = frame.index as f32 / 30.;
        let hal = if t < 4. { 0 } else { 8 };
        let sel = self.tempat.iter().enumerate().skip(hal).take(8).map(|(i, (nama, dasar, orang, g))| {
            let (x, y) = ((i % 4) as f32 * 540., (i % 8 / 4) as f32 * 960.);
            let mut s = dasar.clone();
            let mut k = Kamera::BADAN.di(0., 0.72, 0.).arah(5., 4.);
            let u = t % 4.;
            let laut = nama.starts_with("laut");
            if laut {
                self.laut.pasang(&mut s, u, if *nama == "laut badai" { 2.2 } else { 1. });
                k = Kamera::UTUH.di(0., 0.6, 0.).jarak(9.);
            } else {
                let tokoh = &self.tokoh[*orang];
                let geser = if *nama == "studio" { vec3(-0.62, 0., 0.3) } else { Vec3::ZERO };
                let o = tokoh.pasang(&mut s, &Naskah::new([(0., *g)]), u, geser, 0.);
                tokoh.wajah(&mut s, &o, ctx, None);
                match *nama {
                    "museum" => {
                        papan::lukisan(&mut s, self.lukisan.clone(), (1.5, 0.95), vec3(0., 1.95, -1.93), 0.);
                    }
                    "ruang kerja" => papan::awan_pikiran(&mut s, Some(self.lukisan.clone()), vec3(0.12, 1.62, 0.), o.kepala + vec3(0.12, 0.20, 0.05), u),
                    "kelas" => tokoh.genggam(&mut s, &o, true, &self.benda[0], Quat::IDENTITY),
                    "alam siang" => tokoh.genggam(&mut s, &o, true, &self.benda[1], Quat::IDENTITY),
                    "studio" => {
                        let b = |n: &str, v, w, m| Batang { nama: n.to_owned(), nilai: v, satuan: " m".to_owned(), warna: w, mulai: m };
                        papan::grafik(&mut s, &self.font, &[b("Everest", 8849., 0x3f78c8, 0.2), b("Mauna Kea", 10210., 0xd8402c, 0.6)], (10210., 1.35), vec3(0.32, 0., -0.5), u);
                        k = Kamera::UTUH.di(0., 0.72, 0.).jarak(6.);
                    }
                    "tanda" => {
                        s.add(papan::tanda(false, vec3(-0.32, 1.45, 0.), u - 0.3));
                        s.add(papan::panah(vec3(0.38, 1.25, 0.), 0., u - 0.5));
                        s.add(papan::hantam(Arc::new(papan::huruf(&self.font, "SALAH!", 0.25)), Material::standard(0xf4f0e8).roughness(0.4).clearcoat(0.5), vec3(0., 0.05, 0.75), u - 0.2));
                    }
                    "salju" => tempat::salju_turun(&mut s, u),
                    "bawah laut" => self.bawah.hidup(&mut s, u),
                    _ => {}
                }
            }
            let gambar = hypoverum::kamera::perender(540, 960).render(&s, &Kamera { kabur: k.kabur * 0.5, ..k }.kamera());
            svgr!(<g>
                <image href={gambar.href()} x={x} y={y} width="540" height="960" />
                <text x={x + 12.} y={y + 26.} font-family="Montserrat" font-weight="900" font-size="20" fill="#ffffff">{*nama}</text>
            </g>)
        }).collect::<Vec<_>>();
        svgr!(<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2160 1920" width="2160" height="1920">{sel}</svg>)
    }
}
fn main() -> std::process::ExitCode {
    let video = Lembar::new();
    cli::new(
        &video,
        RenderOptions {
            load_system_fonts: true,
            ..Default::default()
        },
    )
    .renderers(fframes_skia_renderer::cli::SkiaRenderers::default())
    .run()
}
