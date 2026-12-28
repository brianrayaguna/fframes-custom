//! 16:9: the three sizes of the figure with a title and a caption, one second each.
//! `cargo run --release --example datar -- --renderer gpu strip -n 6`
use fframes::captions::CaptionTrack;
use fframes::cli;
use fframes::three_d::*;
use fframes::{
    AudioMap, AudioTrack, Color, Duration, FFramesContext, Frame, MediaDirectory, RenderOptions,
    Svgr, Video, svgr,
};
use hypoverum::judul::{KUNING, PUTIH};
use hypoverum::{
    Gerak, Judul, Kamera, Kanvas, Kata, Koleksi, Kostum, Letak, Naskah, Peralihan, Tokoh,
    kamera::perender, tempat,
};

const KOLEKSI: &str = concat!(
    env!("CARGO_MANIFEST_DIR"),
    "/../../../projects/aset-bersama"
);
const CAPTION: &str = r#"{"cues":[
 {"start":0.0,"end":1.0,"words":[{"text":"Seluruh","start":0.0,"end":0.4},{"text":"tubuh","start":0.4,"end":1.0}]},
 {"start":1.0,"end":2.0,"words":[{"text":"Setengah","start":1.0,"end":1.4},{"text":"badan","start":1.4,"end":2.0}]},
 {"start":2.0,"end":3.0,"words":[{"text":"Wajah","start":2.0,"end":3.0}]}]}"#;

struct Datar {
    tokoh: Tokoh,
    kelas: Scene,
    judul: Judul,
    kata: Kata,
    peralihan: Peralihan,
}
impl std::fmt::Debug for Datar {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.write_str("Datar")
    }
}
impl Datar {
    fn new() -> Self {
        let k = Koleksi::new(KOLEKSI);
        let fon = std::fs::read(format!("{KOLEKSI}/fonts/Montserrat-Black.ttf")).expect("font");
        let track = CaptionTrack::from_json(CAPTION).expect("caption");
        Self {
            tokoh: Tokoh::new(KOLEKSI, &Kostum::pelajar()),
            kelas: tempat::kelas(&k),
            judul: Judul::new(&fon).kanvas(Kanvas::DATAR),
            kata: Kata::untuk(&track, Kanvas::DATAR),
            peralihan: Peralihan::untuk(Kanvas::DATAR),
        }
    }
}
impl Video for Datar {
    const FPS: usize = 30;
    const WIDTH: usize = 1920;
    const HEIGHT: usize = 1080;
    const BACKGROUND_COLOR: Color = Color::BLACK;
    fn duration(&self) -> Duration<'_> {
        Duration::Seconds(3.)
    }
    fn audio(&self) -> AudioMap<'_> {
        AudioMap::from(Vec::<AudioTrack>::new())
    }
    fn render_frame<'a>(&'a self, mut frame: Frame, ctx: &FFramesContext<'a, '_>) -> Svgr<'a> {
        let t = frame.seconds();
        let mut s = self.kelas.clone();
        // The figure stands on the left third and looks at the title.
        let k = match t {
            t if t < 1. => Kamera::UTUH_DATAR,
            t if t < 2. => Kamera::BADAN_DATAR,
            _ => Kamera::WAJAH_DATAR,
        };
        let geser = k.jarak * 0.13;
        let k = k.di(geser, k.tuju.y, 0.);
        let naskah = Naskah::new([(0., Gerak::Menjelaskan)]);
        let o = self.tokoh.pasang(&mut s, &naskah, t, Vec3::ZERO, 0.26);
        self.tokoh.wajah(&mut s, &o, ctx, None);
        let kamera = k.dorong(t.fract(), 0.03).kamera();
        let baris: &[&[_]] = &[&[("16", KUNING, 1.2), (" : 9", PUTIH, 0.8)]];
        let letak = Letak::di(1380., 420., 1.2, 170.).miring(-12., 0., 3.);
        self.judul.tulis(&mut s, &kamera, baris, letak, t);
        let g = perender(Self::WIDTH, Self::HEIGHT).render(&s, &kamera);
        let film = self.peralihan.film(&frame);
        let kata = self.kata.gambar(&mut frame, ctx);
        svgr!(<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">
            <image href={g.href()} x="0" y="0" width="1920" height="1080" />
            {film}
            {kata}
        </svg>)
    }
}
fn main() -> std::process::ExitCode {
    let folder =
        MediaDirectory::read_folder(format!("{KOLEKSI}/illustrations/teluk/media")).expect("media");
    let media = folder.process_media_source().expect("media");
    cli::new(
        &Datar::new(),
        RenderOptions {
            media: Some(&media),
            ..Default::default()
        },
    )
    .renderers(fframes_skia_renderer::cli::SkiaRenderers::default())
    .run()
}
