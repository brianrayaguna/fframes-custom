//! Things for the hand: the handle is at the origin and +Y points up out of the fist.
//! Give them to [`crate::Tokoh::genggam`]; [`Benda::Koper`] and [`Benda::Lentera`] hang from
//! [`crate::Tokoh::jinjing`].
use crate::tempat::{Koleksi, labu};
use fframes::three_d::*;
use std::sync::Arc;

#[derive(Debug, Clone, Copy, PartialEq)]
pub enum Benda {
    KacaPembesar,
    Mikrofon,
    Buku(u32),
    Ponsel,
    PapanJepit,
    PengerasSuara,
    Palu,
    Teropong,
    Koper,
    Bohlam,
    JamSaku,
    Kompas,
    Lentera,
    Labu(u32),
    Tongkat,
    Bendera(u32, u32),
    Cangkir(u32),
}
pub type Isi = Vec<(Arc<Geometry>, Material)>;
impl Benda {
    /// Loads or builds the thing. Call it in the constructor.
    pub fn muat(self, k: &Koleksi) -> Isi {
        let cat = |w: u32, r: f32| Material::standard(w).roughness(r);
        // Model, height in meters, turn, and the height of the handle as a part of it.
        let model = |n: &str, tinggi: f32, q: Quat, pegang: f32| -> Vec<(Geometry, Material)> {
            let v: Vec<_> = k
                .model(n)
                .into_iter()
                .map(|(g, m)| (g.rotate(q), m))
                .collect();
            let b = v.iter().fold(Aabb::EMPTY, |a, q| a.union(q.0.bounds()));
            let l = b.max.y - b.min.y;
            let (s, c) = (tinggi / l, (b.min + b.max) * 0.5);
            v.into_iter()
                .map(|(g, m)| {
                    (
                        g.translate(-c.x, -b.min.y - l * pegang, -c.z)
                            .scale(s, s, s),
                        m,
                    )
                })
                .collect()
        };
        let i = Quat::IDENTITY;
        let tegak = Quat::from_rotation_x(std::f32::consts::FRAC_PI_2);
        let isi = match self {
            Benda::KacaPembesar => {
                let mut v = model("perabot/kaca-pembesar", 0.36, i, 0.2);
                for (_, m) in v.iter_mut().filter(|q| q.1.opacity < 1. || q.1.transparent) {
                    m.opacity = 0.18;
                    m.env_intensity = 1.2;
                }
                v
            }
            Benda::PapanJepit => model("perabot/papan-jepit", 0.30, tegak, 0.06),
            Benda::PengerasSuara => model(
                "perabot/pengeras-suara",
                0.24,
                Quat::from_rotation_y(-std::f32::consts::FRAC_PI_2),
                0.2,
            ),
            Benda::Palu => model("perabot/palu-kayu", 0.32, i, 0.25),
            Benda::Teropong => model(
                "perabot/teropong",
                0.13,
                Quat::from_rotation_y(std::f32::consts::FRAC_PI_2),
                0.1,
            ),
            Benda::Koper => {
                let kulit = cat(0x8a5230, 0.55).clearcoat(0.3);
                let logam = Material::metal(0xd8b060, 0.35);
                let mut sudut = vec![];
                for (x, y) in [(-1., -0.06), (1., -0.06), (-1., -0.30), (1., -0.30)] {
                    sudut.push(
                        Geometry::rounded_box(0.05, 0.05, 0.135, 0.012, 4).translate(
                            x * 0.178,
                            y - 0.012,
                            0.,
                        ),
                    );
                }
                vec![
                    (
                        Geometry::rounded_box(0.40, 0.29, 0.13, 0.025, 5).translate(0., -0.19, 0.),
                        kulit,
                    ),
                    (
                        Geometry::merge([-0.11, 0.11].map(|x| {
                            Geometry::rounded_box(0.035, 0.294, 0.136, 0.006, 3)
                                .translate(x, -0.19, 0.)
                        })),
                        cat(0x4a2a18, 0.6),
                    ),
                    (Geometry::merge(sudut), logam),
                    (
                        Geometry::torus_arc(0.055, 0.011, 14, 32, std::f32::consts::PI)
                            .translate(0., -0.045, 0.),
                        cat(0x4a2a18, 0.6),
                    ),
                ]
            }
            Benda::Bohlam => vec![
                (
                    Geometry::lathe(
                        &[
                            (0.001, 0.215),
                            (0.030, 0.208),
                            (0.054, 0.185),
                            (0.062, 0.155),
                            (0.054, 0.122),
                            (0.034, 0.090),
                            (0.026, 0.062),
                            (0.001, 0.062),
                        ]
                        .map(|p| vec2(p.0, p.1)),
                        40,
                    )
                    .smooth(60.),
                    Material::standard(0xfff0c0)
                        .roughness(0.1)
                        .emissive(0xffc850, 1.3)
                        .clearcoat(1.),
                ),
                (
                    Geometry::merge((0..4).map(|i| {
                        Geometry::torus(0.024, 0.006, 10, 32)
                            .rotate_x(std::f32::consts::FRAC_PI_2)
                            .translate(0., 0.055 - 0.012 * i as f32, 0.)
                    })),
                    Material::metal(0xb8bcc4, 0.35),
                ),
                (
                    Geometry::cylinder(0.023, 0.016, 0.06, 28).translate(0., 0.030, 0.),
                    Material::metal(0x9a9ea6, 0.4),
                ),
            ],
            Benda::JamSaku => model("perabot/jam-saku", 0.19, i, -0.12),
            Benda::Kompas => model("benda/kompas", 0.15, tegak.inverse(), -0.22),
            Benda::Lentera => model("benda/lentera", 0.34, i, 0.97),
            Benda::Mikrofon => vec![
                (
                    Geometry::cylinder(0.024, 0.017, 0.17, 28).translate(0., 0.02, 0.),
                    cat(0x24242a, 0.35).clearcoat(0.5),
                ),
                (
                    Geometry::cylinder(0.030, 0.030, 0.016, 28).translate(0., 0.110, 0.),
                    Material::metal(0xc8ccd2, 0.3),
                ),
                (
                    Geometry::sphere(0.040, 32, 24).translate(0., 0.145, 0.),
                    Material::metal(0x8a8e96, 0.55),
                ),
            ],
            Benda::Buku(w) => vec![
                (
                    Geometry::rounded_box(0.21, 0.28, 0.012, 0.004, 3).translate(0., 0.10, 0.022),
                    cat(w, 0.6),
                ),
                (
                    Geometry::rounded_box(0.21, 0.28, 0.012, 0.004, 3).translate(0., 0.10, -0.022),
                    cat(w, 0.6),
                ),
                (
                    Geometry::rounded_box(0.012, 0.28, 0.050, 0.005, 3).translate(-0.102, 0.10, 0.),
                    cat(w, 0.6),
                ),
                (
                    Geometry::cuboid(0.195, 0.265, 0.034).translate(0.002, 0.10, 0.),
                    cat(0xf0e6d0, 0.9),
                ),
            ],
            Benda::Ponsel => vec![
                (
                    Geometry::rounded_box(0.115, 0.23, 0.014, 0.006, 4).translate(0., 0.09, 0.),
                    cat(0x1a1a20, 0.25).clearcoat(0.8),
                ),
                (
                    Geometry::plane(0.104, 0.214).translate(0., 0.09, 0.0075),
                    Material::standard(0x5ab8f0).emissive(0x4aa8f0, 0.8),
                ),
            ],
            Benda::Labu(w) => labu(w)
                .into_iter()
                .map(|(g, m)| (g.translate(0., -0.16, 0.), m))
                .collect(),
            Benda::Tongkat => vec![
                (
                    Geometry::cylinder(0.009, 0.013, 0.62, 18).translate(0., 0.24, 0.),
                    cat(0x8a5a34, 0.6),
                ),
                (
                    Geometry::sphere(0.016, 18, 12).translate(0., 0.55, 0.),
                    cat(0xf4f0e8, 0.4),
                ),
            ],
            Benda::Bendera(atas, bawah) => {
                let kain = |y: f32| {
                    let mut g = Geometry::cuboid(0.001, 0.001, 0.001);
                    let (mut p, mut uv, mut ix) = (vec![], vec![], vec![]);
                    for j in 0..=6_u32 {
                        for i in 0..=24_u32 {
                            let (u, v) = (i as f32 / 24., j as f32 / 6.);
                            p.push(vec3(
                                0.012 + u * 0.38,
                                y - v * 0.125,
                                0.028 * u * (u * 9. + v).sin(),
                            ));
                            uv.push(vec2(u, v));
                            if i < 24 && j < 6 {
                                let q = j * 25 + i;
                                ix.extend([q, q + 25, q + 26, q, q + 26, q + 1]);
                            }
                        }
                    }
                    if p.len() > 3 {
                        g = Geometry::new(p, vec![], uv, ix);
                        g.compute_vertex_normals();
                    }
                    g
                };
                vec![
                    (
                        Geometry::cylinder(0.010, 0.012, 0.80, 18).translate(0., 0.26, 0.),
                        cat(0xe8e0d0, 0.5),
                    ),
                    (kain(0.65), cat(atas, 0.85).double_sided()),
                    (kain(0.525), cat(bawah, 0.85).double_sided()),
                ]
            }
            Benda::Cangkir(w) => vec![
                (
                    Geometry::lathe(
                        &[
                            vec2(0.001, 0.),
                            vec2(0.050, 0.),
                            vec2(0.058, 0.01),
                            vec2(0.060, 0.12),
                            vec2(0.054, 0.12),
                            vec2(0.050, 0.02),
                            vec2(0.001, 0.02),
                        ],
                        40,
                    )
                    .smooth(40.)
                    .translate(-0.05, -0.06, 0.),
                    cat(w, 0.25).clearcoat(0.8),
                ),
                (
                    Geometry::torus(0.034, 0.009, 14, 32).translate(0.022, 0.0, 0.),
                    cat(w, 0.25).clearcoat(0.8),
                ),
            ],
        };
        isi.into_iter().map(|(g, m)| (Arc::new(g), m)).collect()
    }
}
