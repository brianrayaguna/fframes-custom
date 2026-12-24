//! Satu model per detik, untuk memeriksa pustaka setelah kodenya berubah.
//! `cargo run --example galeri -- strip all -n 11 -o output/galeri.png`
use fframes::{
    Color, Duration, FFramesContext, Frame, RenderOptions, Svgr, Video, cli, svgr, three_d::*,
};
use geografi_pustaka::{bahan, bentuk::*, kota, laut, udara};

#[derive(Debug)]
struct Galeri {
    scenes: Vec<(&'static str, Scene, Vec3, f32)>,
    renderer: Renderer,
}
fn read(name: &str) -> Vec<u8> {
    let path = format!("{}/tekstur/{name}", env!("CARGO_MANIFEST_DIR"));
    std::fs::read(&path).unwrap_or_else(|e| panic!("{path}: {e}. Jalankan alat/tekstur.py dahulu."))
}
fn scene(parts: Vec<Part>) -> Scene {
    let mut s = Scene::new()
        .environment(Environment::studio())
        .background(Background::Transparent);
    s.add(Node::light(Light::sun(
        Rgb::WHITE,
        3.0,
        vec3(-3.0, 6.0, 4.0),
    )));
    for (g, m) in parts {
        s.add(Node::mesh(g, m));
    }
    s
}
impl Galeri {
    fn new() -> Self {
        let ripple = bahan::data(&read("riak.png"));
        let sea = bahan::water(bahan::color(&read("air.jpg")), ripple.clone());
        let lava = bahan::lava(
            bahan::color(&read("lava.jpg")),
            bahan::color(&read("lava-nyala.jpg")),
            bahan::data(&read("lava-normal.png")),
        );
        let rock = bahan::rock(
            bahan::color(&read("batu.jpg")),
            bahan::data(&read("batu-normal.png")),
        );
        let paint = || paint(0xffffff).double_sided();
        let surface = grid(120, 120, |u, v| {
            let (x, z) = (u * 8. - 4., v * 8. - 4.);
            (vec3(x, laut::swell(x, z, 0.), z), vec2(x * 0.15, z * 0.15))
        });
        let mut cloud = scene(vec![]);
        let mut bits = vec![];
        udara::puff(
            &mut bits,
            Vec3::ZERO,
            1.,
            3,
            0.35,
            Rgb::WHITE,
            Rgb::hex(0x9fc4d6),
        );
        udara::wisp(&mut bits, vec3(0., -1.1, 0.), 0.8, 5, 0.15, Rgb::WHITE);
        cloud.add(Node::particles(bits, Blending::Normal));
        let mut town = vec![];
        for i in 0..3 {
            let x = i as f32 * 0.9 - 0.9;
            for (g, m) in kota::building(i, 1.2) {
                town.push((g.translate(x, 0., 0.), m));
            }
            for (g, m) in kota::tree(i) {
                town.push((g.translate(x + 0.42, 0., 0.35), m));
            }
        }
        let mut pit = kota::soil();
        pit = pit
            .into_iter()
            .map(|(g, m)| (g.translate(0., 1.3, 0.), m))
            .collect();
        pit.push(kota::crater());
        let reef = vec![
            (laut::fish(0xff8a1f).translate(0., 1.4, 0.), paint()),
            (
                laut::coral(3).translate(-0.6, 0., 0.),
                Material::standard(0xff6f61).roughness(0.6),
            ),
            (
                laut::weed(5).translate(0.6, 0., 0.),
                Material::standard(0x3fa35a).double_sided(),
            ),
        ];
        let y = |v: f32| vec3(0., v, 0.);
        Self {
            scenes: vec![
                ("kota::monas", scene(kota::monas()), y(3.), 15.),
                ("kota::building, tree", scene(town), y(0.6), 6.5),
                ("kota::soil, crater", scene(pit), y(0.6), 6.),
                (
                    "laut::ship",
                    scene(laut::ship(bahan::color(&read("lambung.jpg")))),
                    y(0.4),
                    11.,
                ),
                ("laut::duck", scene(laut::duck()), y(0.35), 4.),
                ("laut::fish, coral, weed", scene(reef), y(0.7), 5.),
                (
                    "laut::gull",
                    scene(vec![(laut::gull(0.4), paint())]),
                    Vec3::ZERO,
                    6.,
                ),
                (
                    "udara::satellite",
                    scene(udara::satellite(&ripple)),
                    Vec3::ZERO,
                    13.,
                ),
                ("udara::puff, wisp", cloud, y(-0.3), 9.),
                ("bahan::water", scene(vec![(surface, sea)]), Vec3::ZERO, 11.),
                (
                    "bahan::lava, rock",
                    scene(vec![
                        (lump(1., 0.14).translate(0., 1.1, 0.), lava),
                        (lump(4., 0.14).translate(0., -1.3, 0.), rock),
                    ]),
                    Vec3::ZERO,
                    10.,
                ),
            ],
            renderer: Renderer::new(1080, 1080).tone_mapping(ToneMapping::Aces),
        }
    }
}
impl Video for Galeri {
    const FPS: usize = 30;
    const WIDTH: usize = 1080;
    const HEIGHT: usize = 1080;
    const BACKGROUND_COLOR: Color = Color::BLACK;
    fn duration(&self) -> Duration<'_> {
        Duration::Seconds(self.scenes.len() as f32)
    }
    fn audio(&self) -> fframes::AudioMap<'_> {
        fframes::AudioMap::none()
    }
    fn render_frame<'a>(&'a self, frame: Frame, _: &FFramesContext<'a, '_>) -> Svgr<'a> {
        let i = (frame.index / 30).min(self.scenes.len() - 1);
        let (name, scene, target, distance) = &self.scenes[i];
        let turn = 25. + (frame.index % 30) as f32 * 2.;
        let camera = Camera::perspective(32.).orbit(*target, *distance, turn, 16.);
        let image = self.renderer.render(scene, &camera);
        svgr!(<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" width="1080" height="1080">
            <rect width="1080" height="1080" fill="#4a8fb0" />
            <image href={image.href()} width="1080" height="1080" />
            <text x="540" y="1030" font-family="Arial" font-size="48" fill="#ffffff" text-anchor="middle">{*name}</text>
        </svg>)
    }
}
fn main() -> std::process::ExitCode {
    let video = Galeri::new();
    let options = RenderOptions {
        load_system_fonts: true,
        ..Default::default()
    };
    cli::new(&video, options).run()
}
