//! Monas, bangunan, pohon, dan bekas cabutan. Satuan Monas: tinggi total sekitar 6.
use crate::{bentuk::*, muat::skala_uv};
use fframes::three_d::*;
use std::f32::consts::{PI, TAU};

fn marble(warm: f32) -> Texture {
    Texture::from_fn_data(512, 512, true, move |u, v| {
        let (x, y) = (u * 8., v * 8.);
        let offset = if y as i32 % 2 == 0 { 0. } else { 0.5 };
        let (fx, fy) = ((x + offset).fract(), y.fract());
        let joint = if fx < 0.035 || fy < 0.045 { 0.80 } else { 1. };
        let slab = 0.93 + 0.09 * cell((x + offset) as i32 % 8, y as i32, 3);
        let vein = (1. - (fbm(vec3(u * 9., v * 9., 1.)) - 0.5).abs() * 9.).clamp(0., 1.) * 0.06;
        shade(
            [243., 238. - warm * 6., 226. - warm * 22.],
            joint * slab * (1. - vein),
        )
    })
}

fn tongue(height: f32, radius: f32, at: f32, lean: f32) -> Geometry {
    // Lidah api: gemuk di bawah, meruncing dan meliuk ke atas.
    const N: usize = 14;
    const M: usize = 16;
    let (mut p, mut idx) = (vec![], vec![]);
    for i in 0..=N {
        let a = i as f32 / N as f32 * TAU;
        for j in 0..=M {
            let t = j as f32 / M as f32;
            let w = radius * (1. - t).powf(0.75) * (0.62 + 1.5 * t * (1. - t));
            let ridge = 1. + 0.16 * (a * 3. + t * 4.).cos();
            let sway = lean * t * t + 0.035 * (t * 7. + at * 3.).sin() * t;
            let (x, z) = (a.sin() * w * ridge + sway, a.cos() * w * ridge * 0.8);
            p.push(vec3(x, t * height, z));
        }
    }
    let m = (M + 1) as u32;
    for i in 0..N as u32 {
        for j in 0..M as u32 {
            let a = i * m + j;
            idx.extend([a, a + m, a + 1, a + m + 1, a + 1, a + m]);
        }
    }
    Geometry::new(p, vec![], vec![], idx).smooth(60.)
}

pub fn monas() -> Vec<Part> {
    let stone = Material::standard(0xffffff)
        .roughness(0.38)
        .env_intensity(0.5)
        .map(marble(0.));
    let plaza = Material::standard(0xe2d3bd)
        .roughness(0.75)
        .env_intensity(0.3)
        .map(marble(1.));
    let dark = Material::standard(0x1c2226)
        .roughness(0.18)
        .env_intensity(1.2);
    let gold = Material::standard(0xffc53a)
        .metalness(0.35)
        .roughness(0.28)
        .env_intensity(1.3)
        .emissive(0xffa814, 0.38);
    let rail = Material::standard(0xb98a3c)
        .metalness(0.8)
        .roughness(0.35)
        .env_intensity(1.4);

    let mut flame = vec![tongue(0.98, 0.17, 0., 0.02)];
    for i in 0..7 {
        let a = i as f32 / 7. * TAU;
        flame.push(
            tongue(
                0.52 + 0.26 * hash(i, 5),
                0.105,
                i as f32,
                0.02 - 0.06 * hash(i, 8),
            )
            .translate(0.105, 0., 0.)
            .rotate_y(a),
        );
    }
    // Relief lipatan pada sisi bawah cawan.
    let ribs = Geometry::merge((0..4).flat_map(|side| {
        (-3..=3).map(move |k| {
            Geometry::tube(
                &[
                    vec3(k as f32 * 0.115, 0.27, 0.47),
                    vec3(k as f32 * 0.155, 0.47, 0.60),
                    vec3(k as f32 * 0.215, 0.62, 0.80),
                ],
                0.013,
                6,
            )
            .rotate_y(side as f32 * PI / 2.)
        })
    }));
    let railing = Geometry::merge((0..4).flat_map(|side| {
        let bar = Geometry::cuboid(1.74, 0.014, 0.014)
            .translate(0., 0.865, 0.87)
            .rotate_y(side as f32 * PI / 2.);
        let posts = (-8..=8).map(move |k| {
            Geometry::cuboid(0.012, 0.075, 0.012)
                .translate(k as f32 * 0.108, 0.83, 0.87)
                .rotate_y(side as f32 * PI / 2.)
        });
        std::iter::once(bar).chain(posts).collect::<Vec<_>>()
    }));
    vec![
        // Pelataran bertangga dan pita hitam bertulisan pada foto.
        (
            loft(
                &[
                    (0., 0., 0.6),
                    (0.88, 0., 0.6),
                    (0.88, 0.05, 0.9),
                    (0.80, 0.05, 0.8),
                    (0.80, 0.1, 0.9),
                    (0.72, 0.1, 0.75),
                    (0.72, 0.15, 0.85),
                    (0., 0.15, 0.5),
                ],
                1.,
                1.,
            ),
            plaza,
        ),
        (
            loft(
                &[(0.52, 0.15, 1.), (0.52, 0.27, 1.), (0., 0.27, 1.)],
                1.,
                1.,
            ),
            dark.clone(),
        ),
        // Cawan: kaki sempit, melebar melengkung, bibir tipis.
        (
            loft(
                &[
                    (0.45, 0.25, 0.55),
                    (0.48, 0.34, 0.6),
                    (0.54, 0.44, 0.66),
                    (0.64, 0.54, 0.72),
                    (0.78, 0.63, 0.8),
                    (0.90, 0.69, 0.9),
                    (0.93, 0.70, 1.),
                    (0.93, 0.785, 1.),
                    (0.90, 0.795, 1.),
                ],
                1.,
                1.,
            ),
            stone.clone(),
        ),
        (
            planar(loft(
                &[
                    (0.90, 0.795, 1.),
                    (0.6, 0.795, 0.98),
                    (0.42, 0.795, 0.9),
                    (0.3, 0.795, 0.7),
                ],
                1.,
                1.,
            )),
            stone.clone(),
        ),
        (
            ribs,
            Material::standard(0xb9b09c)
                .roughness(0.6)
                .env_intensity(0.4),
        ),
        (railing, rail.clone()),
        // Tugu dengan kaki melebar halus.
        (
            loft(
                &[
                    (0.33, 0.795, 0.72),
                    (0.285, 0.84, 0.82),
                    (0.262, 0.95, 0.92),
                    (0.25, 1.2, 1.),
                    (0.225, 2.2, 1.),
                    (0.2, 3.3, 1.),
                    (0.178, 4.3, 1.),
                    (0.17, 4.62, 0.86),
                ],
                1.,
                1.,
            ),
            stone.clone(),
        ),
        // Anjungan: leher melebar, badan, pita jendela, atap.
        (
            loft(
                &[
                    (0.17, 4.6, 0.6),
                    (0.21, 4.68, 0.68),
                    (0.315, 4.78, 0.8),
                    (0.325, 4.8, 1.),
                    (0.325, 4.9, 1.),
                    (0.29, 4.91, 0.7),
                ],
                1.,
                1.,
            ),
            stone.clone(),
        ),
        (loft(&[(0.295, 4.9, 1.), (0.295, 5.0, 1.)], 1., 1.), dark),
        (
            loft(
                &[(0.29, 4.99, 0.7), (0.335, 5.0, 0.8), (0.335, 5.045, 1.)],
                1.,
                1.,
            ),
            stone.clone(),
        ),
        (
            planar(loft(
                &[(0.335, 5.045, 1.), (0.2, 5.05, 0.85), (0., 5.05, 0.75)],
                1.,
                1.,
            )),
            stone,
        ),
        (
            Geometry::lathe(
                &[
                    vec2(0.13, 5.04),
                    vec2(0.15, 5.08),
                    vec2(0.23, 5.14),
                    vec2(0.24, 5.17),
                    vec2(0., 5.17),
                ],
                32,
            ),
            rail,
        ),
        (Geometry::merge(flame).translate(0., 5.13, 0.), gold),
    ]
}

/// Gumpalan tanah berakar yang ikut tercabut.
pub fn soil() -> Vec<Part> {
    let mut g = Geometry::icosahedron(1., 14);
    let mut colors = vec![];
    for p in &mut g.positions {
        let n = fbm(*p * 3.2 + Vec3::splat(4.));
        let down = (-p.y).max(0.);
        let r = 0.78 + 0.26 * (n - 0.5) * (0.4 + down);
        *p = vec3(p.x * r, p.y.min(0.) * (0.62 + 0.75 * (n - 0.35)), p.z * r);
        let speck = noise(*p * 17.);
        let k = 0.55 + 0.75 * n + if speck > 0.78 { 0.5 } else { 0. };
        let c = Rgb::hex(if down < 0.13 { 0x3a2415 } else { 0x8a5a33 }).0 * k;
        colors.push(c.extend(1.));
    }
    g.colors = colors;
    let g = g.smooth(75.);
    let roots = Geometry::merge((0..11).map(|i| {
        let a = i as f32 * 2.4;
        let (r, l) = (0.18 + 0.4 * hash(i, 1), 0.28 + 0.32 * hash(i, 2));
        let o = vec3(a.sin() * r, -0.5 + r * 0.35, a.cos() * r);
        let side = vec3(a.sin(), 0., a.cos());
        Geometry::tube(
            &[
                o,
                o + side * 0.06 - Vec3::Y * l * 0.5,
                o + side * (0.2 * hash(i, 3) - 0.04) - Vec3::Y * l,
            ],
            0.017,
            6,
        )
    }));
    vec![
        (
            g,
            Material::standard(0xffffff)
                .roughness(1.)
                .env_intensity(0.2),
        ),
        (
            roots,
            Material::standard(0x5b3a20)
                .roughness(1.)
                .env_intensity(0.2),
        ),
    ]
}

/// Bekas cabutan: bibir tanah tidak rata dan dasar gelap.
pub fn crater() -> Part {
    const A: usize = 72;
    const R: usize = 18;
    let (mut p, mut col, mut idx) = (vec![], vec![], vec![]);
    for i in 0..=A {
        let a = (i % A) as f32 / A as f32 * TAU;
        let wob = fbm(vec3(a.sin() * 2.2, 3., a.cos() * 2.2)) - 0.5;
        for j in 0..=R {
            let t = j as f32 / R as f32;
            let r = t * (1.08 + wob * 0.5);
            let q = vec3(a.sin() * r, 0., a.cos() * r);
            let n = fbm(q * 5. + Vec3::splat(2.));
            let rim = (-((t - 0.8) / 0.12).powi(2)).exp();
            p.push(vec3(q.x, 0.012 + rim * (0.10 + 0.16 * n), q.z));
            let deep = ((t - 0.45) / 0.33).clamp(0., 1.);
            let c = Rgb::hex(0x140b06)
                .0
                .lerp(Rgb::hex(0x9a6a3e).0 * (0.45 + n), deep * deep);
            col.push(c.extend(1.));
        }
    }
    let m = (R + 1) as u32;
    for i in 0..A as u32 {
        for j in 0..R as u32 {
            let a = i * m + j;
            idx.extend([a, a + 1, a + m, a + m + 1, a + m, a + 1]);
        }
    }
    let mut g = Geometry::new(p, vec![], vec![], idx);
    g.colors = col;
    (
        g,
        Material::standard(0xffffff)
            .roughness(1.)
            .env_intensity(0.1)
            .double_sided(),
    )
}

fn facade(cols: i32, rows: i32, wall: [f32; 3], glass: [f32; 3], band: bool, seed: i32) -> Texture {
    Texture::from_fn_data(512, 512, true, move |u, v| {
        let (x, y) = (u * cols as f32, v * rows as f32);
        let (fx, fy) = (x.fract(), y.fract());
        let window = (band || (0.17..0.83).contains(&fx))
            && (0.2..0.78).contains(&fy)
            && !(band && fx < 0.05);
        if window {
            // Pantulan langit berbeda di tiap jendela, tepi atas lebih gelap.
            let k = 0.72 + 0.5 * cell(x as i32, y as i32, seed) - if fy < 0.3 { 0.22 } else { 0. }
                + 0.18 * (1. - v);
            shade(glass, k)
        } else {
            let sill = if (0.78..0.86).contains(&fy) { 0.72 } else { 1. };
            shade(
                wall,
                sill * (0.95 + 0.07 * noise(vec3(u * 40., v * 40., 1.))),
            )
        }
    })
}

/// Tiga jenis bangunan: menara kaca, blok berbalkon, dan balai beratap limasan.
pub fn building(kind: usize, h: f32) -> Vec<Part> {
    let wall = |t: Texture| {
        Material::standard(0xffffff)
            .roughness(0.35)
            .env_intensity(0.7)
            .map(t)
    };
    let white = Material::standard(0xf3eee2)
        .roughness(0.6)
        .env_intensity(0.4);
    let green = Material::standard(0x4f9a35)
        .roughness(0.95)
        .env_intensity(0.2);
    let grey = Material::standard(0x9aa0a2)
        .roughness(0.5)
        .env_intensity(0.5);
    match kind % 3 {
        0 => {
            let rows = (h / 0.105) as i32;
            vec![
                (
                    loft(&[(0.30, 0., 0.6), (0.30, 0.07, 1.), (0., 0.07, 1.)], 1., 1.),
                    white.clone(),
                ),
                (
                    loft(
                        &[(0.225, 0.06, 0.65), (0.225, 0.3, 1.), (0.225, h, 1.)],
                        0.9,
                        h,
                    ),
                    wall(facade(
                        6,
                        rows,
                        [226., 232., 232.],
                        [58., 138., 168.],
                        true,
                        2,
                    )),
                ),
                (
                    loft(
                        &[
                            (0.225, h, 1.),
                            (0.245, h, 1.),
                            (0.245, h + 0.05, 1.),
                            (0.215, h + 0.05, 1.),
                            (0.215, h + 0.02, 0.6),
                            (0., h + 0.02, 0.8),
                        ],
                        0.9,
                        1.,
                    ),
                    white,
                ),
                (
                    Geometry::rounded_box(0.16, 0.1, 0.13, 0.015, 2).translate(
                        -0.04,
                        h + 0.07,
                        -0.03,
                    ),
                    grey.clone(),
                ),
                (
                    Geometry::cylinder(0.006, 0.008, 0.26, 6).translate(0.09, h + 0.14, 0.08),
                    grey,
                ),
            ]
        }
        1 => {
            let floors = (h / 0.15) as usize;
            let slabs = Geometry::merge((1..=floors).map(|k| {
                let y = k as f32 * h / floors as f32;
                loft(
                    &[
                        (0., y - 0.022, 0.7),
                        (0.262, y - 0.022, 0.7),
                        (0.262, y, 1.),
                        (0., y, 1.),
                    ],
                    1.1,
                    1.,
                )
            }));
            let plants = Geometry::merge((0..6).map(|i| {
                Geometry::icosahedron(0.045 + 0.02 * hash(i, 3), 1).translate(
                    hash(i, 1) * 0.36 - 0.18,
                    h + 0.03,
                    hash(i, 2) * 0.4 - 0.2,
                )
            }));
            vec![
                (
                    loft(
                        &[
                            (0.225, 0., 0.6),
                            (0.225, 0.2, 1.),
                            (0.225, h, 1.),
                            (0., h, 1.),
                        ],
                        1.1,
                        h,
                    ),
                    wall(facade(
                        5,
                        floors as i32,
                        [236., 214., 184.],
                        [66., 96., 108.],
                        false,
                        7,
                    )),
                ),
                (slabs, white),
                (plants, green),
            ]
        }
        _ => {
            let tiles = Texture::from_fn_data(256, 256, true, |u, v| {
                let row = (v * 26.).fract();
                let col = (u * 22. + if (v * 26.) as i32 % 2 == 0 { 0. } else { 0.5 }).fract();
                let k = 0.72 + 0.34 * row - if col < 0.12 { 0.16 } else { 0. }
                    + 0.12 * cell((u * 22.) as i32, (v * 26.) as i32, 4);
                shade([196., 84., 50.], k)
            });
            let b = h * 0.5;
            vec![
                (
                    loft(
                        &[(0.33, 0., 0.6), (0.33, 0.05, 1.), (0., 0.05, 1.)],
                        0.85,
                        1.,
                    ),
                    white.clone(),
                ),
                (
                    loft(&[(0.25, 0.05, 0.6), (0.25, b, 0.85)], 0.85, b),
                    wall(facade(4, 2, [240., 228., 204.], [92., 66., 44.], false, 9)),
                ),
                (
                    loft(
                        &[
                            (0.24, b - 0.02, 0.5),
                            (0.36, b - 0.02, 0.6),
                            (0.365, b, 1.),
                            (0.20, b + 0.12, 1.),
                            (0.10, b + 0.30, 1.),
                            (0., b + 0.32, 1.),
                        ],
                        0.85,
                        0.5,
                    ),
                    Material::standard(0xffffff)
                        .roughness(0.7)
                        .env_intensity(0.3)
                        .map(tiles),
                ),
            ]
        }
    }
}

/// Pohon tajuk lebar (genap) atau palem (ganjil).
pub fn tree(i: usize) -> Vec<Part> {
    let bark = Material::standard(0x6d4c30)
        .roughness(1.)
        .env_intensity(0.2);
    let leaf = Material::standard(0xffffff)
        .roughness(0.85)
        .env_intensity(0.3)
        .double_sided();
    if i.is_multiple_of(2) {
        let trunk = Geometry::merge([
            Geometry::cylinder(0.03, 0.055, 0.42, 9).translate(0., 0.21, 0.),
            Geometry::tube(
                &[
                    vec3(0., 0.28, 0.),
                    vec3(0.09, 0.4, 0.03),
                    vec3(0.17, 0.52, 0.05),
                ],
                0.018,
                6,
            ),
            Geometry::tube(
                &[
                    vec3(0., 0.3, 0.),
                    vec3(-0.08, 0.42, -0.04),
                    vec3(-0.15, 0.55, -0.07),
                ],
                0.018,
                6,
            ),
        ]);
        let mut parts = vec![];
        for b in 0..8 {
            let a = b as f32 * 2.4 + i as f32;
            let ring = if b == 0 { 0. } else { 0.13 + 0.11 * hash(b, i) };
            let c = vec3(
                a.sin() * ring,
                0.6 + if b == 0 { 0.17 } else { 0.13 * hash(b, i + 2) },
                a.cos() * ring,
            );
            let r = 0.16 + 0.05 * hash(b, i + 4);
            let mut g = Geometry::icosahedron(1., 9);
            g.colors = g
                .positions
                .iter_mut()
                .map(|p| {
                    let n = fbm(*p * 4.5 + c * 20.);
                    let fine = noise(*p * 13. + c * 9.);
                    let up = p.y;
                    *p = c + *p * r * (0.78 + 0.42 * n + 0.12 * fine) * vec3(1., 0.82, 1.);
                    // Celah antar daun gelap, pucuk terang.
                    let k = (0.22 + 0.62 * n + 0.42 * fine + 0.34 * up).clamp(0.12, 1.5);
                    (Rgb::hex(if b % 3 == 0 { 0x6fae35 } else { 0x4c9630 }).0 * k).extend(1.)
                })
                .collect();
            parts.push(g.smooth(75.));
        }
        vec![(trunk, bark), (Geometry::merge(parts), leaf)]
    } else {
        let top = vec3(0.09, 0.78, 0.02);
        let trunk = Geometry::tube(
            &[
                Vec3::ZERO,
                vec3(0.015, 0.3, 0.),
                vec3(0.05, 0.58, 0.01),
                top,
            ],
            0.026,
            8,
        );
        let fronds = Geometry::merge((0..13).map(|k| {
            let a = k as f32 / 13. * TAU + hash(k, i) * 0.25;
            let droop = 0.16 + 0.2 * hash(k, i + 1);
            let (mut p, mut col, mut idx) = (vec![], vec![], vec![]);
            const S: usize = 12;
            for s in 0..=S {
                let t = s as f32 / S as f32;
                // Tepi bergerigi menyerupai anak daun.
                let w = 0.075
                    * (PI * (0.08 + 0.92 * t)).sin().max(0.)
                    * if s % 2 == 0 { 1. } else { 0.62 };
                let mid = vec3(t * 0.42, 0.13 * (t * 2.4).sin() - droop * t * t, 0.);
                for z in [-1., 0., 1.] {
                    p.push(top + mid + vec3(0., -0.45 * w * f32::abs(z), z * w));
                    col.push(
                        (Rgb::hex(0x5da639).0 * (0.55 + 0.7 * t + if z == 0. { 0.3 } else { 0. }))
                            .extend(1.),
                    );
                }
            }
            for s in 0..S as u32 {
                for e in 0..2 {
                    let a = s * 3 + e;
                    idx.extend([a, a + 1, a + 3, a + 4, a + 3, a + 1]);
                }
            }
            let mut g = Geometry::new(p, vec![], vec![], idx);
            g.colors = col;
            g.translate(-top.x, 0., -top.z)
                .rotate_y(a)
                .translate(top.x, 0., top.z)
        }));
        vec![(trunk, bark), (fronds, leaf)]
    }
}

/// Rumah beratap pelana: dinding, atap, dan lisplang.
pub fn rumah(
    s: &mut Scene,
    p: Vec3,
    (w, d, h): (f32, f32, f32),
    dinding: &Material,
    atap: &Material,
) {
    s.add(Node::mesh(
        Geometry::cuboid(w, h, d).translate(p.x, p.y + h / 2., p.z),
        dinding.clone(),
    ));
    let (a, t) = (0.42_f32, 0.35);
    let l = (d / 2. + t) / a.cos();
    for k in [1., -1.] {
        let g = skala_uv(Geometry::cuboid(w + 0.7, 0.05, l), (w + 0.7) / 2.4, l / 2.4)
            .translate(0., 0., l / 2.)
            .rotate_x(a);
        let g = if k < 0. {
            g.rotate_y(std::f32::consts::PI)
        } else {
            g
        };
        let y = p.y + h + (d / 2.) * a.tan();
        s.add(Node::mesh(g.translate(p.x, y, p.z), atap.clone()));
    }
}
