#[cfg(feature = "dynamic-linking")]
use fframes_dylib as _;
use NAMA_KRAT::{Episode, HEIGHT, WIDTH};
use fframes::{
    CombinedMediaProvider, EncoderOptions, MediaDirectory, MediaProvider, RenderOptions, cli,
    pix_fmt::YuvMatrix,
};
use fframes_skia_renderer::{SkiaFFramesRenderer, metal::SkiaMetalCtx};
use inverium::Film;
use std::process::ExitCode;

fn main() -> Result<ExitCode, Box<dyn std::error::Error>> {
    let akar = env!("CARGO_MANIFEST_DIR");
    // Lukisan diurai saat tampil. Suara, fon, label dan derau di media/ dimuat di awal.
    let film = Film::buka(format!("{akar}/film"))?;
    let folder = MediaDirectory::read_folder(format!("{akar}/media"))?;
    let umum = folder.process_media_source()?;
    let media = CombinedMediaProvider::from([&umum as &dyn MediaProvider, &film]);
    let video = Episode::new(&film)?;
    video.adegan.periksa_media(&media)?;
    let gpu = SkiaMetalCtx::new(WIDTH, HEIGHT)?;
    Ok(cli::new(
        &video,
        RenderOptions {
            media: Some(&media),
            video_encoder_options: EncoderOptions {
                preferred_encoder: Some("libx264"),
                codec_params: Some(&[("crf", "18"), ("preset", "medium"), ("bf", "2")]),
                gop_size: (inverium::FPS / 2) as i32,
                color_matrix: YuvMatrix::Bt709,
                ..Default::default()
            },
            audio_encoder_options: EncoderOptions {
                sample_rate: 48000,
                bitrate: Some(384_000),
                ..Default::default()
            },
            ..Default::default()
        },
    )
    .backend(SkiaFFramesRenderer::new_metal(&gpu, Default::default())?)
    .preview(fframes_native_player::cli_preview)
    .run())
}
