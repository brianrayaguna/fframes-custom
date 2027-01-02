use fframes::{
    AudioMap, Color, Duration, DynamicMediaProvider, FFramesContext, Frame, Previewer,
    RenderOptions, Svgr, Video, rendered_image, svgr,
};
use fframes_skia_renderer::{SkiaCpuCtx, SkiaFrameRenderer};
use inverium::{Kuas, Nada};

#[derive(Default)]
struct Uji(Kuas);

impl Video for Uji {
    const FPS: usize = 24;
    const WIDTH: usize = 480;
    const HEIGHT: usize = 270;
    const BACKGROUND_COLOR: Color = Color::BLACK;

    fn duration(&self) -> Duration<'_> {
        Duration::Frames(27)
    }
    fn audio(&self) -> AudioMap<'_> {
        AudioMap::none()
    }
    fn render_frame<'a>(&'a self, f: Frame, ctx: &FFramesContext<'a, '_>) -> Svgr<'a> {
        if f.index == 26 {
            let nada = Nada {
                sumber: [960., 540.],
                kuat: 0.5,
                cahaya: [1.; 3],
                saturasi: 1.,
                ..Nada::SIANG
            };
            let warna = self.0.penyatu(&f, ctx, nada, (0., 0.));
            return svgr!(<svg xmlns="http://www.w3.org/2000/svg" width="480" height="270"
                viewBox="0 0 1920 1080">
                <rect width="960" height="1080" fill="#000000"/>
                <rect x="960" width="960" height="1080" fill="#808080"/>
                {warna}</svg>);
        }
        let tinta = self.0.rembes(
            &f,
            ctx,
            "uji",
            f.seconds(),
            (960., 540.),
            1160.,
            None,
            svgr!(<rect width="1920" height="1080" fill="#ffffff" />),
        );
        let warna = (f.index == 25).then(|| self.0.penyatu(&f, ctx, Nada::MALAM, (0., 0.)));
        svgr!(<svg xmlns="http://www.w3.org/2000/svg" width="480" height="270"
            viewBox="0 0 1920 1080">{tinta}{warna}</svg>)
    }
}

#[test]
fn rembes_bertahap_dan_penyatu_menggelapkan_tepi() {
    let mut media = DynamicMediaProvider::default();
    media.images.insert(
        "derau.png".into(),
        rendered_image(
            1024,
            1024,
            [0, 0, 0, 255, 255, 255, 255, 255].repeat(1024 * 512),
        ),
    );
    let video = Uji::default();
    let opsi = RenderOptions {
        media: Some(&media),
        ..Default::default()
    };
    let mut preview = Previewer::new(&video, &opsi).unwrap();
    let cpu = SkiaCpuCtx::new(Uji::WIDTH, Uji::HEIGHT);
    let mut renderer = SkiaFrameRenderer::new(&cpu);
    let mut terakhir = 0;
    for i in 0..=26 {
        let frame = preview.render(i, &mut renderer).unwrap();
        let terang = frame
            .pixels
            .as_chunks::<4>()
            .0
            .iter()
            .filter(|p| p[0] > 127)
            .count();
        let luas = Uji::WIDTH * Uji::HEIGHT;
        match i {
            0 => assert_eq!(terang, 0),
            12 => assert!((luas / 4..luas * 3 / 4).contains(&terang), "{terang}"),
            23 | 24 => assert!(terang > luas * 99 / 100),
            25 => assert!(frame.pixels[0] < 220),
            26 => {
                let piksel = |x: usize| frame.pixels[(135 * Uji::WIDTH + x) * 4];
                assert_eq!(piksel(230), 0, "siluet terangkat");
                assert!(piksel(250) > 140, "cahaya tidak mengenai bidang tengah");
            }
            _ => {}
        }
        if i <= 24 {
            assert!(terang >= terakhir);
        }
        terakhir = terang;
    }
}
