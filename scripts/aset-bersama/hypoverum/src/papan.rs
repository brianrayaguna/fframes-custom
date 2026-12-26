//! Things that carry the facts: pictures in frames, 3D titles, charts, arrows, thought clouds.
//! `t` is always the time since the thing's own cue, in seconds.
use crate::gerak::{halus, keluar, lenting, muncul};
use crate::tempat::bingkai_profil;
use fframes::three_d::*;
use fframes::{FFramesContext, Svgr};
use std::sync::Arc;

pub const MERAH: u32 = 0xe02020;
/// A drawing as a texture of `w` x `h` pixels, for [`gambar`], [`lukisan`] and [`awan_pikiran`].
pub fn svg(ctx: &FFramesContext<'_, '_>, isi: Svgr<'_>, w: u32, h: u32) -> Option<Arc<Texture>> {
    Some(Arc::new(Texture::from_image(&ctx.render_svgr(isi, w, h)?)))
}
/// A second 3D scene as a texture: the inside of a picture, a screen or a thought.
pub fn adegan(s: &Scene, c: &Camera, w: u32, h: u32) -> Arc<Texture> {
    Arc::new(Texture::from_image(&Renderer::new(w, h).render(s, c)))
}
/// Flat picture that faces +Z; its transparent parts stay open.
pub fn gambar(t: Arc<Texture>, w: f32, h: f32, menyala: bool) -> Node {
    let m = if menyala {
        Material::unlit(Rgb::WHITE)
    } else {
        Material::standard(0xffffff).roughness(0.6)
    };
    Node::mesh(Geometry::plane(w, h), m.map(t).transparent()).shadows(false, true)
}
/// Picture in a heavy gold frame, centred at `p`.
pub fn lukisan(s: &mut Scene, t: Arc<Texture>, (w, h): (f32, f32), p: Vec3, yaw: f32) -> NodeId {
    let id = s.add(Node::group().with_position(p).rotate_y(yaw));
    s.add_to(
        id,
        Node::mesh(
            Geometry::plane(w, h),
            Material::standard(0xffffff)
                .roughness(0.55)
                .map(t)
                .clearcoat(0.25),
        )
        .at(0., 0., 0.02)
        .shadows(false, true),
    );
    let l = (w + h) * 0.045;
    let profil: Vec<_> = [
        (0., 0.015),
        (0.10, 0.35),
        (0.18, 0.30),
        (0.30, 0.42),
        (0.48, 0.95),
        (0.62, 1.0),
        (0.74, 0.85),
        (0.80, 0.55),
        (0.92, 0.62),
        (1., 0.45),
        (1., 0.),
    ]
    .map(|(d, z)| (d * l, z * l * 0.8))
    .to_vec();
    let emas = Material::metal(0xd8a848, 0.34);
    s.add_to(id, Node::mesh(bingkai_profil(w, h, &profil), emas.clone()));
    // Ornaments in the corners and in the middle of each side.
    let (a, b) = (w * 0.5 + l * 0.55, h * 0.5 + l * 0.55);
    for (x, y, k) in [
        (-a, -b, 1.),
        (a, -b, 1.),
        (-a, b, 1.),
        (a, b, 1.),
        (0., b, 0.8),
        (0., -b, 0.8),
        (-a, 0., 0.8),
        (a, 0., 0.8),
    ] {
        let mut g = vec![Geometry::sphere(l * 0.30, 24, 16).scale(1., 1., 0.7)];
        for i in 0..8 {
            let (sn, cs) = (i as f32 / 8. * std::f32::consts::TAU).sin_cos();
            g.push(
                Geometry::sphere(l * 0.17, 18, 12)
                    .scale(1., 1., 0.7)
                    .translate(cs * l * 0.40, sn * l * 0.40, -l * 0.05),
            );
        }
        s.add_to(
            id,
            Node::mesh(Geometry::merge(g), emas.clone())
                .at(x, y, l * 0.75)
                .scaled(k),
        );
    }
    id
}
/// Solid letters centred on the origin; `ukuran` is the height of the em. Build long texts once.
pub fn huruf(font: &[u8], isi: &str, ukuran: f32) -> Geometry {
    let g = Geometry::text(font, isi, ukuran, ukuran * 0.20, ukuran * 0.018)
        .unwrap_or_else(|_| Geometry::cuboid(1e-4, 1e-4, 1e-4));
    let b = g.bounds();
    let c = (b.min + b.max) * 0.5;
    if c.is_finite() {
        g.translate(-c.x, 0., 0.)
    } else {
        g
    }
}
/// A label of solid letters, white with a dark back so that it reads on every background.
pub fn label(s: &mut Scene, font: &[u8], isi: &str, ukuran: f32, warna: u32, p: Vec3, skala: f32) {
    let g = huruf(font, isi, ukuran);
    let belakang = Geometry::merge((0..12).map(|i| {
        let (sn, cs) = (i as f32 / 12. * std::f32::consts::TAU).sin_cos();
        g.clone()
            .translate(cs * ukuran * 0.055, sn * ukuran * 0.055, -ukuran * 0.12)
    }));
    let id = s.add(Node::group().with_position(p).scaled(skala.max(0.001)));
    s.add_to(
        id,
        Node::mesh(belakang, Material::unlit(0x1c1412).no_fog()).shadows(false, false),
    );
    s.add_to(
        id,
        Node::mesh(
            g,
            Material::standard(warna)
                .roughness(0.5)
                .emissive(warna, 0.35)
                .no_fog(),
        )
        .shadows(false, false),
    );
}
/// Letters that slam in towards the wall, `t` seconds after their cue.
pub fn hantam(g: Arc<Geometry>, m: Material, p: Vec3, t: f32) -> Node {
    let k = keluar(t / 0.16);
    Node::mesh(g, m)
        .with_position(p + Vec3::Z * 0.9 * (1. - k))
        .scaled(if t < 0. { 0.001 } else { 1. + 0.8 * (1. - k) })
}
/// A number with Indonesian thousands points that counts up within `lama` seconds.
pub fn hitung(sampai: f32, t: f32, lama: f32) -> String {
    let n = (sampai * keluar(t / lama)).round().max(0.) as u64;
    let s = n.to_string();
    let mut hasil = String::new();
    for (i, c) in s.chars().enumerate() {
        if i > 0 && (s.len() - i).is_multiple_of(3) {
            hasil.push('.');
        }
        hasil.push(c);
    }
    hasil
}
#[derive(Debug, Clone, PartialEq)]
pub struct Batang {
    pub nama: String,
    pub nilai: f32,
    pub satuan: String,
    pub warna: u32,
    /// Second at which it grows.
    pub mulai: f32,
}
/// Bar chart on the ground, centred at `p` and `tinggi` high at the value `puncak`. Bars keep
/// their true ratio.
pub fn grafik(
    s: &mut Scene,
    font: &[u8],
    isi: &[Batang],
    (puncak, tinggi): (f32, f32),
    p: Vec3,
    t: f32,
) {
    let jarak = 0.62;
    for (i, b) in isi.iter().enumerate() {
        let u = t - b.mulai;
        if u < 0. {
            continue;
        }
        let x = (i as f32 - (isi.len() as f32 - 1.) * 0.5) * jarak;
        let h = (b.nilai / puncak * tinggi * lenting(u / 0.7)).max(0.02);
        let q = p + Vec3::X * x;
        s.add(
            Node::mesh(
                Geometry::rounded_box(0.40, h, 0.40, 0.02_f32.min(h * 0.4), 4),
                Material::standard(b.warna).roughness(0.35).clearcoat(0.5),
            )
            .with_position(q + Vec3::Y * h * 0.5),
        );
        let gelap = Material::standard(0x2a2320).roughness(0.5);
        let k = muncul(u);
        let angka = format!("{}{}", hitung(b.nilai, u, 0.7), b.satuan);
        s.add(
            Node::mesh(huruf(font, &angka, 0.135), gelap.clone())
                .with_position(q + vec3(0., h + 0.06, 0.12))
                .scaled(k),
        );
        s.add(
            Node::mesh(huruf(font, &b.nama, 0.082), gelap)
                .with_position(q + vec3(0., 0.012, 0.42))
                .rotate_x(-0.35)
                .scaled(k),
        );
    }
}
/// Fat arrow whose tip is at the origin and that points to -Y; it nods after its cue.
pub fn panah(p: Vec3, putar: f32, t: f32) -> Node {
    let g = [
        (0., 0.),
        (0.15, 0.17),
        (0.062, 0.17),
        (0.062, 0.44),
        (-0.062, 0.44),
        (-0.062, 0.17),
        (-0.15, 0.17),
    ]
    .map(|p| vec2(p.0, p.1));
    let naik = 0.035 * (t * 6.).sin().abs();
    let q = Quat::from_rotation_z(putar);
    Node::mesh(
        Geometry::extrude(&g, 0.08, 0.014),
        Material::standard(MERAH).roughness(0.35).clearcoat(0.6),
    )
    .with_position(p + q * Vec3::Y * naik)
    .with_rotation(q)
    .scaled(muncul(t))
}
/// Red ruler that grows from `a` to `b` within `lama` seconds, with a tick at each end.
pub fn mistar(s: &mut Scene, a: Vec3, b: Vec3, tebal: f32, t: f32, lama: f32) {
    if t <= 0. {
        return;
    }
    let u = b - a;
    let l = (u.length() * halus(t / lama)).max(1e-3);
    let q = Quat::from_rotation_arc(Vec3::Y, u.normalize_or(Vec3::Y));
    let m = Material::standard(MERAH)
        .roughness(0.4)
        .emissive(MERAH, 0.25);
    let g = [
        Geometry::cylinder(tebal * 0.5, tebal * 0.5, l, 20).translate(0., l * 0.5, 0.),
        Geometry::cylinder(tebal * 0.5, tebal * 0.5, tebal * 7., 20)
            .rotate_z(std::f32::consts::FRAC_PI_2),
        Geometry::cylinder(tebal * 0.5, tebal * 0.5, tebal * 7., 20)
            .rotate_z(std::f32::consts::FRAC_PI_2)
            .translate(0., l, 0.),
    ];
    s.add(
        Node::mesh(Geometry::merge(g), m)
            .with_position(a)
            .with_rotation(q)
            .shadows(false, false),
    );
}
/// Cross or tick, 0.6 m wide.
pub fn tanda(benar: bool, p: Vec3, t: f32) -> Node {
    let palang = |a: Vec2, b: Vec2| {
        let d = b - a;
        Geometry::rounded_box(d.length() + 0.12, 0.13, 0.10, 0.03, 4)
            .rotate_z(d.y.atan2(d.x))
            .translate((a.x + b.x) * 0.5, (a.y + b.y) * 0.5, 0.)
    };
    let (g, w) = if benar {
        (
            vec![
                palang(vec2(-0.24, 0.), vec2(-0.07, -0.18)),
                palang(vec2(-0.07, -0.18), vec2(0.27, 0.22)),
            ],
            0x2ca850,
        )
    } else {
        (
            vec![
                palang(vec2(-0.22, -0.22), vec2(0.22, 0.22)),
                palang(vec2(-0.22, 0.22), vec2(0.22, -0.22)),
            ],
            MERAH,
        )
    };
    hantam(
        Arc::new(Geometry::merge(g)),
        Material::standard(w).roughness(0.35).clearcoat(0.6),
        p,
        t,
    )
}
/// Soft white cloud with a picture in it and three puffs that lead to the head at `dari`.
pub fn awan_pikiran(s: &mut Scene, isi: Option<Arc<Texture>>, p: Vec3, dari: Vec3, t: f32) {
    let putih = Material::standard(0xfbfbfd)
        .roughness(0.9)
        .emissive(0xffffff, 0.12);
    for i in 0..3 {
        let f = (i as f32 + 0.6) / 3.4;
        let q = dari.lerp(p - Vec3::Y * 0.30, f) + Vec3::Y * 0.012 * (t * 2. + i as f32).sin();
        s.add(
            Node::mesh(
                Geometry::sphere(0.030 + 0.020 * i as f32, 28, 18),
                putih.clone(),
            )
            .with_position(q)
            .scaled(muncul(t - i as f32 * 0.09)),
        );
    }
    let id = s.add(
        Node::group()
            .with_position(p + Vec3::Y * 0.015 * (t * 1.6).sin())
            .scaled(0.66 * muncul(t - 0.27)),
    );
    let mut g = vec![Geometry::sphere(1., 48, 32).scale(0.50, 0.32, 0.10)];
    for i in 0..13 {
        let (sn, cs) = (i as f32 / 13. * std::f32::consts::TAU).sin_cos();
        let r = 0.155 + 0.030 * (i as f32 * 2.4).sin();
        g.push(
            Geometry::sphere(r, 32, 22)
                .scale(1., 1., 0.62)
                .translate(cs * 0.46, sn * 0.29, 0.),
        );
    }
    s.add_to(id, Node::mesh(Geometry::merge(g), putih));
    if let Some(i) = isi {
        let k = halus((t - 0.4) / 0.2);
        let mut n = gambar(i, 0.80, 0.50, true).at(0., 0., 0.165);
        if let Some(m) = n.material_mut() {
            m.opacity = k;
        }
        s.add_to(id, n);
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn titik_ribuan() {
        assert_eq!(hitung(1_234_567., 9., 1.).len(), 9);
        assert_eq!(hitung(8849., 9., 1.), "8.849");
        assert_eq!(hitung(8849., -1., 1.), "0");
    }
}
