//! Kapal, satwa, tumbuhan laut, dan ombak. Ukuran model tidak berskala.
use crate::{
    bentuk::*,
    muat::{isi, skala_uv},
};
use fframes::three_d::*;
use std::{
    f32::consts::{PI, TAU},
    sync::Arc,
};

/// Tinggi riak di bidang kecil. `f` dalam frame pada 30 fps.
pub fn wave(x: f32, z: f32, f: f32) -> f32 {
    let w = f / 30.;
    0.055 * (x * 1.9 + w * 2.1).sin()
        + 0.04 * (z * 2.7 - w * 1.7 + x * 0.6).sin()
        + 0.022 * (x * 4.3 - z * 3.1 + w * 3.3).sin()
}

/// Tinggi ombak laut terbuka.
pub fn swell(x: f32, z: f32, f: f32) -> f32 {
    let w = f / 30.;
    0.10 * (x * 0.55 + z * 0.22 + w * 1.5).sin()
        + 0.06 * (z * 0.9 - x * 0.35 + w * 1.9).sin()
        + 0.035 * (x * 1.7 + z * 1.3 - w * 2.6).sin()
        + 0.016 * (x * 3.6 - z * 2.9 + w * 3.6).sin()
}

/// Kapal barang, panjang 4,6, haluan ke +X, garis air y = 0.
pub fn ship(hull_map: Arc<Texture>) -> Vec<Part> {
    let half = |t: f32| {
        // t: 0 buritan .. 1 haluan
        let stern = (t / 0.10).min(1.).sqrt() * 0.25 + 0.75;
        let bow = (1. - ((t - 0.66) / 0.34).clamp(0., 1.).powf(2.1)).max(0.0);
        0.5 * stern * bow
    };
    let sheer = |t: f32| 0.46 + 0.20 * ((t - 0.72) / 0.28).clamp(0., 1.).powi(2);
    let hull = |side: f32| {
        grid(90, 22, move |u, v| {
            let y = sheer(u) + (-0.36 - sheer(u)) * v;
            let under = ((0.05 - y) / 0.41).clamp(0., 1.);
            let flare = 1. + 0.12 * (y / 0.5).max(0.) * ((u - 0.6) / 0.4).clamp(0., 1.);
            let rake = 0.30 * ((u - 0.75) / 0.25).clamp(0., 1.) * (y + 0.36);
            let w = half(u) * flare * (1. - under.powi(3) * 0.75);
            (
                vec3(-2.3 + 4.35 * u + rake, y, side * w.max(0.004)),
                vec2(u * 1.6, v * 0.75),
            )
        })
    };
    let hull = tint(Geometry::merge([hull(1.), hull(-1.)]), |p| {
        Rgb::hex(if p.y < 0.03 {
            0xa32a20
        } else if p.y < 0.075 {
            0xf2f2ee
        } else {
            0x14365c
        })
    });
    let deck = grid(70, 4, |u, v| {
        (
            vec3(
                -2.3 + 4.35 * u + 0.24 * ((u - 0.75) / 0.25).clamp(0., 1.),
                sheer(u) - 0.045,
                half(u) * 0.99 * (v * 2. - 1.),
            ),
            vec2(u * 8., v),
        )
    });
    let steel = tex(128, 128, |u, v| {
        let k = if (u * 8.).fract() < 0.06 || (v * 8.).fract() < 0.06 {
            0.8
        } else {
            1.
        };
        [(150. * k) as u8, (84. * k) as u8, (62. * k) as u8]
    });
    let windows = |cols: f32, rows: f32| {
        tex(256, 128, move |u, v| {
            let (x, y) = ((u * cols).fract(), (v * rows).fract());
            if (0.2..0.8).contains(&x) && (0.3..0.72).contains(&y) {
                let k = 0.6 + 0.6 * hash((u * cols) as usize + 9 * (v * rows) as usize, 2);
                [(40. * k) as u8, (72. * k) as u8, (96. * k) as u8]
            } else if y > 0.94 {
                [188, 194, 198]
            } else {
                [246, 247, 244]
            }
        })
    };
    let rib = tex(256, 64, |u, v| {
        let k = 0.80 + 0.20 * ((u * 22. * TAU).sin() * 2.).clamp(-1., 1.)
            - if !(0.05..0.95).contains(&v) { 0.18 } else { 0. };
        let b = (255. * k) as u8;
        [b, b, b]
    });
    let mut out: Vec<Part> = vec![
        (
            hull,
            Material::standard(0xffffff)
                .map(hull_map)
                .roughness(0.38)
                .clearcoat(0.35)
                .env_intensity(0.6)
                .double_sided(),
        ),
        (
            deck,
            Material::standard(0xffffff)
                .roughness(0.8)
                .env_intensity(0.4)
                .map(steel)
                .double_sided(),
        ),
        // Bangunan di buritan, bertingkat.
        (
            Geometry::rounded_box(0.72, 0.36, 0.80, 0.02, 2).translate(-1.72, 0.60, 0.),
            Material::standard(0xffffff)
                .roughness(0.5)
                .env_intensity(0.5)
                .map(windows(7., 2.)),
        ),
        (
            Geometry::rounded_box(0.56, 0.30, 0.68, 0.02, 2).translate(-1.70, 0.92, 0.),
            Material::standard(0xffffff)
                .roughness(0.5)
                .env_intensity(0.5)
                .map(windows(6., 2.)),
        ),
        (
            Geometry::rounded_box(0.46, 0.17, 0.96, 0.02, 2).translate(-1.62, 1.15, 0.),
            paint(0xf6f7f4),
        ),
        (
            Geometry::rounded_box(0.475, 0.085, 0.93, 0.01, 2).translate(-1.62, 1.17, 0.),
            Material::standard(0x0d2230)
                .roughness(0.08)
                .env_intensity(1.6),
        ),
        (
            Geometry::rounded_box(0.50, 0.03, 1.0, 0.01, 2).translate(-1.62, 1.25, 0.),
            paint(0xdfe3e2),
        ),
        // Cerobong dengan pita putih.
        (
            Geometry::cylinder(0.115, 0.135, 0.42, 28)
                .scale(1.35, 1., 1.)
                .translate(-1.98, 1.22, 0.),
            paint(0xc8372b),
        ),
        (
            Geometry::cylinder(0.126, 0.129, 0.09, 28)
                .scale(1.35, 1., 1.)
                .translate(-1.98, 1.27, 0.),
            paint(0xffffff),
        ),
        (
            Geometry::cylinder(0.119, 0.119, 0.05, 28)
                .scale(1.35, 1., 1.)
                .translate(-1.98, 1.44, 0.),
            paint(0x15181a),
        ),
    ];
    // Tiang, antena, radar, derek.
    let rod = |a: Vec3, b: Vec3, r: f32| Geometry::tube(&[a, a.lerp(b, 0.5), b], r, 6);
    let mut rods = vec![
        rod(vec3(-1.55, 1.25, 0.), vec3(-1.55, 1.78, 0.), 0.016),
        rod(vec3(-1.55, 1.60, -0.17), vec3(-1.55, 1.60, 0.17), 0.009),
        rod(vec3(-1.55, 1.70, -0.10), vec3(-1.55, 1.70, 0.10), 0.009),
        Geometry::cuboid(0.03, 0.03, 0.26).translate(-1.50, 1.52, 0.),
        rod(vec3(1.78, 0.6, 0.), vec3(1.78, 1.12, 0.), 0.016),
        rod(vec3(-1.45, 1.25, 0.4), vec3(-1.45, 1.52, 0.4), 0.006),
        rod(vec3(-1.45, 1.25, -0.4), vec3(-1.45, 1.47, -0.4), 0.006),
    ];
    // Pagar mengikuti tepi geladak.
    for side in [-1f32, 1.] {
        let edge = |i: usize, h: f32| {
            let u = 0.02 + 0.93 * i as f32 / 40.;
            vec3(
                -2.3 + 4.35 * u + 0.2 * ((u - 0.75) / 0.25).clamp(0., 1.),
                sheer(u) + h,
                side * half(u) * 0.97,
            )
        };
        for h in [0.05, 0.095] {
            rods.push(Geometry::tube(
                &(0..=40).map(|i| edge(i, h)).collect::<Vec<_>>(),
                0.005,
                5,
            ));
        }
        rods.extend((0..=40).map(|i| rod(edge(i, -0.04), edge(i, 0.095), 0.005)));
    }
    out.push((Geometry::merge(rods), paint(0xe9ecea)));
    // Peti kemas.
    let colors = [0xe0522d, 0x2f7fb8, 0xf0b429, 0x3c9a5f, 0xd9dcd8, 0x8d3b8a];
    for (c, color) in colors.into_iter().enumerate() {
        let mut boxes = vec![];
        for x in 0..5 {
            for z in 0..4 {
                for y in 0..(2 + usize::from(hash(x * 5 + z, 7) > 0.45)) {
                    if (x * 7 + z * 3 + y * 5 + usize::from(hash(x + z * 9, y) > 0.5)) % 6 == c {
                        boxes.push(
                            Geometry::rounded_box(0.50, 0.178, 0.196, 0.008, 1).translate(
                                -0.98 + x as f32 * 0.525,
                                0.52 + y as f32 * 0.184,
                                (z as f32 - 1.5) * 0.205,
                            ),
                        );
                    }
                }
            }
        }
        if !boxes.is_empty() {
            out.push((
                Geometry::merge(boxes),
                Material::standard(color)
                    .roughness(0.55)
                    .env_intensity(0.5)
                    .map(rib.clone()),
            ));
        }
    }
    // Sekoci, pelampung, jangkar.
    let boat = |z: f32| {
        Geometry::capsule(0.055, 0.2, 8, 14)
            .rotate_z(PI / 2.)
            .translate(-1.72, 0.86, z)
    };
    out.push((Geometry::merge([boat(0.44), boat(-0.44)]), paint(0xff7a1a)));
    let ring = |x: f32, z: f32| Geometry::torus(0.038, 0.013, 8, 20).translate(x, 0.62, z);
    out.push((
        Geometry::merge([ring(-1.5, 0.415), ring(-1.9, 0.415), ring(-1.5, -0.415)]),
        paint(0xff5a36),
    ));
    // Rangka pengikat di antara deret peti kemas.
    let mut frames = vec![];
    for x in 0..6 {
        let x = -1.243 + x as f32 * 0.525;
        for z in [-0.425, -0.213, 0., 0.213, 0.425] {
            frames.push(Geometry::cuboid(0.012, 0.46, 0.012).translate(x, 0.65, z));
        }
        for y in [0.70, 0.87] {
            frames.push(Geometry::cuboid(0.012, 0.012, 0.86).translate(x, y, 0.));
        }
    }
    out.push((Geometry::merge(frames), Material::metal(0x8d979e, 0.45)));
    // Lubang jendela lambung, jangkar, garis sarat, dan derek kapal.
    let (mut glass, mut rim, mut iron, mut marks) = (vec![], vec![], vec![], vec![]);
    for side in [-1f32, 1.] {
        for i in 0..5 {
            let x = -2.02 + i as f32 * 0.14;
            let z = side * (half((x + 2.3) / 4.35) + 0.002);
            glass.push(
                Geometry::cylinder(0.022, 0.022, 0.012, 16)
                    .rotate_x(PI / 2.)
                    .translate(x, 0.27, z),
            );
            rim.push(Geometry::torus(0.026, 0.006, 6, 18).translate(x, 0.27, z));
        }
        let z = side * 0.285;
        iron.push(Geometry::cuboid(0.022, 0.17, 0.03).translate(1.48, 0.33, z));
        iron.push(Geometry::tube(
            &[
                vec3(1.40, 0.31, z),
                vec3(1.48, 0.235, z),
                vec3(1.56, 0.31, z),
            ],
            0.017,
            8,
        ));
        iron.push(Geometry::torus(0.022, 0.007, 6, 14).translate(1.48, 0.43, z));
        for i in 0..6 {
            marks.push(Geometry::cuboid(0.05, 0.010, 0.006).translate(
                -1.86,
                -0.02 + i as f32 * 0.035,
                side * (half(0.10) + 0.004),
            ));
        }
    }
    out.push((
        Geometry::merge(glass),
        Material::standard(0x0d2230)
            .roughness(0.08)
            .env_intensity(1.6),
    ));
    out.push((Geometry::merge(rim), Material::metal(0xd9c58a, 0.3)));
    out.push((Geometry::merge(iron), Material::metal(0x2b3136, 0.5)));
    out.push((Geometry::merge(marks), paint(0xffffff)));
    let mut crane = vec![
        Geometry::cylinder(0.05, 0.065, 0.62, 20).translate(1.44, 0.82, 0.),
        Geometry::rounded_box(0.17, 0.13, 0.15, 0.015, 2).translate(1.44, 1.16, 0.),
        Geometry::cylinder(0.05, 0.05, 0.16, 18)
            .rotate_x(PI / 2.)
            .translate(1.72, 0.56, 0.13),
        Geometry::cylinder(0.05, 0.05, 0.16, 18)
            .rotate_x(PI / 2.)
            .translate(1.72, 0.56, -0.13),
    ];
    // Lengan derek berupa rangka segitiga.
    let (a, b) = (vec3(1.40, 1.18, 0.), vec3(0.42, 1.42, 0.));
    for (dy, dz) in [(0., 0.04), (0., -0.04), (0.06, 0.)] {
        let o = vec3(0., dy, dz);
        crane.push(rod(a + o, b + o * 0.5, 0.009));
    }
    for i in 0..9 {
        let (p, q) = (a.lerp(b, i as f32 / 9.), a.lerp(b, (i as f32 + 0.5) / 9.));
        crane.push(rod(p + vec3(0., 0., 0.035), q + vec3(0., 0.045, 0.), 0.005));
        crane.push(rod(
            q + vec3(0., 0.045, 0.),
            p + vec3(0., 0., -0.035),
            0.005,
        ));
    }
    crane.push(rod(vec3(1.44, 1.24, 0.), b + vec3(0., 0.02, 0.), 0.004));
    out.push((Geometry::merge(crane), paint(0xf2b01e)));
    // Tangga, lampu, dan kubah radar di anjungan.
    let mut small = vec![Geometry::sphere(0.055, 20, 14).translate(-1.78, 1.33, 0.22)];
    for i in 0..7 {
        small.push(Geometry::cuboid(0.012, 0.008, 0.07).translate(
            -1.345,
            0.80 + i as f32 * 0.045,
            0.27,
        ));
    }
    small.push(rod(
        vec3(-1.345, 0.78, 0.235),
        vec3(-1.345, 1.09, 0.235),
        0.005,
    ));
    small.push(rod(
        vec3(-1.345, 0.78, 0.305),
        vec3(-1.345, 1.09, 0.305),
        0.005,
    ));
    out.push((Geometry::merge(small), paint(0xffffff)));
    let lamp = |z: f32| Geometry::sphere(0.02, 12, 8).translate(-1.38, 1.20, z);
    out.push((lamp(0.49), Material::unlit(Rgb::hex(0x35ff6b) * 2.5)));
    out.push((lamp(-0.49), Material::unlit(Rgb::hex(0xff3b30) * 2.5)));
    out
}

/// Bebek karet, menghadap +X, garis air y = 0, panjang sekitar 1,5.
pub fn duck() -> Vec<Part> {
    let ball = |r: Vec3, at: Vec3| {
        Geometry::sphere(1., 40, 28)
            .scale(r.x, r.y, r.z)
            .translate(at.x, at.y, at.z)
    };
    let mut body = ball(vec3(0.72, 0.46, 0.54), vec3(0., 0.16, 0.));
    for p in &mut body.positions {
        // Ekor naik di belakang.
        let k = ((-p.x - 0.35) / 0.4).clamp(0., 1.);
        p.y += k * k * 0.42;
        p.z *= 1. - 0.5 * k * k;
    }
    body.compute_vertex_normals();
    let wing = |z: f32| {
        ball(vec3(0.36, 0.22, 0.10), Vec3::ZERO)
            .rotate_z(-0.25)
            .translate(-0.12, 0.26, z * 0.49)
    };
    let eye = |z: f32, r: f32, x: f32| ball(Vec3::splat(r), vec3(x, 0.92, z));
    let yellow = Material::standard(0xffc91f)
        .roughness(0.28)
        .clearcoat(0.7)
        .env_intensity(0.7);
    vec![
        (
            Geometry::merge([body, ball(vec3(0.37, 0.36, 0.35), vec3(0.36, 0.82, 0.))]),
            yellow.clone(),
        ),
        (
            Geometry::merge([wing(1.), wing(-1.)]),
            Material::standard(0xf7b500)
                .roughness(0.35)
                .clearcoat(0.5)
                .env_intensity(0.6),
        ),
        (
            Geometry::merge([
                ball(vec3(0.20, 0.055, 0.17), vec3(0.74, 0.79, 0.)),
                ball(vec3(0.16, 0.04, 0.13), vec3(0.72, 0.72, 0.)),
            ]),
            Material::standard(0xff6a13).roughness(0.35).clearcoat(0.5),
        ),
        (
            Geometry::merge([eye(0.22, 0.085, 0.60), eye(-0.22, 0.085, 0.60)]),
            paint(0xffffff),
        ),
        (
            Geometry::merge([eye(0.245, 0.052, 0.645), eye(-0.245, 0.052, 0.645)]),
            Material::standard(0x101418).roughness(0.1).clearcoat(1.),
        ),
    ]
}

/// Camar dengan kepakan `flap` radian.
pub fn gull(flap: f32) -> Geometry {
    let wing = |s: f32| {
        grid(8, 2, move |u, v| {
            let bend = flap * (0.6 + u) - 0.5 * u * u;
            (
                vec3(
                    (v - 0.5) * 0.26 * (1.1 - u) - 0.16 * u * u,
                    (bend * u).sin() * 0.6,
                    s * u * 0.72,
                ),
                vec2(u, v),
            )
        })
    };
    tint(
        Geometry::merge([
            wing(1.),
            wing(-1.),
            Geometry::sphere(1., 14, 10).scale(0.24, 0.07, 0.07),
        ]),
        |p| Rgb::hex(if p.z.abs() > 0.56 { 0x3a4248 } else { 0xfafbfa }),
    )
}

/// Ikan menghadap +X, panjang sekitar 1.
pub fn fish(color: u32) -> Geometry {
    let body = grid(20, 14, |u, v| {
        let a = v * TAU;
        let w = (u * PI).sin().max(0.).powf(0.75) * (1. - 0.35 * u);
        (
            vec3(0.45 - u * 0.8, a.sin() * w * 0.21, a.cos() * w * 0.10),
            vec2(u, v),
        )
    });
    let fin = |p: [Vec3; 3]| {
        grid(2, 2, move |u, v| {
            (p[0].lerp(p[1], u).lerp(p[2], v), vec2(u, v))
        })
    };
    let main = Rgb::hex(color);
    let mut eyes = vec![];
    for z in [0.062, -0.062] {
        eyes.push(
            Geometry::sphere(0.026, 10, 8)
                .translate(0.31, 0.035, z)
                .with_color(Rgb::hex(0x0b1216)),
        );
    }
    let skin = tint(
        Geometry::merge([
            body,
            fin([
                vec3(-0.30, 0., 0.),
                vec3(-0.56, 0.21, 0.),
                vec3(-0.46, 0., 0.),
            ]),
            fin([
                vec3(-0.30, 0., 0.),
                vec3(-0.56, -0.21, 0.),
                vec3(-0.46, 0., 0.),
            ]),
            fin([
                vec3(0.14, 0.17, 0.),
                vec3(-0.10, 0.31, 0.),
                vec3(-0.16, 0.12, 0.),
            ]),
        ]),
        |p| {
            let band = if (0.12..0.19).contains(&p.x) || (-0.12..-0.05).contains(&p.x) {
                1.
            } else {
                0.
            };
            main.lerp(
                Rgb::WHITE,
                (band * 0.85_f32).max(((-p.y - 0.05) * 5.).clamp(0., 0.7)),
            )
        },
    );
    eyes.push(skin);
    Geometry::merge(eyes)
}

/// Karang bercabang setinggi sekitar 1.
pub fn coral(seed: usize) -> Geometry {
    let mut parts = vec![];
    for i in 0..13 {
        let a = i as f32 * 2.4 + hash(seed, i);
        let lean = 0.15 + 0.55 * hash(seed + i, 5);
        let h = 0.5 + 0.5 * hash(seed + i, 6);
        let tip = vec3(a.cos() * lean, h, a.sin() * lean * 0.5);
        let mid = vec3(tip.x * 0.35, h * 0.5, tip.z * 0.35);
        parts.push(Geometry::tube(&[vec3(0., -0.1, 0.), mid, tip], 0.045, 8));
        parts.push(Geometry::sphere(0.062, 12, 8).translate(tip.x, tip.y, tip.z));
        let side = tip + vec3(0.13 * (a * 3.).sin(), -0.10, 0.05);
        parts.push(Geometry::tube(&[mid, mid.lerp(side, 0.6), side], 0.032, 8));
        parts.push(Geometry::sphere(0.046, 12, 8).translate(side.x, side.y, side.z));
    }
    Geometry::merge(parts)
}

/// Rumpun lamun; `sway` menggoyangkan ujungnya.
pub fn weed(seed: usize) -> Geometry {
    Geometry::merge(
        (0..9)
            .map(|i| {
                let (x, h) = (
                    (hash(seed + i, 1) - 0.5) * 0.7,
                    0.6 + 0.8 * hash(seed + i, 2),
                );
                let lean = (hash(seed + i, 3) - 0.5) * 0.5;
                grid(2, 14, move |u, v| {
                    let k = v * v;
                    let w = 0.045 * (1. - v * 0.85);
                    (
                        vec3(
                            x + lean * k + (u - 0.5) * 2. * w + 0.05 * (v * 7.).sin(),
                            h * v - 0.1,
                            0.05 * (i as f32).sin(),
                        ),
                        vec2(u, v),
                    )
                })
            })
            .collect::<Vec<_>>(),
    )
}

/// Kawanan dengan sepuluh fase kibasan ekor, kepala ke +X, panjang 1.
pub struct Kawanan {
    pub fase: Vec<Arc<Geometry>>,
    pub kulit: Material,
}
impl Kawanan {
    /// `m` adalah `models/alam/ikan.glb`.
    pub fn new(m: &Model) -> Self {
        let (g, mut kulit) = isi(m).remove(0);
        let b = g.bounds();
        let (c, p) = ((b.min + b.max) * 0.5, b.max.z - b.min.z);
        let g = g
            .translate(-c.x, -c.y, -c.z)
            .scale(1. / p, 1. / p, 1. / p)
            .rotate_y(-std::f32::consts::FRAC_PI_2);
        kulit.roughness = 0.38;
        kulit.metalness = 0.15;
        kulit.env_intensity = 1.2;
        let fase = (0..10)
            .map(|k| {
                let w = k as f32 / 10. * std::f32::consts::TAU;
                let mut q = g.clone();
                for v in &mut q.positions {
                    let e = (0.5 - v.x).max(0.);
                    v.z += 0.17 * e * e * (w - e * 3.4).sin();
                }
                q.compute_vertex_normals();
                q.update_bounds();
                Arc::new(q)
            })
            .collect();
        Self { fase, kulit }
    }
    /// Pasang kawanan. Tiap ikan `(matriks, fase, rona)`.
    pub fn pasang(&self, s: &mut Scene, semua: &[(Mat4, f32, Rgb)]) {
        for k in 0..10 {
            let sini: Vec<_> = semua
                .iter()
                .filter(|q| ((q.1.rem_euclid(1.) * 10.) as usize).min(9) == k)
                .collect();
            if !sini.is_empty() {
                let i = Instances::new(sini.iter().map(|q| q.0)).colors(sini.iter().map(|q| q.2));
                s.add(Node::instanced(self.fase[k].clone(), self.kulit.clone(), i));
            }
        }
    }
}

/// Perahu kayu bercadik ganda, haluan ke +X, panjang 7 m, garis air di y = 0.
pub fn outrigger(kayu: Material, dalam: Material) -> Vec<Part> {
    let (l, b) = (7.0_f32, 0.62_f32);
    let badan = |tebal: f32| {
        grid(60, 24, |u, v| {
            let e = (2. * u - 1.).abs();
            let x = (u - 0.5) * l;
            let lebar = (b - tebal) * (1. - e.powf(2.6)).max(0.).powf(0.75) + 0.02;
            let bibir = 0.52 + 0.55 * e.powi(3);
            let lunas = -0.28 + 0.62 * e.powi(4) + tebal;
            let k = 2. * v - 1.;
            let y = lunas + (bibir - lunas) * k.abs().powf(2.1);
            (
                vec3(x, y, lebar * k.signum() * k.abs().powf(0.62)),
                vec2(x * 0.45, (y + k) * 0.5),
            )
        })
    };
    let bibir = |z: f32| {
        let p: Vec<Vec3> = (0..=40)
            .map(|i| {
                let u = i as f32 / 40.;
                let e = (2. * u - 1.).abs();
                vec3(
                    (u - 0.5) * l,
                    0.53 + 0.55 * e.powi(3),
                    z * (b * (1. - e.powf(2.6)).max(0.).powf(0.75) + 0.02),
                )
            })
            .collect();
        Geometry::tube(&p, 0.035, 8)
    };
    let mut rangka = vec![];
    for x in [-1.5_f32, -0.2, 1.2] {
        rangka.push(skala_uv(Geometry::cuboid(0.28, 0.04, 1.12), 0.4, 1.).translate(x, 0.36, 0.));
    }
    let mut bambu = vec![];
    for x in [-1.4_f32, 1.5] {
        let p: Vec<Vec3> = (0..=20)
            .map(|i| {
                let z = (i as f32 / 10. - 1.) * 2.1;
                vec3(
                    x,
                    0.62 + 0.10 * (1. - (z / 2.1).powi(2)) - 0.52 * (z.abs() / 2.1).powi(5),
                    z,
                )
            })
            .collect();
        bambu.push(Geometry::tube(&p, 0.036, 8));
    }
    for z in [-2.1_f32, 2.1] {
        let p: Vec<Vec3> = (0..=24)
            .map(|i| {
                let u = i as f32 / 12. - 1.;
                vec3(u * 2.7, 0.06 + 0.16 * u.abs().powi(4), z)
            })
            .collect();
        bambu.push(Geometry::tube(&p, 0.062, 10));
    }
    vec![
        (badan(0.), kayu.clone().double_sided()),
        (badan(0.03), dalam.clone().double_sided()),
        (
            Geometry::merge([bibir(1.), bibir(-1.)]),
            Material::standard(0xe9e3d2).roughness(0.6),
        ),
        (Geometry::merge(rangka), dalam),
        (
            Geometry::merge(bambu),
            Material::standard(0xcaa765).roughness(0.55),
        ),
    ]
}
