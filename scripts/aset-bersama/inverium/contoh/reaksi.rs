//! Uji enam detik pada gambar contoh/adegan_lain.py. Rujuk panduan gerak untuk perintahnya.
use std::{env, error::Error, fs, path::PathBuf};

use fframes::{
    AudioMap, Color, Duration, FFramesContext, Frame, MediaDirectory, Previewer, RenderOptions,
    Svgr, Video, media::CaptionTrack, svgr,
};
use fframes_skia_renderer::{SkiaCpuCtx, SkiaFrameRenderer};
use inverium::{Arahan, Kamera, Kuas, Nada, Rangkaian, Saat, Sambung};

struct Reaksi {
    kuas: Kuas,
    adegan: Rangkaian<'static>,
}

// Waktu kata sintetis untuk menguji sambungan tanpa rekaman.
const CONTOH: &str = r#"{"cues":[{"start":0,"end":5.2,"words":[
    {"text":"Lihat","start":0,"end":0.5},
    {"text":"api!","start":2,"end":2.4},
    {"text":"Takut?","start":4.5,"end":5.2}
]}]}"#;

fn susun(kata: &CaptionTrack) -> Result<Rangkaian<'static>, String> {
    let kamera = |x, y, zum| Kamera { x, y, zum };
    let mut tunjuk = Arahan::baru(
        Saat::Awal,
        "tinta.png",
        Sambung::Potong(kamera(960., 540., 1.)),
        Nada::KERTAS,
    );
    // Telapak berhenti di dekat pusat, lalu menjadi pusat rembesan.
    tunjuk.tujuan = Some(Kamera::bidik((1169., 553.), (1040., 560.), 1.25));
    let mut api = Arahan::baru(
        Saat::Kata("api"),
        "malam.png",
        Sambung::Rembes {
            pusat: (1040., 560.),
            lama: 24,
        },
        Nada::MALAM,
    );
    api.tujuan = Some(Kamera::bidik((745., 621.), (760., 600.), 1.18));
    api.tahan = 6;
    let wajah = Arahan::baru(
        Saat::Kata("takut"),
        "dekat.png",
        Sambung::Potong(kamera(960., 540., 1.)),
        Nada::MALAM,
    );
    Rangkaian::susun(kata, 0, 6 * Reaksi::FPS, &[tunjuk, api, wajah])
}

impl Video for Reaksi {
    const FPS: usize = inverium::FPS;
    const WIDTH: usize = 1280;
    const HEIGHT: usize = 720;
    const BACKGROUND_COLOR: Color = Color::BLACK;

    fn duration(&self) -> Duration<'_> {
        Duration::Frames(self.adegan.panjang())
    }

    fn audio(&self) -> AudioMap<'_> {
        self.adegan.aksen().collect()
    }

    fn render_frame<'a>(&'a self, f: Frame, ctx: &FFramesContext<'a, '_>) -> Svgr<'a> {
        let isi = self
            .adegan
            .pada(f.index)
            .lukis(&self.kuas, &f, ctx, |nama, lokal, p| {
                // Tatapan mendahului reaksi. Tahan kamera selama perubahan wajah.
                let nama = match (nama, lokal) {
                    ("dekat.png", 0..=4) => "ragu.png",
                    ("dekat.png", 5..=8) => "lirik.png",
                    _ => nama,
                };
                p.gambar_skala(ctx, nama, 0., 0., 1., 1.)
            });
        svgr!(<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720"
            viewBox="0 0 1920 1080">{isi}</svg>)
    }
}

fn main() -> Result<(), Box<dyn Error>> {
    let folder = PathBuf::from(env::args_os().nth(1).ok_or("Perlu folder gambar uji")?);
    let files = MediaDirectory::read_folder(&folder)?;
    let media = files.process_media_source()?;
    let json = env::args_os().nth(2).map(fs::read_to_string).transpose()?;
    let kata = CaptionTrack::from_json(json.as_deref().unwrap_or(CONTOH))?;
    let video = Reaksi {
        kuas: Kuas::new(),
        adegan: susun(&kata)?,
    };
    video.adegan.periksa_media(&media)?;
    for nama in video
        .adegan
        .batas()
        .map(|(_, n)| n)
        .chain(["ragu.png", "lirik.png"])
    {
        if !media.images.contains_key(nama) {
            return Err(format!("Lukisan hilang: {nama}").into());
        }
    }
    let batas: Vec<_> = video
        .adegan
        .batas()
        .map(|(i, nama)| {
            println!("F{i} {nama}");
            i
        })
        .collect();
    let [_, api, wajah] = batas[..] else {
        return Err("Perlu tiga bidikan".into());
    };
    let akhir = video.adegan.panjang() - 1;
    let periksa = [
        0,
        api - 1,
        api,
        api + 7,
        api + 12,
        api + 17,
        api + 23,
        api + 24,
        wajah - 1,
        wajah,
        wajah + 5,
        wajah + 9,
        akhir,
    ];
    let options = RenderOptions {
        media: Some(&media),
        ..Default::default()
    };
    let mut preview = Previewer::new(&video, &options)?;
    let cpu = SkiaCpuCtx::new(Reaksi::WIDTH, Reaksi::HEIGHT);
    let mut renderer = SkiaFrameRenderer::new(&cpu);
    let out = folder.join("tinjauan");
    fs::create_dir_all(&out)?;
    for i in 0..=akhir {
        let frame = preview.render(i, &mut renderer)?;
        if periksa.contains(&i) {
            frame.save_png(out.join(format!("f{i:03}.png")))?;
        }
    }
    Ok(())
}
