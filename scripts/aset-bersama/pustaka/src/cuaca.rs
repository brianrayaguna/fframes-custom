//! Hujan dan percikan air dalam ruang 3D. `f` dalam frame pada 30 fps.
use crate::{bentuk::hash, muat::trs};
use fframes::three_d::*;

/// Tirai hujan 3D: garis tipis jatuh di kotak `ukur` berpusat di `c` (dasar kotak di c.y).
#[allow(clippy::too_many_arguments)]
pub fn hujan(s: &mut Scene, c: Vec3, ukur: Vec3, n: usize, f: f32, laju: f32, tebal: f32, o: f32) {
    let t = f / 30.;
    let g = Geometry::cylinder(tebal * 0.4, tebal, 1., 4);
    let m = (0..n).map(|i| {
        let r = |k| hash(i * 7 + 3, k);
        let y = 1. - (r(3) + t * laju * (0.85 + 0.3 * r(4)) / ukur.y).fract();
        let p = c + vec3(
            (r(1) - 0.5) * ukur.x + 0.04 * y * ukur.y,
            y * ukur.y,
            (r(2) - 0.5) * ukur.z,
        );
        Mat4::from_scale_rotation_translation(
            vec3(1., laju * (0.022 + 0.02 * r(5)), 1.),
            Quat::from_rotation_z(-0.05),
            p,
        )
    });
    s.add(
        Node::instanced(g, Material::unlit(0xcfe6f2).opacity(o), Instances::new(m))
            .shadows(false, false),
    );
}
/// Percikan dan cincin air di tanah datar.
pub fn percik(s: &mut Scene, c: Vec3, lx: f32, lz: f32, n: usize, f: f32, k: f32) {
    let mut titik = vec![];
    let mut cincin = vec![];
    for i in 0..n {
        let per = 11. + 8. * hash(i, 1);
        let u = f / per + hash(i, 2);
        let (id, a) = (u.floor() as usize, u.fract());
        let r = |q| hash(i * 131 + id * 17, q);
        let p = c + vec3((r(3) - 0.5) * lx, 0.004, (r(4) - 0.5) * lz);
        cincin.push(trs(p, 0., k * (0.010 + 0.050 * a)));
        if a < 0.5 {
            for j in 0..3 {
                let w = r(5 + j) * std::f32::consts::TAU;
                let h = a * 2.;
                titik.push(
                    Particle::new(
                        p + vec3(
                            w.cos() * 0.05 * h,
                            0.075 * (h - h * h) * 4. * (0.5 + r(9 + j)),
                            w.sin() * 0.05 * h,
                        ) * k,
                        0.009 * k,
                        0xe8f6ff,
                    )
                    .opacity(0.75 * (1. - h)),
                );
            }
        }
    }
    s.add(
        Node::instanced(
            Geometry::ring(0.86, 1., 26).rotate_x(-std::f32::consts::FRAC_PI_2),
            Material::unlit(0xb8d4e0).opacity(0.13),
            Instances::new(cincin),
        )
        .shadows(false, false),
    );
    s.add(Node::particles(titik, Blending::Normal));
}
