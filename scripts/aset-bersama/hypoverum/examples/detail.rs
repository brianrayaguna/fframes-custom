//! Title, caption and grips: `cargo run --release --example detail -- --renderer gpu strip -n 6`.
use fframes::captions::CaptionTrack;
use fframes::cli;
use fframes::three_d::*;
use fframes::{
    AudioMap, AudioTrack, Color, Duration, FFramesContext, Frame, MediaDirectory, RenderOptions,
    Svgr, Video, svgr,
};
use hypoverum::benda::Isi;
use hypoverum::judul::{KUNING, PUTIH};
use hypoverum::{
    Benda, Gerak, Judul, Kamera, Kata, Koleksi, Kostum, Letak, Naskah, Pegang, Tokoh,
    kamera::perender, tempat,
};

const KOLEKSI: &str = concat!(
    env!("CARGO_MANIFEST_DIR"),
    "/../../../projects/aset-bersama"
);
const CAPTION: &str = r#"{"cues":[
 {"start":0.0,"end":1.0,"words":[{"text":"Tas","start":0.0,"end":0.4},{"text":"ditinggal","start":0.4,"end":1.0}]},
 {"start":1.0,"end":2.0,"words":[{"text":"hampir","start":1.0,"end":1.4},{"text":"setengahnya","start":1.4,"end":2.0}]}]}"#;

struct Detail {
    tokoh: Tokoh,
    studio: Scene,
    koper: Isi,
    kaca: Isi,
    judul: Judul,
    kata: Kata,
}
impl std::fmt::Debug for Detail {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.write_str("Detail")
    }
}
impl Detail {
    fn new() -> Self {
        let k = Koleksi::new(KOLEKSI);
        let fon = std::fs::read(format!("{KOLEKSI}/fonts/Montserrat-Black.ttf")).expect("font");
        Self {
            tokoh: Tokoh::new(KOLEKSI, &Kostum::pelajar()),
            studio: tempat::studio(&k, 0x2f5f7a),
            koper: Benda::Koper.muat(&k),
            kaca: Benda::KacaPembesar.muat(&k),
            judul: Judul::new(&fon),
            kata: Kata::dari(&CaptionTrack::from_json(CAPTION).expect("caption")),
        }
    }
}
fn taruh(s: &mut Scene, isi: &Isi, p: Vec3, q: Quat) {
    let g = s.add(Node::group().with_position(p).with_rotation(q));
    for (a, m) in isi {
        s.add_to(g, Node::mesh(a.clone(), m.clone()));
    }
}
impl Video for Detail {
    const FPS: usize = 30;
    const WIDTH: usize = 1080;
    const HEIGHT: usize = 1920;
    const BACKGROUND_COLOR: Color = Color::BLACK;
    fn duration(&self) -> Duration<'_> {
        Duration::Seconds(2.)
    }
    fn audio(&self) -> AudioMap<'_> {
        AudioMap::from(Vec::<AudioTrack>::new())
    }
    fn render_frame<'a>(&'a self, mut frame: Frame, ctx: &FFramesContext<'a, '_>) -> Svgr<'a> {
        let t = frame.seconds();
        let mut s = self.studio.clone();
        let o = self
            .tokoh
            .pasang(&mut s, &Naskah::new([(0., Gerak::Diam)]), t, Vec3::ZERO, 0.);
        // The point of the thing and that of the hand are the same.
        let koper = vec3(-0.34, 0.47, 0.10);
        taruh(&mut s, &self.koper, koper, Quat::from_rotation_y(0.4));
        self.tokoh
            .pegang(&mut s, &o, false, Pegang::jinjing(koper, 0.));
        let kaca = vec3(0.30, 0.66, 0.26);
        taruh(&mut s, &self.kaca, kaca, Quat::IDENTITY);
        let genggam = Pegang::di(
            kaca,
            vec3(-0.45, 0.1, 0.9),
            vec3(-0.9, 0., -0.45),
            [0.7, 1.0, 1.05, 1.05],
        );
        self.tokoh.pegang(&mut s, &o, true, genggam);
        self.tokoh.wajah(&mut s, &o, ctx, None);
        let kamera = Kamera::BADAN.dorong(t, 0.06).kamera();
        let letak = Letak::di(540., 250., 2.4, 170.).miring(-14., 0., 4.);
        let baris: &[&[_]] = &[&[("208", KUNING, 1.2), (" dari 419", PUTIH, 0.7)]];
        self.judul.tulis(&mut s, &kamera, baris, letak, t - 0.1);
        let g = perender(1080, 1920).render(&s, &kamera);
        let kata = self.kata.gambar(&mut frame, ctx);
        svgr!(<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920">
            <image href={g.href()} x="0" y="0" width="1080" height="1920" />
            {kata}
        </svg>)
    }
}
fn main() -> std::process::ExitCode {
    // Only Montserrat Black: another weight of the family would be measured instead.
    let folder =
        MediaDirectory::read_folder(format!("{KOLEKSI}/illustrations/teluk/media")).expect("media");
    let media = folder.process_media_source().expect("media");
    cli::new(
        &Detail::new(),
        RenderOptions {
            media: Some(&media),
            ..Default::default()
        },
    )
    .renderers(fframes_skia_renderer::cli::SkiaRenderers::default())
    .run()
}
