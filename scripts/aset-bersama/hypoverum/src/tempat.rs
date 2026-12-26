//! Places in 3D. Each is a [`Scene`] built once; clone it in every frame and put figures in.
//!
//! The figure stands at the origin and the camera looks along -Z. Furniture is scaled to the
//! height of the figure.
use fframes::three_d::*;
use pustaka_bersama::{bentuk::Part, laut, muat};
use std::f32::consts::{FRAC_PI_2, PI, TAU};
use std::sync::Arc;

/// Furniture of the real size becomes this large.
pub const SKALA: f32 = 0.74;

#[derive(Debug, Clone, Copy, PartialEq)]
pub enum Waktu {
    Siang,
    Senja,
    Malam,
    Mendung,
}
/// The shared collection, `projects/aset-bersama`.
#[derive(Debug, Clone)]
pub struct Koleksi(pub String);
impl Koleksi {
    pub fn new(folder: impl Into<String>) -> Self {
        Self(folder.into())
    }
    fn tekstur(&self) -> String {
        format!("{}/textures/polyhaven", self.0)
    }
    pub fn kulit(&self, nama: &str, n: f32) -> Material {
        muat::kulit(self.tekstur(), nama, n)
    }
    fn cahaya(&self, nama: &str, kuat: f32) -> Environment {
        muat::langit(format!("{}/langit/hdri/{nama}.hdr", self.0), kuat)
    }
    /// A model of the collection, for example `perabot/koper`, as parts in its own space.
    pub fn model(&self, nama: &str) -> Vec<Part> {
        muat::isi(&muat::glb(format!("{}/models/{nama}.glb", self.0)))
    }
    /// Puts a model with the middle of its base at `p`; `tinggi` is its height in meters.
    pub fn taruh(&self, s: &mut Scene, nama: &str, p: Vec3, yaw: f32, tinggi: f32) -> NodeId {
        let parts = self.model(nama);
        let b = parts.iter().fold(Aabb::EMPTY, |a, q| a.union(q.0.bounds()));
        let k = tinggi / (b.max.y - b.min.y).max(1e-6);
        let c = (b.min + b.max) * 0.5;
        let id = s.add(Node::group().with_position(p).rotate_y(yaw).scaled(k));
        for (g, m) in parts {
            s.add_to(id, Node::mesh(g.translate(-c.x, -b.min.y, -c.z), m));
        }
        id
    }
}
fn cat(w: u32, kasar: f32) -> Material {
    Material::standard(w).roughness(kasar)
}
/// Warm light from the upper left in front.
fn surya(warna: u32, kuat: f32, dari: Vec3) -> Node {
    Node::light(Light::sun(Rgb::hex(warna), kuat, dari))
}
fn dinding(s: &mut Scene, w: f32, h: f32, p: Vec3, yaw: f32, m: &Material, ubin: f32) {
    s.add(
        Node::mesh(muat::bidang(w, h, ubin), m.clone())
            .with_position(p + Vec3::Y * h * 0.5)
            .rotate_y(yaw)
            .shadows(false, true),
    );
}
/// Panels, a rail and a skirting board along a wall of width `w`.
fn lambri(s: &mut Scene, w: f32, tinggi: f32, p: Vec3, yaw: f32, m: &Material) {
    let mut g = vec![
        muat::skala_uv(Geometry::cuboid(w, tinggi, 0.03), w, tinggi).translate(
            0.,
            tinggi * 0.5,
            0.,
        ),
        Geometry::rounded_box(w, 0.045, 0.085, 0.015, 3).translate(0., tinggi, 0.01),
        Geometry::rounded_box(w, 0.12, 0.06, 0.012, 3).translate(0., 0.06, 0.01),
    ];
    let n = (w / 0.62).round().max(1.) as usize;
    for i in 0..n {
        let x = (i as f32 + 0.5) / n as f32 * w - w * 0.5;
        g.push(
            bingkai_datar(w / n as f32 - 0.16, tinggi - 0.30, 0.030, 0.02).translate(
                x,
                tinggi * 0.5 + 0.04,
                0.015,
            ),
        );
    }
    s.add(
        Node::mesh(Geometry::merge(g), m.clone())
            .with_position(p)
            .rotate_y(yaw)
            .shadows(false, true),
    );
}
/// Rectangular moulding with mitred corners. `profil` runs from the opening outwards as
/// `(distance, height)`.
pub fn bingkai_profil(w: f32, h: f32, profil: &[(f32, f32)]) -> Geometry {
    let sudut = [(-1., -1.), (1., -1.), (1., 1.), (-1., 1.)];
    let n = profil.len() as u32;
    let mut p = vec![];
    for k in 0..4 {
        for (a, b) in [sudut[k], sudut[(k + 1) % 4]]
            .into_iter()
            .map(|s: (f32, f32)| s)
        {
            for (d, z) in profil {
                p.push(vec3(a * (w * 0.5 + d), b * (h * 0.5 + d), *z));
            }
        }
    }
    let mut ix = vec![];
    for k in 0..4 {
        for i in 0..n - 1 {
            let a = k * 2 * n + i;
            let b = a + n;
            ix.extend([a, a + 1, b + 1, a, b + 1, b]);
        }
    }
    Geometry::new(p, vec![], vec![], ix).smooth(35.)
}
fn bingkai_datar(w: f32, h: f32, l: f32, z: f32) -> Geometry {
    bingkai_profil(
        w.max(0.05) - 2. * l,
        h.max(0.05) - 2. * l,
        &[(0., 0.), (l * 0.3, z * 0.9), (l * 0.7, z), (l, 0.)],
    )
}
/// Sky picture behind everything, `pusat` turns it. The horizon lies at eye level.
fn kubah_langit(k: &Koleksi, nama: &str, pusat: f32, terang: f32) -> Node {
    let t = Texture::decode(&muat::berkas(format!("{}/langit/{nama}.jpg", k.0))).expect("langit");
    let (nu, nv, r) = (48_u32, 16_u32, 70_f32);
    let (mut p, mut n, mut uv, mut ix) = (vec![], vec![], vec![], vec![]);
    for j in 0..=nv {
        for i in 0..=nu {
            let (u, v) = (i as f32 / nu as f32, j as f32 / nv as f32);
            // The panorama is squeezed into the third of the circle that the camera sees.
            let (a, e) = ((u - 0.5) * TAU / 3., (40. - v * 41.5_f32).to_radians());
            let d = vec3(a.sin() * e.cos(), e.sin(), -a.cos() * e.cos());
            p.push(d * r);
            n.push(-d);
            uv.push(vec2(u * 0.96 + pusat, v * 0.985));
            if i < nu && j < nv {
                let q = j * (nu + 1) + i;
                ix.extend([q, q + nu + 1, q + nu + 2, q, q + nu + 2, q + 1]);
            }
        }
    }
    Node::mesh(
        Geometry::new(p, n, uv, ix),
        Material::unlit(Rgb::WHITE * terang)
            .map(t)
            .double_sided()
            .no_fog(),
    )
    .shadows(false, false)
}
/// Even pseudo-random numbers in 0..1.
pub fn acak(i: usize, j: usize) -> f32 {
    let x = ((i * 374_761_393 + j * 668_265_263) as f32 * 1.031).sin() * 43_758.547;
    (x - x.floor()).clamp(0., 1.)
}

/// Hall with panelled walls, parquet, a chandelier and busts. Hang pictures at z -1.95 with
/// [`crate::papan::lukisan`].
pub fn museum(k: &Koleksi, warna: u32) -> Scene {
    let mut s = Scene::new()
        .environment(k.cahaya("entrance_hall", 0.62))
        .background(Background::Color(Rgb::hex(0x1a1210)))
        .reflector(Reflector::floor());
    let mut tembok = k.kulit("beige_wall_001", 1.);
    tembok.color = Rgb::hex(warna);
    let kayu = Material {
        color: Rgb::hex(0x9a7458),
        ..k.kulit("wood_cabinet_worn_long", 0.8)
    };
    let lantai = k.kulit("herringbone_parquet", 1.).reflection(0.22);
    s.add(Node::mesh(muat::lantai(9., 9., 1.5), lantai).shadows(false, true));
    for (w, p, yaw) in [
        (7., vec3(0., 0., -2.), 0.),
        (8., vec3(-2.6, 0., 1.), FRAC_PI_2),
        (8., vec3(2.6, 0., 1.), -FRAC_PI_2),
    ] {
        dinding(&mut s, w, 4.4, p, yaw, &tembok, 2.2);
        lambri(&mut s, w, 0.72, p, yaw, &kayu);
    }
    s.add(
        Node::mesh(Geometry::rounded_box(7., 0.14, 0.12, 0.03, 3), kayu.clone())
            .at(0., 3.3, -1.95)
            .shadows(false, true),
    );
    for x in [-1.75, 1.75] {
        s.add(
            Node::mesh(
                Geometry::rounded_box(0.36, 0.74, 0.36, 0.02, 4),
                cat(0xd8d0c4, 0.55),
            )
            .at(x, 0.37, -1.35),
        );
        k.taruh(
            &mut s,
            "perabot/patung-dada",
            vec3(x, 0.74, -1.35),
            -x.signum() * 0.35,
            0.52,
        );
        k.taruh(
            &mut s,
            "perabot/lampu-dinding",
            vec3(x * 0.72, 1.75, -1.86),
            0.,
            0.26,
        );
        s.add(Node::light(Light::point(Rgb::hex(0xffc988), 2.2, 3.4)).at(x * 0.72, 1.9, -1.55));
    }
    let l = k.model("perabot/lampu-kristal");
    let id = s.add(
        Node::group()
            .at(0., 2.75, -0.8)
            .rotate_x(-FRAC_PI_2)
            .scaled(0.0095),
    );
    for (g, m) in l {
        s.add_to(id, Node::mesh(g, m).shadows(false, true));
    }
    s.add(surya(0xffe6c4, 1.9, vec3(-2.2, 4.2, 4.)));
    s
}
/// Study with books, a desk, a lamp and a clock.
pub fn ruang_kerja(k: &Koleksi) -> Scene {
    let mut s = Scene::new()
        .environment(k.cahaya("art_studio", 0.62))
        .background(Background::Color(Rgb::hex(0x2a2622)));
    let mut tembok = k.kulit("beige_wall_001", 1.);
    tembok.color = Rgb::hex(0x9fb0a4);
    let kayu = Material {
        color: Rgb::hex(0xc8a888),
        ..k.kulit("wood_cabinet_worn_long", 0.8)
    };
    s.add(
        Node::mesh(muat::lantai(9., 9., 1.6), k.kulit("dark_wooden_planks", 1.))
            .shadows(false, true),
    );
    for (w, p, yaw) in [
        (7., vec3(0., 0., -1.9), 0.),
        (8., vec3(-2.3, 0., 1.), FRAC_PI_2),
        (8., vec3(2.3, 0., 1.), -FRAC_PI_2),
    ] {
        dinding(&mut s, w, 3.6, p, yaw, &tembok, 2.2);
        s.add(
            Node::mesh(
                Geometry::rounded_box(w, 0.11, 0.05, 0.01, 3).translate(0., 0.055, 0.02),
                kayu.clone(),
            )
            .with_position(p)
            .rotate_y(yaw)
            .shadows(false, true),
        );
    }
    for x in [-1.42, 1.42] {
        k.taruh(&mut s, "perabot/rak-buku", vec3(x, 0., -1.68), 0., 1.72);
        buku(&mut s, vec3(x, 0., -1.62), 1.72);
    }
    k.taruh(&mut s, "perabot/meja-kantor", vec3(0., 0., -1.25), 0., 0.62);
    k.taruh(&mut s, "perabot/laptop", vec3(0.02, 0.62, -1.22), PI, 0.27);
    k.taruh(
        &mut s,
        "perabot/lampu-meja",
        vec3(-0.52, 0.62, -1.3),
        0.8,
        0.52,
    );
    k.taruh(&mut s, "perabot/pot-besar", vec3(-1.0, 0., -0.75), 0., 0.62);
    k.taruh(
        &mut s,
        "perabot/jam-dinding",
        vec3(0., 1.72, -1.87),
        0.,
        0.36,
    );
    s.add(Node::light(Light::point(Rgb::hex(0xffc07a), 1.6, 2.4)).at(-0.45, 1.05, -1.15));
    s.add(surya(0xffeed6, 2.4, vec3(-3., 3.6, 3.2)));
    s
}
/// Rows of books on the shelves of `perabot/rak-buku`.
fn buku(s: &mut Scene, p: Vec3, tinggi: f32) {
    let warna = [
        0x7a2c28, 0x2f4a5c, 0x8a6a34, 0x3c5a3c, 0x5a3a5c, 0xb8a888, 0x2a2a34, 0xa04c2c,
    ];
    for (r, y) in [0.10, 0.29, 0.48, 0.67, 0.84].into_iter().enumerate() {
        let mut x = -0.48;
        let mut i = 0;
        while x < 0.44 {
            let a = |j| acak(r * 40 + i, j);
            let (w, h) = (0.022 + 0.026 * a(1), 0.17 + 0.07 * a(2));
            if a(3) > 0.10 {
                s.add(
                    Node::mesh(
                        Geometry::rounded_box(w * 0.94, h, 0.15, 0.004, 2).translate(
                            0.,
                            h * 0.5,
                            0.,
                        ),
                        cat(warna[(a(4) * 7.99) as usize], 0.7),
                    )
                    .with_position(p + vec3(x + w * 0.5, y * tinggi, 0.02 * a(5))),
                );
            }
            x += w;
            i += 1;
        }
    }
}
pub fn kelas(k: &Koleksi) -> Scene {
    let mut s = Scene::new()
        .environment(k.cahaya("art_studio", 0.8))
        .background(Background::Color(Rgb::hex(0x3a3630)));
    let mut tembok = k.kulit("beige_wall_001", 1.);
    tembok.color = Rgb::hex(0xe8d8b4);
    let kayu = k.kulit("wood_cabinet_worn_long", 0.8);
    s.add(
        Node::mesh(
            muat::lantai(9., 9., 1.6),
            k.kulit("herringbone_parquet", 1.),
        )
        .shadows(false, true),
    );
    for (w, p, yaw) in [
        (7., vec3(0., 0., -1.9), 0.),
        (8., vec3(-2.3, 0., 1.), FRAC_PI_2),
        (8., vec3(2.3, 0., 1.), -FRAC_PI_2),
    ] {
        dinding(&mut s, w, 3.6, p, yaw, &tembok, 2.2);
        s.add(
            Node::mesh(
                Geometry::rounded_box(w, 0.11, 0.05, 0.01, 3).translate(0., 0.055, 0.02),
                kayu.clone(),
            )
            .with_position(p)
            .rotate_y(yaw)
            .shadows(false, true),
        );
    }
    // The board: write on it with [`crate::papan::gambar`] at z -1.83.
    s.add(
        Node::mesh(
            Geometry::rounded_box(2.5, 1.35, 0.03, 0.01, 3),
            cat(0x2c4a3c, 0.85),
        )
        .at(0., 1.32, -1.86)
        .shadows(false, true),
    );
    s.add(
        Node::mesh(
            bingkai_profil(
                2.46,
                1.31,
                &[(0., 0.), (0.01, 0.045), (0.05, 0.05), (0.06, 0.)],
            ),
            kayu.clone(),
        )
        .at(0., 1.32, -1.86)
        .shadows(false, true),
    );
    s.add(Node::mesh(Geometry::rounded_box(2.4, 0.02, 0.09, 0.006, 2), kayu).at(0., 0.61, -1.80));
    for (x, z) in [(-1.25, -0.6), (1.25, -0.6), (-1.5, 0.7), (1.5, 0.7)] {
        k.taruh(&mut s, "perabot/meja-sekolah", vec3(x, 0., z), 0., 0.60);
        k.taruh(
            &mut s,
            "perabot/kursi-sekolah",
            vec3(x, 0., z + 0.42),
            PI,
            0.70,
        );
    }
    s.add(surya(0xfff2dc, 2.4, vec3(-3., 3.6, 3.2)));
    s
}
pub fn lab(k: &Koleksi) -> Scene {
    let mut s = Scene::new()
        .environment(k.cahaya("brown_photostudio_02", 0.75))
        .background(Background::Color(Rgb::hex(0x202a30)))
        .reflector(Reflector::floor());
    let mut tembok = k.kulit("beige_wall_001", 0.6);
    tembok.color = Rgb::hex(0xa8d4e0);
    s.add(
        Node::mesh(
            muat::lantai(9., 9., 1.),
            cat(0x8a989c, 0.35).reflection(0.25),
        )
        .shadows(false, true),
    );
    for (w, p, yaw) in [
        (7., vec3(0., 0., -1.9), 0.),
        (8., vec3(-2.3, 0., 1.), FRAC_PI_2),
        (8., vec3(2.3, 0., 1.), -FRAC_PI_2),
    ] {
        dinding(&mut s, w, 3.6, p, yaw, &tembok, 2.6);
    }
    // Bench along the back wall.
    s.add(
        Node::mesh(
            Geometry::rounded_box(4.4, 0.05, 0.62, 0.012, 3),
            cat(0xe8eef0, 0.25).clearcoat(0.5),
        )
        .at(0., 0.66, -1.5),
    );
    for i in 0..6 {
        let x = -1.83 + i as f32 * 0.733;
        s.add(
            Node::mesh(
                Geometry::rounded_box(0.71, 0.60, 0.54, 0.012, 3),
                cat(0x5c8a94, 0.45),
            )
            .at(x, 0.33, -1.52),
        );
        s.add(
            Node::mesh(
                Geometry::rounded_box(0.16, 0.018, 0.02, 0.006, 3),
                Material::metal(0xd0d4d8, 0.3),
            )
            .at(x, 0.55, -1.24),
        );
    }
    k.taruh(
        &mut s,
        "perabot/alat-kimia",
        vec3(-0.78, 0.685, -1.45),
        0.2,
        0.52,
    );
    k.taruh(
        &mut s,
        "perabot/mikroskop",
        vec3(0.80, 0.685, -1.42),
        -0.6,
        0.46,
    );
    k.taruh(
        &mut s,
        "perabot/pembakar",
        vec3(-1.35, 0.685, -1.40),
        0.,
        0.24,
    );
    for (i, w) in [0x35c08a, 0xe8902c, 0x4a78e0, 0xd84a78]
        .into_iter()
        .enumerate()
    {
        for (g, m) in labu(w) {
            s.add(Node::mesh(g, m).at([1.25, 1.5, -1.6, -0.25][i], 0.685, -1.48 + 0.05 * i as f32));
        }
    }
    for y in [1.35, 1.72] {
        s.add(
            Node::mesh(
                Geometry::rounded_box(3.6, 0.035, 0.26, 0.008, 3),
                cat(0xdfe6e8, 0.4),
            )
            .at(0., y, -1.76),
        );
        for i in 0..15 {
            let a = |j| acak(i + (y * 100.) as usize, j);
            let (r, h) = (0.035 + 0.02 * a(1), 0.10 + 0.13 * a(2));
            let w = [0xd86a3a, 0x3a90a8, 0xe8c04a, 0x70a850, 0xf0ece0, 0x8a5ab0]
                [(a(3) * 5.99) as usize];
            s.add(
                Node::mesh(
                    Geometry::cylinder(r, r, h, 24).translate(0., h * 0.5, 0.),
                    cat(w, 0.25).clearcoat(0.6),
                )
                .at(-1.65 + i as f32 * 0.235, y + 0.018, -1.76),
            );
            s.add(
                Node::mesh(
                    Geometry::cylinder(r * 0.6, r * 0.6, 0.03, 20),
                    cat(0x24282c, 0.5),
                )
                .at(-1.65 + i as f32 * 0.235, y + 0.03 + h, -1.76),
            );
        }
    }
    s.add(surya(0xf4faff, 2.2, vec3(-2.6, 4., 3.6)));
    s
}
/// Conical flask, 0.22 m high.
pub fn labu(w: u32) -> Vec<Part> {
    let g = |p: &[(f32, f32)]| {
        Geometry::lathe(&p.iter().map(|p| vec2(p.0, p.1)).collect::<Vec<_>>(), 40).smooth(50.)
    };
    vec![
        (
            g(&[
                (0.001, 0.006),
                (0.060, 0.006),
                (0.066, 0.018),
                (0.044, 0.080),
                (0.001, 0.080),
            ]),
            Material::standard(w).roughness(0.15).emissive(w, 0.25),
        ),
        (
            g(&[
                (0.001, 0.),
                (0.066, 0.),
                (0.072, 0.016),
                (0.024, 0.145),
                (0.022, 0.20),
                (0.030, 0.212),
                (0.028, 0.217),
                (0.018, 0.20),
            ]),
            Material::standard(0xe4f4f8)
                .roughness(0.05)
                .clearcoat(1.)
                .opacity(0.28)
                .double_sided(),
        ),
    ]
}
/// Seamless backdrop in one color, for charts and things on their own.
pub fn studio(k: &Koleksi, warna: u32) -> Scene {
    let mut s = Scene::new()
        .environment(k.cahaya("brown_photostudio_02", 0.8))
        .background(Background::Color(Rgb::hex(warna)));
    let mut p = vec![vec2(6., 0.), vec2(-1.2, 0.)];
    p.extend((0..=16).map(|i| {
        let a = i as f32 / 16. * FRAC_PI_2;
        vec2(-1.2 - 1.6 * a.sin(), 1.6 - 1.6 * a.cos())
    }));
    p.push(vec2(-2.8, 7.));
    let mut v = vec![];
    for q in p.windows(2) {
        let t = |x: f32, q: Vec2| vec3(x, q.y, q.x);
        v.extend([
            t(-8., q[0]),
            t(8., q[0]),
            t(8., q[1]),
            t(-8., q[0]),
            t(8., q[1]),
            t(-8., q[1]),
        ]);
    }
    s.add(
        Node::mesh(
            Geometry::from_triangles(&v).smooth(40.),
            cat(warna, 0.85).double_sided(),
        )
        .shadows(false, true),
    );
    s.add(surya(0xfff4e4, 2.6, vec3(-2.6, 4.2, 4.)));
    s
}
/// Meadow with trees, bushes and rocks.
pub fn alam(k: &Koleksi, w: Waktu) -> Scene {
    let (hdr, kuat, langit, pusat, terang, matahari, warna, dari) = match w {
        Waktu::Siang => (
            "kloofendal_48d_partly_cloudy_puresky",
            0.75,
            "langit-teduh",
            0.02,
            1.05,
            3.2,
            0xfff2dc,
            vec3(-3., 4., 3.),
        ),
        Waktu::Senja => (
            "belfast_sunset_puresky",
            0.8,
            "langit-senja",
            0.02,
            0.95,
            2.6,
            0xffb070,
            vec3(-4., 2., 2.4),
        ),
        Waktu::Malam => (
            "dikhololo_night",
            1.6,
            "langit-senja",
            0.5,
            0.10,
            0.9,
            0x9ab8ff,
            vec3(-3., 4., 3.),
        ),
        Waktu::Mendung => (
            "overcast_soil_puresky",
            0.85,
            "langit-mendung",
            0.02,
            0.85,
            1.0,
            0xe8eef4,
            vec3(-2., 4., 3.),
        ),
    };
    let mut s = Scene::new().environment(k.cahaya(hdr, kuat));
    s.add(kubah_langit(k, langit, pusat, terang));
    s.add(
        Node::mesh(
            muat::lantai(140., 140., 2.2),
            Material {
                color: Rgb::hex(0xa8c878),
                ..k.kulit("aerial_grass_rock", 0.6)
            },
        )
        .shadows(false, true),
    );
    pepohonan(
        &mut s,
        &[
            (-3.0, -5.2, 4.2),
            (3.4, -6.4, 4.8),
            (-5.6, -10., 5.6),
            (1.0, -15., 5.),
            (7., -12., 5.8),
            (-1.8, -19., 6.),
            (-10., -17., 6.5),
            (11., -20., 7.),
            (4.4, -22., 6.4),
            (-6., -24., 6.6),
        ],
    );
    tabur(
        k,
        &mut s,
        "alam/batu",
        &[(1.35, -1.7, 0.36), (-1.2, -1.9, 0.24)],
        true,
    );
    rerumput(&mut s, 9000);
    s.fog = Some(Fog::Exp2 {
        color: Rgb::hex([0xb8cfe0, 0xd8b8a0, 0x101a30, 0x9aa4ac][w as usize]),
        density: 0.007,
    });
    if w == Waktu::Malam {
        s.add(Node::particles(bintang(260), Blending::Additive));
    }
    s.add(surya(warna, matahari, dari));
    s
}
fn bintang(n: usize) -> Vec<Particle> {
    (0..n)
        .map(|i| {
            let (a, e) = ((acak(i, 1) - 0.5) * 1.6, acak(i, 2) * 0.62 + 0.02);
            let p = vec3(a.sin() * e.cos(), e.sin(), -a.cos() * e.cos()) * 60.;
            Particle::new(
                p,
                0.03 + 0.05 * acak(i, 3).powi(3),
                Rgb::hex(0xe8f0ff) * (0.6 + 1.6 * acak(i, 4)),
            )
        })
        .collect()
}
/// Leafy trees at `(x, z, height)`.
pub fn pepohonan(s: &mut Scene, letak: &[(f32, f32, f32)]) {
    let kulit = cat(0x5a4230, 0.95);
    let daun = cat(0x7cb84a, 0.75).env_intensity(0.7).double_sided();
    for j in 0..3 {
        let sini: Vec<_> = letak
            .iter()
            .enumerate()
            .filter(|q| q.0 % 3 == j)
            .map(|(i, (x, z, h))| {
                Mat4::from_scale_rotation_translation(
                    Vec3::splat(h / 5.),
                    Quat::from_rotation_y(acak(i, 7) * TAU),
                    vec3(*x, 0., *z),
                )
            })
            .collect();
        if !sini.is_empty() {
            let (b, d) = pustaka_bersama::tumbuhan::pohon(j + 3, 5., 5200, 0.34);
            s.add(Node::instanced(
                b,
                kulit.clone(),
                Instances::new(sini.iter().copied()),
            ));
            s.add(Node::instanced(
                d,
                daun.clone(),
                Instances::new(sini.iter().copied()),
            ));
        }
    }
}
/// Tufts of grass around the figure, with small flowers. They stay out of the way of its feet.
pub fn rerumput(s: &mut Scene, n: usize) {
    let (mut p, mut c, mut ix) = (vec![], vec![], vec![]);
    for i in 0..16 {
        let a = |j| acak(i, j);
        let (sn, cs) = (a(1) * TAU).sin_cos();
        let kaki = vec3(cs, 0., sn) * 0.35 * a(2);
        let (h, rebah, l) = (0.6 + 0.4 * a(3), 0.15 + 0.40 * a(4), 0.035 + 0.02 * a(5));
        let o = p.len() as u32;
        for j in 0..4 {
            let t = j as f32 / 3.;
            let q = kaki + vec3(cs, 0., sn) * rebah * t * t + Vec3::Y * h * t * (1. - 0.2 * t);
            let w = vec3(-sn, 0., cs) * l * (1. - t * 0.92);
            p.extend([q - w, q + w]);
            let g = Rgb::hex(0x3c6420).lerp(Rgb::hex(0xa4cc50), t);
            c.extend([vec4(g.r(), g.g(), g.b(), 1.); 2]);
            if j < 3 {
                let b = o + j * 2;
                ix.extend([b, b + 1, b + 3, b, b + 3, b + 2]);
            }
        }
    }
    let mut g = Geometry::new(p.clone(), vec![Vec3::Y; p.len()], vec![], ix);
    g.colors = c;
    let titik = |i: usize| {
        let r = 0.42 + 11. * acak(i, 21).powf(1.4);
        let a = acak(i, 22) * TAU;
        let (x, z) = (r * a.sin(), r * a.cos() * 1.2 - 1.6);
        (x.abs() > 0.32 || !(-0.35..0.9).contains(&z)).then_some((x, z))
    };
    let letak: Vec<_> = (0..n)
        .filter_map(|i| {
            let (x, z) = titik(i)?;
            let h = 0.05 + 0.10 * acak(i, 23);
            Some(Mat4::from_scale_rotation_translation(
                vec3(h * 1.2, h, h * 1.2),
                Quat::from_rotation_y(acak(i, 24) * TAU),
                vec3(x, 0., z),
            ))
        })
        .collect();
    s.add(
        Node::instanced(
            g,
            cat(0xffffff, 0.9).env_intensity(0.7).double_sided(),
            Instances::new(letak),
        )
        .shadows(false, true),
    );
    let bunga: Vec<_> = (0..n / 40)
        .filter_map(|i| titik(i * 7 + 3).map(|q| (q, i)))
        .collect();
    let mut k = vec![];
    for i in 0..6 {
        let (sn, cs) = (i as f32 / 6. * TAU).sin_cos();
        k.push(
            Geometry::sphere(0.012, 10, 8)
                .scale(1., 0.35, 1.)
                .translate(cs * 0.014, 0.12, sn * 0.014),
        );
    }
    let i = Instances::new(
        bunga
            .iter()
            .map(|((x, z), _)| Mat4::from_translation(vec3(*x, 0., *z))),
    )
    .colors(
        bunga
            .iter()
            .map(|(_, i)| Rgb::hex([0xffffff, 0xffd84a, 0xf08ab0][i % 3])),
    );
    s.add(Node::instanced(Geometry::merge(k), cat(0xffffff, 0.8), i).shadows(false, true));
}
/// Copies of a model at `(x, z, height)`, each turned its own way.
pub fn tabur(k: &Koleksi, s: &mut Scene, nama: &str, letak: &[(f32, f32, f32)], bayang: bool) {
    let parts = k.model(nama);
    let b = parts.iter().fold(Aabb::EMPTY, |a, q| a.union(q.0.bounds()));
    let c = (b.min + b.max) * 0.5;
    for (g, m) in parts {
        let g = g.translate(-c.x, -b.min.y, -c.z);
        let i = Instances::new(letak.iter().enumerate().map(|(i, (x, z, h))| {
            let h = h / (b.max.y - b.min.y).max(1e-6);
            Mat4::from_scale_rotation_translation(
                Vec3::splat(h),
                Quat::from_rotation_y(acak(i, 7) * TAU),
                vec3(*x, -0.01, *z),
            )
        }));
        s.add(Node::instanced(g, m, i).shadows(bayang, true));
    }
}
/// Snowfield. Add [`salju_turun`] in every frame.
pub fn salju(k: &Koleksi) -> Scene {
    let mut s = Scene::new().environment(k.cahaya("snowy_park_01", 0.62));
    s.add(kubah_langit(k, "langit-teduh", 0.02, 0.9));
    s.add(Node::mesh(bukit(0.10, 3), k.kulit("snow_02", 1.)).shadows(false, true));
    tabur(
        k,
        &mut s,
        "alam/batu",
        &[(1.5, -2.2, 0.5), (-1.6, -2.8, 0.7), (2.8, -5., 1.2)],
        true,
    );
    let cemara: Vec<_> = (0..16)
        .map(|i| {
            (
                (acak(i, 1) - 0.5) * 16.,
                -4.5 - acak(i, 2) * 14.,
                2.2 + 1.6 * acak(i, 3),
            )
        })
        .filter(|p| p.0.abs() > 1.1)
        .collect();
    for (x, z, h) in cemara {
        for (g, m) in pohon_cemara() {
            s.add(Node::mesh(g, m).at(x, 0., z).scaled(h));
        }
    }
    s.fog = Some(Fog::Exp2 {
        color: Rgb::hex(0xb8cce0),
        density: 0.012,
    });
    s.add(surya(0xfff0e0, 2.1, vec3(-3., 3.4, 3.)));
    s
}
/// Snow-laden fir, 1 m high.
fn pohon_cemara() -> Vec<Part> {
    let mut hijau = vec![];
    let mut putih = vec![];
    for i in 0..5 {
        let f = i as f32 / 5.;
        let (r, y) = (0.30 * (1. - f * 0.82), 0.16 + f * 0.70);
        let kerucut = |r: f32, h: f32, y: f32| {
            let mut g = Geometry::cone(r, h, 40);
            for p in &mut g.positions {
                let a = p.x.atan2(p.z);
                let t = 1. + 0.10 * (a * 9. + i as f32).sin();
                (p.x, p.z) = (p.x * t, p.z * t);
            }
            g.compute_vertex_normals();
            g.translate(0., y + h * 0.5, 0.)
        };
        hijau.push(kerucut(r, 0.26, y));
        putih.push(kerucut(r * 0.80, 0.215, y + 0.052));
    }
    vec![
        (
            Geometry::cylinder(0.03, 0.04, 0.2, 14).translate(0., 0.1, 0.),
            cat(0x4a3428, 0.9),
        ),
        (Geometry::merge(hijau), cat(0x24483a, 0.9)),
        (Geometry::merge(putih), cat(0xf2f6fa, 0.75)),
    ]
}
/// Uneven ground that is flat around the figure.
fn bukit(tinggi: f32, benih: usize) -> Geometry {
    let mut g = muat::skala_uv(Geometry::floor_segments(80., 80., 160, 160), 0.4, 0.4);
    let b = benih as f32;
    for p in &mut g.positions {
        let r = vec2(p.x, p.z).length();
        let k = ((r - 0.9) / 3.).clamp(0., 1.);
        p.y += tinggi
            * k
            * ((p.x * 0.9 + b).sin() * (p.z * 0.7 + b * 2.).cos()
                + 0.5 * (p.x * 2.3 + p.z * 1.7 + b).sin())
            + 0.012 * k * (p.x * 7. + p.z * 5.).sin();
    }
    g.compute_vertex_normals();
    g
}
pub fn salju_turun(s: &mut Scene, t: f32) {
    let p = (0..420)
        .map(|i| {
            let a = |j| acak(i, j);
            let y = 3.4 - (a(1) * 3.6 + t * (0.45 + 0.4 * a(2))).rem_euclid(3.6);
            let x = (a(3) - 0.5) * 5. + 0.10 * (t * 1.3 + a(4) * 9.).sin();
            Particle::new(
                vec3(x, y, 2.4 - a(5) * 6.),
                0.006 + 0.010 * a(6),
                Rgb::hex(0xffffff) * 0.95,
            )
            .opacity(0.9)
        })
        .collect();
    s.add(Node::particles(p, Blending::Normal).shadows(false, false));
}
/// Surface of the moon under a black sky.
pub fn bulan(k: &Koleksi) -> Scene {
    let mut s = Scene::new()
        .environment(k.cahaya("dikhololo_night", 0.5))
        .background(Background::Color(Rgb::hex(0x020308)));
    s.add(
        Node::mesh(
            bukit(0.16, 5),
            Material {
                color: Rgb::hex(0xc8c8cc),
                ..k.kulit("moon_01", 0.6)
            },
        )
        .shadows(false, true),
    );
    tabur(
        k,
        &mut s,
        "perabot/batu-bulan",
        &[
            (-1.3, -1.6, 0.30),
            (1.6, -2.4, 0.5),
            (0.9, -4.5, 0.7),
            (-2.6, -4., 0.9),
            (2.2, 0.2, 0.14),
            (-0.9, 0.4, 0.08),
        ],
        true,
    );
    s.add(Node::particles(bintang(420), Blending::Additive));
    s.add(surya(0xffffff, 4.2, vec3(-4., 2.6, 2.)));
    s
}
/// Street between buildings.
pub fn jalan(k: &Koleksi, w: Waktu) -> Scene {
    let malam = w == Waktu::Malam;
    let mut s = Scene::new().environment(k.cahaya(
        if malam {
            "dikhololo_night"
        } else {
            "kloofendal_48d_partly_cloudy_puresky"
        },
        if malam { 1.4 } else { 0.7 },
    ));
    s.add(if malam {
        kubah_langit(k, "langit-senja", 0.5, 0.12)
    } else {
        kubah_langit(k, "langit-teduh", 0.02, 1.)
    });
    s.add(Node::mesh(muat::lantai(60., 60., 2.6), k.kulit("asphalt_02", 1.)).shadows(false, true));
    // The figure stands on the pavement; the road runs away beside it.
    let trotoar = Material::standard(0xffffff)
        .roughness(0.92)
        .env_intensity(0.6)
        .map(ubin());
    for x in [0., 5.6] {
        s.add(
            Node::mesh(
                muat::lantai(2.6, 44., 1.2).translate(x - 0.3, 0.003, -14.),
                trotoar.clone(),
            )
            .shadows(false, true),
        );
    }
    for i in 0..9 {
        s.add(
            Node::mesh(Geometry::cuboid(0.09, 0.004, 1.), cat(0xe8e4d8, 0.8))
                .at(2.65, 0.004, 2. - i as f32 * 2.6)
                .shadows(false, true),
        );
    }
    for i in 0..7 {
        for (x, yaw) in [(-3.4, FRAC_PI_2), (8.6, -FRAC_PI_2)] {
            let h = 3.4 + 2.8 * acak(i, 5);
            let g = s.add(Node::group().at(x, 0., -1.4 - i as f32 * 3.4).rotate_y(yaw));
            gedung(&mut s, g, h, i, malam);
        }
    }
    for z in [-1.7, -7., -12.] {
        k.taruh(&mut s, "perabot/lampu-jalan", vec3(0.75, 0., z), 0., 2.9);
        if malam {
            s.add(Node::light(Light::point(Rgb::hex(0xffc880), 9., 6.)).at(0.75, 2.7, z));
        }
    }
    pepohonan(&mut s, &[(-1.7, -5.5, 3.2), (-1.7, -12., 3.4)]);
    k.taruh(
        &mut s,
        "perabot/bangku-taman",
        vec3(-1.35, 0., -2.3),
        FRAC_PI_2,
        0.62,
    );
    s.fog = Some(Fog::Exp2 {
        color: Rgb::hex(if malam { 0x141c30 } else { 0xb8cfe0 }),
        density: 0.009,
    });
    s.add(if malam {
        surya(0x8aa8f0, 0.8, vec3(-2., 4., 3.))
    } else {
        surya(0xfff0d8, 3., vec3(2.4, 4., 3.4))
    });
    s
}
/// Worn paving stones, 4 x 4 in a square.
fn ubin() -> Texture {
    Texture::from_fn(768, 768, |u, v| {
        let (i, j) = ((u * 4.) as usize, (v * 4.) as usize);
        let (x, y) = ((u * 4.).fract(), (v * 4.).fract());
        let tepi = x.min(1. - x).min(y).min(1. - y);
        let bintik = acak((u * 768.) as usize, (v * 768.) as usize);
        let n = 0.50
            + 0.10 * acak(i * 5 + j, 3)
            + 0.05 * bintik
            + 0.03 * ((u * 25.).sin() * (v * 19.).cos());
        let n = n * (0.45 + 0.55 * ((tepi - 0.008) / 0.02).clamp(0., 1.));
        Rgb::linear(n, n * 0.965, n * 0.90)
    })
}
/// Shop front with windows, 3.2 m wide, facing +Z.
fn gedung(s: &mut Scene, g: NodeId, h: f32, i: usize, malam: bool) {
    let warna = [0xc88a6a, 0xe0c898, 0x9ab0b8, 0xd8a8a0, 0xb8c0a0][(acak(i, 1) * 4.99) as usize];
    s.add_to(
        g,
        Node::mesh(
            Geometry::rounded_box(3.3, h, 1.6, 0.02, 2).translate(0., h * 0.5, 0.),
            cat(warna, 0.9),
        ),
    );
    s.add_to(
        g,
        Node::mesh(
            Geometry::rounded_box(3.4, 0.14, 1.72, 0.03, 3),
            cat(0xf0e8d8, 0.7),
        )
        .at(0., h, 0.),
    );
    let tirai = [0xb83a34, 0x2f6a5a, 0x3a5a9a][i % 3];
    s.add_to(
        g,
        Node::mesh(
            Geometry::rounded_box(2.6, 0.05, 0.5, 0.02, 2).rotate_x(0.45),
            cat(tirai, 0.8),
        )
        .at(0., 1.32, 1.02),
    );
    let kaca = |nyala: bool| {
        if nyala {
            Material::standard(0xffd890)
                .roughness(0.3)
                .emissive(0xffc060, 1.4)
        } else {
            Material::standard(0x38505c).roughness(0.08).clearcoat(1.)
        }
    };
    s.add_to(
        g,
        Node::mesh(Geometry::rounded_box(2.3, 0.95, 0.03, 0.01, 2), kaca(malam)).at(0., 0.68, 0.80),
    );
    let n = ((h - 1.7) / 0.95) as usize;
    for y in 0..n {
        for x in 0..3 {
            let p = vec3(-1. + x as f32, 2.05 + y as f32 * 0.95, 0.80);
            s.add_to(
                g,
                Node::mesh(
                    Geometry::rounded_box(0.52, 0.66, 0.03, 0.01, 2),
                    kaca(malam && acak(i * 9 + y * 3 + x, 2) > 0.45),
                )
                .with_position(p),
            );
            s.add_to(
                g,
                Node::mesh(bingkai_datar(0.64, 0.78, 0.06, 0.05), cat(0xf4eee0, 0.7))
                    .with_position(p),
            );
            s.add_to(
                g,
                Node::mesh(
                    Geometry::rounded_box(0.72, 0.05, 0.12, 0.012, 2),
                    cat(0xf4eee0, 0.7),
                )
                .with_position(p - Vec3::Y * 0.41 + Vec3::Z * 0.04),
            );
        }
    }
}
/// Open water. Add [`Laut::pasang`] in every frame.
pub struct Laut {
    air: Material,
}
impl Laut {
    pub fn new() -> Self {
        // Fine ripples as a repeating normal map.
        let riak = Texture::from_fn_data(512, 512, false, |u, v| {
            let mut d = Vec2::ZERO;
            for i in 0..22 {
                let (fx, fy) = (
                    (acak(i, 1) * 18.).round() - 9.,
                    (acak(i, 2) * 18.).round() - 9.,
                );
                let c = (TAU * (fx * u + fy * v + acak(i, 3))).cos();
                d += vec2(fx, fy).normalize_or_zero() * c * 0.10;
            }
            let n = vec3(-d.x, -d.y, 1.).normalize() * 127.5 + 127.5;
            [n.x as u8, n.y as u8, n.z as u8, 255]
        });
        Self {
            air: Material::standard(0x0a3040)
                .roughness(0.16)
                .env_intensity(0.75)
                .normal_map(riak)
                .normal_scale(0.45),
        }
    }
    pub fn langit(k: &Koleksi, w: Waktu) -> Scene {
        let (hdr, langit, terang, matahari, warna) = match w {
            Waktu::Siang => (
                "kloofendal_48d_partly_cloudy_puresky",
                "langit-teduh",
                1.05,
                3.,
                0xfff2dc,
            ),
            Waktu::Senja => (
                "belfast_sunset_puresky",
                "langit-senja",
                0.95,
                2.4,
                0xffb070,
            ),
            Waktu::Malam => ("dikhololo_night", "langit-senja", 0.10, 0.8, 0x9ab8ff),
            Waktu::Mendung => (
                "overcast_soil_puresky",
                "langit-mendung",
                0.8,
                0.9,
                0xe8eef4,
            ),
        };
        let mut s = Scene::new().environment(k.cahaya(hdr, 0.85));
        s.add(kubah_langit(k, langit, 0.02, terang));
        s.fog = Some(Fog::Exp2 {
            color: Rgb::hex([0xa8c4d8, 0xc8a898, 0x0c1424, 0x8a949c][w as usize]),
            density: 0.006,
        });
        s.add(surya(warna, matahari, vec3(-3., 3., 2.)));
        s
    }
    /// Height of the water; `ombak` scales the swell.
    pub fn tinggi(x: f32, z: f32, t: f32, ombak: f32) -> f32 {
        ombak * laut::swell(x, z, t * 30.)
    }
    pub fn pasang(&self, s: &mut Scene, t: f32, ombak: f32) {
        // Dense near the camera, coarse towards the horizon.
        let (nx, nz) = (150_u32, 170_u32);
        let (mut p, mut uv, mut ix) = (vec![], vec![], vec![]);
        for j in 0..=nz {
            let v = j as f32 / nz as f32;
            let z = 14. - 84. * v.powf(2.2) - 8. * v;
            let l = 6. + (14. - z) * 0.5;
            for i in 0..=nx {
                let x = (i as f32 / nx as f32 * 2. - 1.) * l;
                p.push(vec3(x, Self::tinggi(x, z, t, ombak) * (1. - v * 0.8), z));
                uv.push(vec2(x * 0.42 + t * 0.03, z * 0.42 + t * 0.045));
                if i < nx && j < nz {
                    let q = j * (nx + 1) + i;
                    ix.extend([q, q + 1, q + nx + 2, q, q + nx + 2, q + nx + 1]);
                }
            }
        }
        let mut g = Geometry::new(p, vec![], uv, ix);
        g.compute_vertex_normals();
        s.add(Node::mesh(g, self.air.clone()).shadows(false, true));
    }
}
impl Default for Laut {
    fn default() -> Self {
        Self::new()
    }
}
/// Seabed with corals. Add [`BawahLaut::hidup`] in every frame for fish, bubbles and light.
pub struct BawahLaut {
    pub dasar: Scene,
    ikan: laut::Kawanan,
    berkas: Arc<Geometry>,
}
impl BawahLaut {
    pub fn new(k: &Koleksi) -> Self {
        let biru = Rgb::hex(0x0f5a78);
        let mut s = Scene::new()
            .environment(k.cahaya("kloofendal_48d_partly_cloudy_puresky", 0.5))
            .background(Background::Color(biru));
        s.fog = Some(Fog::Exp2 {
            color: biru,
            density: 0.105,
        });
        s.add(
            Node::mesh(
                bukit(0.16, 9),
                Material {
                    color: Rgb::hex(0xa8c4b8),
                    ..k.kulit("coast_sand_01", 0.9)
                },
            )
            .shadows(false, true),
        );
        for (i, n) in ["acropora", "pavona", "poci-a", "favia", "astreo", "poci-b"]
            .into_iter()
            .enumerate()
        {
            let q: Vec<_> = (0..4)
                .map(|j| {
                    let sisi = if (i + j) % 2 == 0 { 1. } else { -1. };
                    (
                        sisi * (0.75 + 1.6 * acak(i * 7 + j, 1)),
                        0.5 - 5. * acak(i * 7 + j, 2),
                        0.22 + 0.32 * acak(i * 7 + j, 3),
                    )
                })
                .collect();
            tabur(k, &mut s, &format!("karang/{n}"), &q, true);
        }
        tabur(
            k,
            &mut s,
            "alam/batu",
            &[(1.9, -2.6, 0.9), (-2.1, -3.2, 1.2), (0.6, -5.2, 0.9)],
            true,
        );
        s.add(surya(0xb8f0ff, 2.6, vec3(-1.2, 5., 1.6)));
        let ikan = laut::Kawanan::new(&muat::glb(format!("{}/models/alam/ikan.glb", k.0)));
        // A shaft of light that fades to its edges.
        let (mut p, mut c, mut ix) = (vec![], vec![], vec![]);
        for j in 0..=8_u32 {
            for i in 0..=6_u32 {
                let (u, v) = (i as f32 / 6., j as f32 / 8.);
                p.push(vec3((u - 0.5) * (0.35 + 0.75 * v), 4.6 - 4.6 * v, 0.));
                c.push(Vec4::splat((u * PI).sin().powi(2) * (1. - v) * 0.9 + 0.0));
                if i < 6 && j < 8 {
                    let q = j * 7 + i;
                    ix.extend([q, q + 7, q + 8, q, q + 8, q + 1]);
                }
            }
        }
        let mut g = Geometry::new(p, vec![], vec![], ix);
        g.colors = c.into_iter().map(|c| vec4(c.x, c.y, c.z, 1.)).collect();
        Self {
            dasar: s,
            ikan,
            berkas: Arc::new(g),
        }
    }
    pub fn hidup(&self, s: &mut Scene, t: f32) {
        let ikan: Vec<_> = (0..26)
            .map(|i| {
                let a = |j| acak(i, j);
                let kanan = i % 3 != 0;
                let laju = 0.28 + 0.2 * a(1);
                let x = (a(2) * 8. + t * laju).rem_euclid(8.) - 4.;
                let p = vec3(
                    if kanan { x } else { -x },
                    0.7 + 1.7 * a(3) + 0.05 * (t * 1.7 + a(4) * 9.).sin(),
                    -1. - 3.6 * a(5),
                );
                let q = Quat::from_rotation_y(
                    if kanan { 0. } else { PI } + 0.15 * (t * 0.8 + a(6) * 9.).sin(),
                );
                let w = [0xffb040, 0xffffff, 0x70c8ff, 0xffe070][(a(7) * 3.99) as usize];
                (
                    Mat4::from_scale_rotation_translation(Vec3::splat(0.15 + 0.12 * a(8)), q, p),
                    t * (1.6 + a(9)) + a(6),
                    Rgb::hex(w),
                )
            })
            .collect();
        self.ikan.pasang(s, &ikan);
        for i in 0..6 {
            let a = |j| acak(i + 50, j);
            let o = 0.10 + 0.07 * (t * (0.5 + 0.4 * a(1)) + a(2) * 9.).sin();
            s.add(
                Node::mesh(
                    self.berkas.clone(),
                    Material::glow(0x9ae8ff, o).double_sided(),
                )
                .at(
                    -2.4 + i as f32 * 0.95 + 0.12 * (t * 0.3 + a(3) * 9.).sin(),
                    0.,
                    -1.2 - 2.4 * a(4),
                )
                .rotate_z(0.20)
                .shadows(false, false),
            );
        }
        let gelembung = (0..70)
            .map(|i| {
                let a = |j| acak(i + 200, j);
                let y = (a(1) * 3.4 + t * (0.25 + 0.3 * a(2))).rem_euclid(3.4);
                Particle::new(
                    vec3(
                        (a(3) - 0.5) * 4.5 + 0.04 * (t * 4. + a(4) * 9.).sin(),
                        y,
                        1.4 - 5. * a(5),
                    ),
                    0.004 + 0.010 * a(6),
                    Rgb::hex(0xc8f4ff) * 0.7,
                )
                .opacity(0.6)
            })
            .collect();
        s.add(Node::particles(gelembung, Blending::Normal).shadows(false, false));
    }
}

/// A mountain for comparisons: `tinggi` is exact, so models of one scene share one scale.
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Gunung {
    pub tinggi: f32,
    /// Radius of the foot.
    pub jari: f32,
    /// 1 is a cone, larger is hollow like a peak, smaller bulges like a shield volcano.
    pub lekuk: f32,
    /// Height of ridges as a part of the mountain, 0 to 0.5.
    pub kasar: f32,
    /// Snow above this part of the height; 1 for none.
    pub salju: f32,
    pub batu: u32,
    pub benih: usize,
}
impl Gunung {
    pub fn bentuk(self) -> Geometry {
        let n = 200_u32;
        let punggung = |x: f32, z: f32| {
            let (mut f, mut a, mut h) = (1.7, 0.5, 0.);
            for _ in 0..6 {
                h += a * (1. - (derau(x * f + 7.3, z * f - 2.1, self.benih) * 2. - 1.).abs());
                f *= 2.05;
                a *= 0.5;
            }
            h - 0.5
        };
        let tengah = punggung(0., 0.);
        let tinggi = |x: f32, z: f32| {
            let r = vec2(x, z).length().min(1.);
            // Spurs and valleys around the mountain make its outline uneven.
            let lekukan = derau(x * 2.6 + 4., z * 2.6 + 9., self.benih + 2) - 0.5;
            let r =
                (r * (1. + self.kasar * 1.5 * lekukan * (r * 3.).min(1.) * (1. - r))).clamp(0., 1.);
            // A blunt summit; ridges fade at the foot.
            let dasar = 1. - (r * r + 0.004).sqrt().min(1.);
            let k = (r * 3.).min(1.) * (1. - r).powf(0.6);
            (dasar.powf(self.lekuk) + self.kasar * k * (punggung(x, z) - tengah * 0.4)).max(0.)
        };
        let (mut p, mut uv, mut ix) = (vec![], vec![], vec![]);
        for j in 0..=n {
            for i in 0..=n {
                let (x, z) = (i as f32 / n as f32 * 2. - 1., j as f32 / n as f32 * 2. - 1.);
                // A square grid pressed into a disc.
                let (x, z) = (x * (1. - z * z * 0.5).sqrt(), z * (1. - x * x * 0.5).sqrt());
                p.push(vec3(x * self.jari, tinggi(x, z), z * self.jari));
                uv.push(vec2(x, z) * 2.);
                if i < n && j < n {
                    let q = j * (n + 1) + i;
                    ix.extend([q, q + n + 1, q + n + 2, q, q + n + 2, q + 1]);
                }
            }
        }
        let puncak = p.iter().fold(1e-6_f32, |a, q| a.max(q.y));
        for q in &mut p {
            q.y *= self.tinggi / puncak;
        }
        let mut g = Geometry::new(p, vec![], uv, ix);
        g.compute_vertex_normals();
        let (batu, gelap, putih) = (
            Rgb::hex(self.batu),
            Rgb::hex(self.batu) * 0.45,
            Rgb::hex(0xf6f9fc),
        );
        g.colors = g
            .positions
            .iter()
            .zip(&g.normals)
            .map(|(q, m)| {
                let d = derau(q.x / self.jari * 9., q.z / self.jari * 9., self.benih + 5);
                let c = gelap.lerp(batu, ((m.y - 0.25) * 1.3 + d * 0.7 - 0.2).clamp(0., 1.));
                let s = ((q.y / self.tinggi + (d - 0.5) * 0.22 - self.salju) / 0.04).clamp(0., 1.)
                    * ((m.y - 0.25) / 0.2).clamp(0., 1.);
                let c = c.lerp(putih, s);
                vec4(c.r(), c.g(), c.b(), 1.)
            })
            .collect();
        g
    }
    pub fn simpul(self) -> Node {
        Node::mesh(self.bentuk(), cat(0xffffff, 0.85))
    }
}
/// Smooth noise in 0..1.
fn derau(x: f32, y: f32, benih: usize) -> f32 {
    let (i, j) = (x.floor(), y.floor());
    let (u, v) = (x - i, y - j);
    let (u, v) = (u * u * (3. - 2. * u), v * v * (3. - 2. * v));
    let n = |a: f32, b: f32| acak((i + a + 512.) as usize, (j + b + 512.) as usize * 7 + benih);
    let (a, b) = (
        n(0., 0.) + (n(1., 0.) - n(0., 0.)) * u,
        n(0., 1.) + (n(1., 1.) - n(0., 1.)) * u,
    );
    a + (b - a) * v
}
/// Block of clear water, for cut-away models. `p` is the middle of its floor.
pub fn balok_air(s: &mut Scene, (w, h, d): (f32, f32, f32), p: Vec3) {
    s.add(
        Node::mesh(
            Geometry::cuboid(w, h, d),
            Material::standard(0x0c86c8)
                .roughness(0.05)
                .opacity(0.55)
                .clearcoat(1.),
        )
        .with_position(p + Vec3::Y * h * 0.5)
        .shadows(false, false),
    );
    s.add(
        Node::mesh(
            Geometry::floor(w, d),
            Material::standard(0x7fd4f4).roughness(0.05).opacity(0.35),
        )
        .with_position(p + Vec3::Y * (h + 0.002))
        .shadows(false, false),
    );
    s.add(
        Node::mesh(
            Geometry::rounded_box(w + 0.05, 0.05, d + 0.05, 0.01, 3),
            cat(0xc8a878, 0.9),
        )
        .with_position(p - Vec3::Y * 0.02),
    );
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn tinggi_gunung_tepat() {
        let g = Gunung {
            tinggi: 2.5,
            jari: 1.,
            lekuk: 1.3,
            kasar: 0.5,
            salju: 0.5,
            batu: 0x808080,
            benih: 3,
        }
        .bentuk();
        let b = g.bounds();
        assert!((b.max.y - 2.5).abs() < 1e-4 && b.min.y >= 0. && b.min.y < 0.05);
    }
}
