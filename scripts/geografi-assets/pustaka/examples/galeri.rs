//! Satu model per detik, untuk memeriksa pustaka setelah kodenya berubah.
//! Model dari berkas dibaca dari `projects/geografi-assets`.
//! `cargo run --example galeri -- strip all -n 32 -o output/galeri.png`
use fframes::{
    Color, Duration, FFramesContext, Frame, RenderOptions, Svgr, Video, cli, svgr, three_d::*,
};
use geografi_pustaka::{bahan, bentuk::*, cuaca, kota, laut, medan, muat, tokoh, tumbuhan, udara};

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
fn koleksi(name: &str) -> String {
    format!(
        "{}/../../../projects/geografi-assets/{name}",
        env!("CARGO_MANIFEST_DIR")
    )
}
fn kayu(name: &str) -> Material {
    muat::kulit(koleksi("textures/polyhaven"), name, 1.)
}
/// Semua `.glb` di satu folder, berjajar dan disamakan tingginya.
fn jajar(folder: &str) -> Scene {
    let mut s = scene(vec![]);
    let mut files: Vec<_> = std::fs::read_dir(koleksi(folder))
        .expect("koleksi")
        .map(|f| f.expect("berkas").path())
        .filter(|f| f.extension().is_some_and(|e| e == "glb"))
        .collect();
    files.sort();
    let kolom = (files.len() as f32).sqrt().ceil() as usize;
    for (i, f) in files.iter().enumerate() {
        let parts = muat::isi(&muat::glb(f));
        let (mut lo, mut hi) = (Vec3::MAX, Vec3::MIN);
        for (g, _) in &parts {
            let b = g.bounds();
            (lo, hi) = (lo.min(b.min), hi.max(b.max));
        }
        let k = 0.9 / (hi - lo).max_element();
        let c = (lo + hi) * 0.5;
        let p = vec3(
            (i % kolom) as f32 - (kolom - 1) as f32 * 0.5,
            (kolom - 1) as f32 * 0.5 - (i / kolom) as f32,
            0.,
        );
        for (g, m) in parts {
            s.add(Node::mesh(g, m).with_position(p - c * k).scaled(k));
        }
    }
    s
}
fn tokoh_scene() -> Scene {
    let mut s = scene(vec![(Geometry::floor(8., 8.), paint(0x7d8f72))]);
    let buka = |n: &str| tokoh::Orang {
        m: muat::glb(koleksi(&format!("models/tokoh/{n}.glb"))),
    };
    let (pilot, anak, tani) = (buka("paniai-pilot"), buka("paniai-anak"), buka("tani"));
    let i = tokoh::berdiri(
        &mut s,
        &pilot,
        vec3(-1.5, 0., 0.),
        0.,
        "m_idle_neutral_01",
        0.5,
        1.,
    );
    tokoh::helm(&mut s, &pilot, &i);
    let i = tokoh::berdiri(
        &mut s,
        &anak,
        vec3(-0.6, 0., 0.),
        0.,
        "m_idle_neutral_01",
        0.5,
        1.,
    );
    let arah = vec3(2., 3., 3.);
    tokoh::tengok(&mut s, &anak, &i, arah, 1.);
    tokoh::tunjuk(&mut s, &anak, &i, "R", arah, 1.);
    tokoh::jongkok(&mut s, &tani, vec3(0.4, 0., 0.), 0., 0., 0.5);
    tokoh::tanam(&mut s, &tani, vec3(1.5, 0., 0.), 0.6, 0., 1.);
    s
}
/// Klip dari `models/gerak`, dengan pose yang berbeda untuk tiap tokoh.
fn gerak_scene(daftar: &[(&str, &str, f32)]) -> Scene {
    let mut s = scene(vec![(Geometry::floor(14., 8.), paint(0x7d8f72))]);
    for (n, (nama, klip, t)) in daftar.iter().enumerate() {
        let mut o = tokoh::Orang {
            m: muat::glb(koleksi(&format!("models/tokoh/{nama}.glb"))),
        };
        o.muat_gerak(koleksi("models/gerak"), &[klip]);
        o.di_tempat(klip);
        let p = vec3(
            (n % 5) as f32 * 1.1 - 2.45 + (n / 5) as f32 * 0.55,
            0.,
            (n / 5) as f32 * -1.4,
        );
        o.taruh(&mut s, p, 0.35, klip, *t, (0., 0.));
    }
    s
}
/// Semua bahan di `textures/polyhaven` pada bola.
fn bola_bahan() -> Scene {
    let mut s = scene(vec![]);
    let mut nama: Vec<String> = std::fs::read_dir(koleksi("textures/polyhaven"))
        .expect("koleksi")
        .filter_map(|f| {
            let f = f.expect("berkas").file_name().into_string().ok()?;
            f.strip_suffix("-arm.jpg").map(str::to_owned)
        })
        .collect();
    nama.sort();
    for (i, n) in nama.iter().enumerate() {
        let g = muat::skala_uv(Geometry::sphere(0.44, 64, 40), 2., 1.);
        let p = vec3((i % 5) as f32 - 2., 2. - (i / 5) as f32, 0.);
        s.add(Node::mesh(g, kayu(n)).with_position(p));
    }
    s
}
/// Benda uji di bawah satu HDRI: logam, plastik putih, dan kayu.
fn cahaya(nama: &str) -> Scene {
    let mut s = Scene::new()
        .environment(muat::langit(
            koleksi(&format!("langit/hdri/{nama}.hdr")),
            1.,
        ))
        .background(Background::Environment { blur: 0. });
    for (x, m) in [
        (-1.1, Material::metal(0xffffff, 0.05)),
        (0., Material::standard(0xe8e8e8).roughness(0.6)),
        (1.1, kayu("weathered_planks")),
    ] {
        s.add(Node::mesh(Geometry::sphere(0.5, 64, 40), m).at(x, 0., 0.));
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
        let white = || paint(0xffffff).double_sided();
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
            (laut::fish(0xff8a1f).translate(0., 1.4, 0.), white()),
            (
                laut::coral(3).translate(-0.6, 0., 0.),
                Material::standard(0xff6f61).roughness(0.6),
            ),
            (
                laut::weed(5).translate(0.6, 0., 0.),
                Material::standard(0x3fa35a).double_sided(),
            ),
        ];
        let daun = || Material::standard(0xffffff).roughness(0.9).double_sided();
        let batang = || Material::standard(0x6b5238).roughness(0.9);
        let mut kebun = vec![
            (
                tumbuhan::rumpun(1, 26, 0.02, 0.35, 0.8, 5, 0.1).translate(-1.6, 0., 0.8),
                daun(),
            ),
            (
                tumbuhan::rimbun(2, 260, 0.3, 0x13280c, 0x64802f)
                    .scale(0.5, 0.5, 0.5)
                    .translate(-0.4, 0.4, 0.9),
                daun(),
            ),
            (tumbuhan::tunas(3).translate(0.6, 0., 0.9), daun()),
            (
                tumbuhan::semak(4, 40, 0.6).translate(1.6, 0., 0.8),
                Material::standard(0x6f9a45).double_sided(),
            ),
        ];
        let mut pasang = |(a, b): (Geometry, Geometry), x: f32, k: f32, m: Material| {
            kebun.push((a.scale(k, k, k).translate(x, 0., -0.8), batang()));
            kebun.push((b.scale(k, k, k).translate(x, 0., -0.8), m));
        };
        pasang(tumbuhan::bakau(5), -2., 0.6, daun());
        pasang(
            tumbuhan::kelapa(6, 6.),
            0.,
            0.4,
            Material::standard(0x7fa84a).double_sided(),
        );
        pasang(
            tumbuhan::pohon(7, 6., 5000, 0.35),
            2.,
            0.45,
            Material::standard(0x6f9a45).double_sided(),
        );
        let bukit = medan::Medan {
            z: (0..128 * 128)
                .map(|i| fbm(vec3((i % 128) as f32 * 0.05, 0., (i / 128) as f32 * 0.05)))
                .collect(),
            w: 128,
            h: 128,
            sx: 8.,
            sz: 8.,
            k: 1.6,
            dasar: 0.,
        };
        let jalur: Vec<Vec2> = (0..120)
            .map(|i| vec2(i as f32 / 119., 0.5 + 0.12 * (i as f32 * 0.07).sin()))
            .collect();
        let mut lembah = scene(vec![
            (bukit.jala(160, 160), paint(0x6d7f4c)),
            (
                medan::pita_medan(&bukit, &jalur, 0.03, |_| 0.16),
                Material::standard(0xffc845).emissive(0xffc845, 0.5),
            ),
        ]);
        let hutan = tumbuhan::Hutan::new(
            (0..20_000)
                .map(|i| tumbuhan::Pohon {
                    p: bukit.dunia(vec2(hash(i, 1), hash(i, 2) * 0.42), 0.),
                    s: 0.03 + 0.03 * hash(i, 3),
                    putar: hash(i, 4) * 6.,
                    c: Rgb::hex(0x3c5e2e).lerp(Rgb::hex(0x7f9450), hash(i, 5)),
                    v: i % 3,
                })
                .collect(),
        );
        hutan.pasang(
            &mut lembah,
            &Camera::perspective(32.).orbit(vec3(0., 0.6, 0.), 12., 35., 16.),
        );
        let ikan = laut::Kawanan::new(&muat::glb(koleksi("models/alam/ikan.glb")));
        let mut gerombol = scene(vec![]);
        let semua: Vec<_> = (0..40)
            .map(|i| {
                let p = vec3(hash(i, 1) - 0.5, hash(i, 2) - 0.5, hash(i, 3) - 0.5) * 3.;
                (muat::trs(p, 0.3, 0.7), hash(i, 4), Rgb::WHITE)
            })
            .collect();
        ikan.pasang(&mut gerombol, &semua);
        let mut badai = scene(vec![(Geometry::floor(6., 6.), paint(0x2d4650))]);
        cuaca::hujan(
            &mut badai,
            Vec3::ZERO,
            vec3(5., 4., 5.),
            900,
            12.,
            9.,
            0.008,
            0.6,
        );
        cuaca::percik(&mut badai, Vec3::ZERO, 5., 5., 160, 12., 2.5);
        let perahu = laut::outrigger(kayu("blue_painted_planks"), kayu("weathered_planks"));
        let mut kampung = scene(vec![]);
        kota::rumah(
            &mut kampung,
            Vec3::ZERO,
            (3., 2.4, 1.6),
            &kayu("dark_wooden_planks"),
            &kayu("thatch_roof_angled"),
        );
        let bendera = vec![(
            kain(0.4, 0.).translate(-0.5, 0.35, 0.),
            paint(0xd8322a).double_sided(),
        )];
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
                    scene(vec![(laut::gull(0.4), white())]),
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
                ("laut::outrigger", scene(perahu), y(0.3), 13.),
                ("laut::Kawanan", gerombol, Vec3::ZERO, 8.),
                ("tumbuhan", scene(kebun), y(1.), 10.),
                ("medan, tumbuhan::Hutan", lembah, y(0.6), 12.),
                ("cuaca::hujan, percik", badai, y(1.4), 10.),
                ("kota::rumah", kampung, y(1.2), 9.),
                ("bentuk::kain", scene(bendera), Vec3::ZERO, 2.6),
                ("tokoh: pose", tokoh_scene(), y(0.8), 7.),
                ("models/tokoh", jajar("models/tokoh"), Vec3::ZERO, 9.5),
                ("models/alam", jajar("models/alam"), y(-0.2), 8.),
                ("models/benda", jajar("models/benda"), y(-0.2), 8.),
                ("models/karang", jajar("models/karang"), Vec3::ZERO, 7.),
                (
                    "models/gerak: jalan, duduk",
                    gerak_scene(&[
                        ("tani", "m_walk_neutral_01", 0.3),
                        ("musim-ambon", "f_run_neutral", 0.25),
                        ("batas-ukur-a", "m_walk_start", 0.7),
                        ("nelayan", "m_sit_down_chair_01", 2.),
                        ("paniai-anak", "m_run_neutral", 0.5),
                        ("paniai-perempuan", "f_walk_slow_01", 0.4),
                        ("alor-warga", "m_turn_left_90", 1.2),
                        ("musim-ibu", "f_walk_stroll_01", 0.9),
                        ("alor-tua", "m_crouch_out", 1.),
                        ("batas-inggris", "m_walk_fast_01", 0.6),
                    ]),
                    y(0.75),
                    10.,
                ),
                (
                    "models/gerak: isyarat",
                    gerak_scene(&[
                        ("tani", "m_cheer_01", 3.),
                        ("musim-ambon", "f_claphands_01", 3.),
                        ("batas-ukur-a", "m_documents_note", 4.),
                        ("alor-peneliti", "m_take_picture", 3.),
                        ("paniai-anak", "m_gestic_laugh_low", 3.),
                        ("paniai-perempuan", "f_gestic_talk_sad_01", 6.),
                        ("alor-warga", "m_gestic_talk_angry_01", 8.),
                        ("musim-ibu", "f_gestic_listen_accept_01", 1.),
                        ("batas-belanda", "m_gestic_presentation_right_01", 5.),
                        ("batas-inggris", "m_idle_waiting_01", 6.),
                    ]),
                    y(0.75),
                    10.,
                ),
                ("models/bahan", bola_bahan(), Vec3::ZERO, 10.),
                (
                    "langit: pantai siang",
                    cahaya("spiaggia_di_mondello"),
                    Vec3::ZERO,
                    6.,
                ),
                (
                    "langit: pantai pagi",
                    cahaya("umhlanga_sunrise"),
                    Vec3::ZERO,
                    6.,
                ),
                (
                    "langit: hutan hujan",
                    cahaya("rainforest_trail"),
                    Vec3::ZERO,
                    6.,
                ),
                (
                    "langit: mendung",
                    cahaya("overcast_soil_puresky"),
                    Vec3::ZERO,
                    6.,
                ),
                (
                    "langit: senja",
                    cahaya("belfast_sunset_puresky"),
                    Vec3::ZERO,
                    6.,
                ),
                (
                    "langit: berawan",
                    cahaya("kloofendal_48d_partly_cloudy_puresky"),
                    Vec3::ZERO,
                    6.,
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
        // Model berjajar dan tokoh dilihat dari depan agar tidak saling menutupi.
        let (turn, pitch) = match name.split([':', '/']).next() {
            Some("models" | "langit") => (0., 4.),
            Some("tokoh") => (12., 10.),
            _ => (25. + (frame.index % 30) as f32 * 2., 16.),
        };
        let camera = Camera::perspective(32.).orbit(*target, *distance, turn, pitch);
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
