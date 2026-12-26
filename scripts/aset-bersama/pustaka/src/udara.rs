//! Awan, kabut, dan satelit.
use crate::bentuk::*;
use fframes::three_d::*;
use std::{
    f32::consts::{PI, TAU},
    sync::Arc,
};

/// Awan dari butir lembut: terang di atas, kebiruan di bawah.
pub fn puff(
    out: &mut Vec<Particle>,
    c: Vec3,
    size: f32,
    seed: usize,
    opacity: f32,
    light: Rgb,
    shade: Rgb,
) {
    // Sembilan gumpal; tiap gumpal terang di sisi matahari dan berbayang di bawah.
    let sun = vec3(-0.45, 0.8, 0.4).normalize();
    for i in 0..99 {
        let (b, j) = (seed + (i % 9) * 7, seed + i * 3);
        let k = (i % 9) as f32 / 8. * 2. - 1.;
        let big = (1. - k * k * 0.75) * (0.75 + 0.45 * hash(b, 2));
        let base = vec3(
            k * 1.75 + (hash(b, 1) - 0.5) * 0.3,
            big * 0.26 - 0.12,
            (hash(b, 3) - 0.5) * 0.7,
        );
        let y = hash(j, 1) * 2. - 1.;
        let a = hash(j, 2) * TAU;
        let q = (1. - y * y).sqrt();
        let n = vec3(q * a.cos(), y, q * a.sin());
        let p = c + (base + n * vec3(0.42, 0.34, 0.38) * big * hash(j, 3).sqrt()) * size;
        let lit = (0.55 + 0.45 * n.dot(sun) + (p.y - c.y) / size * 0.35).clamp(0., 1.);
        out.push(
            Particle::new(
                p,
                size * big * (0.13 + 0.20 * hash(j, 4)),
                shade.lerp(light, lit),
            )
            .opacity(opacity * (0.55 + 0.45 * hash(j, 5))),
        );
    }
}

/// Kabut tipis memanjang.
pub fn wisp(out: &mut Vec<Particle>, c: Vec3, size: f32, seed: usize, opacity: f32, color: Rgb) {
    for i in 0..16 {
        let t = i as f32 / 15. - 0.5;
        let p = c + vec3(
            t * 5.,
            (t * 7. + seed as f32).sin() * 0.12 + 0.2 * hash(seed + i, 1),
            0.5 * hash(seed + i, 2),
        ) * size;
        out.push(
            Particle::new(p, size * (0.35 + 0.4 * hash(seed + i, 3)), color)
                .opacity(opacity * (1. - 1.8 * t.abs()).max(0.05)),
        );
    }
}

/// Satelit altimetri. Antena menghadap -Y. Rentang panel 6.
pub fn satellite(foil: &Arc<Texture>) -> Vec<Part> {
    let cells = tex(512, 256, |u, v| {
        let (x, y) = (u * 12., v * 5.);
        let (fx, fy) = (x.fract(), y.fract());
        if !(0.05..0.95).contains(&fx) || !(0.05..0.95).contains(&fy) {
            return [176, 184, 196];
        }
        let thin = if (fx * 5.).fract() < 0.09 { 26. } else { 0. };
        let k = 0.75 + 0.5 * hash(x as usize + 13 * y as usize, 4);
        [
            (14. * k + thin) as u8,
            (38. * k + thin) as u8,
            (104. * k + thin) as u8,
        ]
    });
    let gold = Material::standard(0xf2b445)
        .metalness(0.9)
        .roughness(0.30)
        .env_intensity(1.5)
        .normal_map(foil.clone())
        .normal_scale(1.1);
    let white = paint(0xeef1f3);
    let panel = |s: f32| {
        Geometry::merge(
            (0..3)
                .map(|i| {
                    Geometry::rounded_box(0.72, 0.03, 0.92, 0.008, 1).translate(
                        s * (1.05 + i as f32 * 0.76),
                        0.,
                        0.,
                    )
                })
                .collect::<Vec<_>>(),
        )
    };
    let bar = |a: Vec3, b: Vec3, r: f32| Geometry::tube(&[a, a.lerp(b, 0.5), b], r, 8);
    let dish: Vec<Vec2> = (0..=14)
        .map(|i| {
            let r = i as f32 / 14. * 0.46;
            vec2(r.max(0.001), -r * r * 0.75)
        })
        .collect();
    let mut out = vec![
        (Geometry::rounded_box(0.72, 0.86, 0.78, 0.03, 3), gold),
        (
            Geometry::rounded_box(0.76, 0.07, 0.82, 0.02, 2).translate(0., 0.44, 0.),
            white.clone(),
        ),
        (
            Geometry::merge([panel(1.), panel(-1.)]).rotate_x(0.35),
            Material::standard(0xffffff)
                .roughness(0.22)
                .metalness(0.25)
                .clearcoat(0.8)
                .env_intensity(1.1)
                .map(cells),
        ),
        (
            Geometry::merge([
                bar(vec3(0.3, 0., 0.), vec3(2.95, 0., 0.), 0.022),
                bar(vec3(-0.3, 0., 0.), vec3(-2.95, 0., 0.), 0.022),
            ]),
            Material::metal(0xc9d0d8, 0.3),
        ),
        (
            Geometry::lathe(&dish, 40).translate(0., -0.46, 0.),
            white.clone().double_sided(),
        ),
        (
            Geometry::merge([
                bar(vec3(0.24, -0.6, 0.), vec3(0., -0.95, 0.), 0.012),
                bar(vec3(-0.12, -0.6, 0.2), vec3(0., -0.95, 0.), 0.012),
                bar(vec3(-0.12, -0.6, -0.2), vec3(0., -0.95, 0.), 0.012),
                Geometry::sphere(0.05, 16, 10).translate(0., -0.95, 0.),
            ]),
            Material::metal(0xd8dde2, 0.25),
        ),
        (
            Geometry::merge([
                bar(vec3(0.25, 0.45, 0.25), vec3(0.42, 0.95, 0.4), 0.010),
                bar(vec3(-0.25, 0.45, 0.25), vec3(-0.35, 0.85, 0.42), 0.010),
                Geometry::cylinder(0.09, 0.11, 0.18, 20).translate(-0.1, 0.55, -0.1),
                Geometry::cylinder(0.055, 0.055, 0.12, 16)
                    .rotate_x(PI / 2.)
                    .translate(0.18, 0.15, 0.43),
            ]),
            Material::metal(0xaab2ba, 0.35),
        ),
        (
            Geometry::sphere(0.03, 12, 8).translate(0.42, 0.95, 0.4),
            Material::unlit(Rgb::hex(0xff3b30) * 3.),
        ),
    ];
    // Radiator bersirip, pelacak bintang, pendorong, dan kabel.
    let mut fins = vec![];
    for i in 0..9 {
        fins.push(Geometry::cuboid(0.50, 0.012, 0.03).translate(
            0.,
            -0.22 + i as f32 * 0.055,
            0.405,
        ));
        fins.push(Geometry::cuboid(0.50, 0.012, 0.03).translate(
            0.,
            -0.22 + i as f32 * 0.055,
            -0.405,
        ));
    }
    out.push((
        Geometry::merge(fins),
        Material::metal(0xf4f7fa, 0.35).env_intensity(1.3),
    ));
    out.push((
        Geometry::merge(
            [0.405, -0.405]
                .map(|z| Geometry::rounded_box(0.56, 0.54, 0.014, 0.004, 1).translate(0., 0., z)),
        ),
        paint(0x39424c),
    ));
    let mut top = vec![];
    for (x, z) in [
        (-0.2, 0.18),
        (0.02, 0.18),
        (0.24, 0.18),
        (-0.2, -0.2),
        (0.24, -0.2),
    ] {
        top.push(Geometry::rounded_box(0.17, 0.05, 0.26, 0.01, 1).translate(x, 0.49, z));
    }
    out.push((
        Geometry::merge(top),
        Material::standard(0x2a3a5a)
            .roughness(0.25)
            .metalness(0.4)
            .clearcoat(0.6),
    ));
    let nozzle = |x: f32, z: f32| Geometry::cylinder(0.03, 0.055, 0.09, 18).translate(x, -0.47, z);
    out.push((
        Geometry::merge([
            nozzle(0.29, 0.31),
            nozzle(-0.29, 0.31),
            nozzle(0.29, -0.31),
            nozzle(-0.29, -0.31),
        ]),
        Material::metal(0x545b62, 0.4).double_sided(),
    ));
    let mut hinge = vec![];
    for s in [-1f32, 1.] {
        for i in 0..3 {
            let x = s * (0.67 + i as f32 * 0.76);
            for z in [-0.34, 0.34] {
                hinge.push(Geometry::rounded_box(0.07, 0.05, 0.06, 0.008, 1).translate(x, 0., z));
            }
        }
        for z in [-0.475, 0.475] {
            hinge.push(Geometry::cuboid(2.28, 0.036, 0.022).translate(s * 1.81, 0., z));
        }
    }
    out.push((
        Geometry::merge(hinge).rotate_x(0.35),
        Material::metal(0xd5dbe2, 0.3),
    ));
    out
}
