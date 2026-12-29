//! Lembar sembilan raut. Jalankan dari proyek yang memakai contoh daftar.py.
use std::process::ExitCode;

use fframes::{
    AudioMap, Color, CombinedMediaProvider, Duration, FFramesContext, Frame, MediaDirectory,
    MediaProvider, RenderOptions, Svgr, Video, cli, svgr,
};
use fframes_skia_renderer::{SkiaCpuCtx, SkiaFFramesRenderer, SkiaPipelineConfig};
use hypoverum::{
    Kam, Kanvas, Taruh,
    wajah::{Mimik, Raut, Tokoh},
};

#[rustfmt::skip]
#[path = "../src/daftar.rs"]
mod daftar;

const KAMERA: Kam = Kam {
    kanvas: Kanvas {
        lebar: 320.,
        tinggi: 300.,
    },
    x: 0.,
    y: 0.,
    z: 0.,
    dongak: 0.,
    toleh: 0.,
    miring: 0.,
    f: 1200.,
};

fn kepala<'a>(ctx: &FFramesContext<'a, '_>, tokoh: Tokoh, mimik: Mimik, id: u32) -> Svgr<'a> {
    // Samakan jari-jari wajah di layar meski resolusi kedua gambar berbeda.
    let jarak = KAMERA.f * tokoh.kepala.r / (104. * tokoh.lembar.ppt);
    tokoh
        .dari_kepala()
        .taruh(ctx, &KAMERA, [0., jarak, 0.], Taruh::default(), mimik, id)
}

#[derive(Debug)]
struct LembarRaut;

impl Video for LembarRaut {
    const FPS: usize = 60;
    const WIDTH: usize = 2560;
    const HEIGHT: usize = 1440;
    const BACKGROUND_COLOR: Color = Color::BLACK;

    fn duration(&self) -> Duration<'_> {
        Duration::Frames(80)
    }

    fn audio(&self) -> AudioMap<'_> {
        AudioMap::none()
    }

    fn render_frame<'a>(&'a self, frame: Frame, ctx: &FFramesContext<'a, '_>) -> Svgr<'a> {
        let pasangan = Raut::SEMUA
            .into_iter()
            .enumerate()
            .map(|(i, raut)| {
                let mut mimik = raut.pada(frame.index);
                if raut == Raut::Bicara {
                    mimik.buka = 0.78;
                }
                let id = 2 * i as u32;
                let kiri = kepala(ctx, daftar::KURIR, mimik, id);
                let kanan = kepala(ctx, daftar::ATASAN, mimik, id + 1);
                let letak = format!("translate({} {})", 640 * (i % 3), 360 * (i / 3));
                svgr!(<g transform={letak}>
                <rect x="6" y="6" width="628" height="294" fill="#efdfc5"/>
                <g clip-path="url(#potret)">{kiri}</g>
                <g transform="translate(320 0)" clip-path="url(#potret)">{kanan}</g>
                <text x="320" y="341" font-family="Montserrat" font-weight="900"
                    font-size="29" fill="#fff2dc" text-anchor="middle">{raut.nama()}</text>
            </g>)
            })
            .collect::<Vec<_>>();
        svgr!(<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080"
            width={Self::WIDTH} height={Self::HEIGHT}>
            <defs><clipPath id="potret"><rect x="6" y="6" width="308" height="294"/></clipPath></defs>
            <rect width="1920" height="1080" fill="#291e22"/>
            {pasangan}
        </svg>)
    }
}

fn main() -> Result<ExitCode, Box<dyn std::error::Error>> {
    let gambar = MediaDirectory::read_folder("film")?;
    let huruf = MediaDirectory::read_folder("media")?;
    let film = gambar.process_media_source()?;
    let fon = huruf.process_media_source()?;
    let media = CombinedMediaProvider::from([&film as &dyn MediaProvider, &fon]);
    let ctx = SkiaCpuCtx::new(LembarRaut::WIDTH, LembarRaut::HEIGHT);
    let backend = SkiaFFramesRenderer::new_cpu(&ctx, SkiaPipelineConfig::default())?;
    let opsi = RenderOptions {
        media: Some(&media),
        ..Default::default()
    };
    Ok(cli::new(&LembarRaut, opsi).backend(backend).run())
}
