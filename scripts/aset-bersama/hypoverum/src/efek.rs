//! Api, asap, dan air nyata untuk [`crate::latar`]. Semua fungsi hanya bergantung pada waktu, jadi
//! frame boleh dirender tanpa urutan. Pasang hasilnya lewat [`crate::latar::Saat::isi`].
use fframes::three_d::*;
use rayon::prelude::*;
use std::f32::consts::{PI, TAU};

fn acak(x: i32, y: i32, z: i32) -> f32 {
    let mut h = (x as u32).wrapping_mul(0x8da6_b343)
        ^ (y as u32).wrapping_mul(0xd816_3841)
        ^ (z as u32).wrapping_mul(0xcb1a_b31f);
    h = (h ^ (h >> 13)).wrapping_mul(0x5bd1_e995);
    ((h ^ (h >> 15)) & 0xff_ffff) as f32 / 16_777_215.
}
fn derau(p: Vec3) -> f32 {
    let (i, f) = (p.floor(), p - p.floor());
    let w = f * f * (Vec3::splat(3.) - 2. * f);
    let (x, y, z) = (i.x as i32, i.y as i32, i.z as i32);
    let a = |dx, dy, dz| acak(x + dx, y + dy, z + dz);
    let l = |a: f32, b: f32, t: f32| a + (b - a) * t;
    let sisi = |dz| {
        l(
            l(a(0, 0, dz), a(1, 0, dz), w.x),
            l(a(0, 1, dz), a(1, 1, dz), w.x),
            w.y,
        )
    };
    l(sisi(0), sisi(1), w.z)
}
/// Derau bertingkat di sekitar nol, kira-kira dari -1 sampai 1.
fn gumpal(mut p: Vec3, tingkat: u32) -> f32 {
    let (mut s, mut a) = (0., 1.);
    for _ in 0..tingkat {
        s += a * (derau(p) * 2. - 1.);
        p = p * 2.03 + vec3(17.1, 9.2, 3.7);
        a *= 0.5;
    }
    s
}
fn halus(a: f32, b: f32, x: f32) -> f32 {
    let t = ((x - a) / (b - a)).clamp(0., 1.);
    t * t * (3. - 2. * t)
}
fn lukis(w: u32, h: u32, f: impl Fn(f32, f32) -> [f32; 4] + Sync) -> Texture {
    let isi: Vec<u8> = (0..w * h)
        .into_par_iter()
        .flat_map_iter(|i| {
            let (x, y) = ((i % w) as f32 + 0.5, (i / w) as f32 + 0.5);
            // u dari -1 sampai 1, v dari 0 di pangkal sampai 1 di ujung.
            f(x / w as f32 * 2. - 1., 1. - y / h as f32)
                .map(|c| (c.clamp(0., 1.) * 255.).round() as u8)
        })
        .collect();
    Texture::from_rgba8(w, h, &isi, true)
}
/// Bidang tegak berukuran `uk` dengan alas di `p`, menghadap `mata`.
fn tegak(uk: Vec2, p: Vec3, mata: Vec3, m: Material) -> Node {
    let d = mata - p;
    Node::mesh(Geometry::plane(uk.x, uk.y), m)
        .with_position(p + Vec3::Y * (uk.y * 0.5))
        .rotate_y(d.x.atan2(d.z))
        .shadows(false, false)
}

/// Lidah api setinggi `tinggi` meter dengan pangkal di `p`. `terang` 2 cocok untuk malam.
///
/// Tambahkan [`crate::latar::Sumber::Titik`] di kelompok cahaya sendiri, lalu kalikan kelompok itu
/// dengan [`kedip`] supaya nyala dan cahaya di sekitarnya berubah bersama.
pub fn api(p: Vec3, tinggi: f32, t: f32, benih: u32, terang: f32, mata: Vec3) -> Vec<Node> {
    (0..3)
        .map(|i| {
            let s = (benih * 7 + i * 13) as f32;
            let gambar = lukis(224, 320, |u, v| {
                let naik = vec3(u * 1.5 + s, v * 2.1 - t * 2.3, t * 0.7 + s);
                let goyang = gumpal(naik, 3) * 0.34 * halus(0.02, 0.6, v);
                let x = u + goyang + 0.10 * (t * 2.1 + s).sin() * v;
                let lebar = 0.62 * (1. - v).max(0.).powf(0.75) * (0.55 + 0.45 * halus(0., 0.16, v));
                let sobek = gumpal(vec3(x * 3.2 + s, v * 3.0 - t * 3.4, t * 1.1), 4);
                let panas = 1. - x.abs() / lebar.max(0.02) + sobek * (0.25 + 0.95 * v) - 0.25 * v;
                let k = halus(0.0, 0.85, panas)
                    * halus(0., 0.14, v - 0.06 * x.abs())
                    * halus(1., 0.9, v);
                let tepi = halus(1., 0.8, u.abs());
                // Merah di tepi, jingga di tengah, kuning di inti.
                let c = k * tepi;
                [c.powf(0.6), c.powf(1.2) * 0.80, c.powf(3.) * 0.22, 1.]
            });
            let geser = (i as f32 - 1.) * 0.16 * tinggi;
            let besar = tinggi * [0.78, 1., 0.70][i as usize];
            let arah = (mata - p).with_y(0.).normalize_or(Vec3::Z);
            let kanan = Vec3::Y.cross(arah);
            let letak = p + kanan * geser + arah * (0.03 * i as f32 * tinggi);
            let mut m = Material::glow(Rgb::WHITE, terang)
                .map(gambar)
                .double_sided();
            m.depth_write = false;
            tegak(vec2(besar * 0.72, besar), letak, mata, m)
        })
        .collect()
}
/// Kedipan cahaya api di sekitar 1. Pakai `benih` yang sama dengan [`api`].
pub fn kedip(t: f32, benih: u32) -> f32 {
    1. + 0.16 * gumpal(vec3(t * 5.5, benih as f32 * 3.1, 0.5), 3)
}
/// Bara yang naik dan padam di atas pangkal api `p`.
pub fn bara(p: Vec3, tinggi: f32, t: f32, n: usize) -> Node {
    let isi = (0..n).map(|i| {
        let r = |k| acak(i as i32, k, 91);
        let umur = 1.4 + 1.6 * r(1);
        let a = (t / umur + r(2)).fract();
        let q = vec3(i as f32 * 3.7, a * 2.2, r(3) * 9.);
        let geser = vec3(gumpal(q, 2), 0., gumpal(q + Vec3::splat(5.), 2)) * (0.22 * tinggi);
        let letak = p + vec3(0., a * tinggi * (1.2 + r(4)), 0.) + geser * (0.3 + a);
        let nyala = (1. - a).powf(1.5) * 4.;
        Particle::new(letak, tinggi * 0.009, Rgb(vec3(1., 0.36, 0.08) * nyala))
    });
    Node::particles(isi.collect(), Blending::Additive)
}
/// Kepulan asap setinggi `tinggi` dengan pangkal di `p`. Isi `warna` dengan warna cahaya sekitar.
pub fn asap(p: Vec3, tinggi: f32, t: f32, benih: u32, pekat: f32, warna: Rgb, mata: Vec3) -> Node {
    let s = benih as f32 * 11.3;
    let gambar = lukis(224, 320, |u, v| {
        let alir = vec3(u * 1.3 + s, v * 2.4 - t * 0.55, t * 0.16);
        let x = u + gumpal(alir, 3) * 0.30 * v + 0.16 * v * (t * 0.4 + s).sin();
        let lebar = 0.10 + 0.52 * v.powf(0.8);
        let gulung = gumpal(vec3(x * 3. + s, v * 4.2 - t * 0.9, t * 0.25), 5);
        let isi = halus(1., 0.1, x.abs() / lebar) * halus(-0.45, 0.75, gulung + 0.15);
        let a = isi * halus(0., 0.14, v) * halus(1., 0.45, v) * halus(1., 0.85, u.abs());
        let c = 0.72 + 0.28 * halus(-0.5, 0.7, gulung);
        [c, c, c, a * pekat]
    });
    let mut m = Material::unlit(warna)
        .map(gambar)
        .transparent()
        .double_sided();
    m.depth_write = false;
    tegak(vec2(tinggi * 0.75, tinggi), p, mata, m)
}
/// Permukaan air tenang di sekitar `p`, selebar `uk` meter. `ombak` 0,01 untuk kolam.
pub fn air(p: Vec3, uk: Vec2, t: f32, ombak: f32, warna: Rgb) -> Node {
    const PETAK: f32 = 1.6;
    let riak = Texture::from_height(192, 192, Vec2::splat(PETAK), |u, v| {
        (0..14)
            .map(|i| {
                let r = |k| acak(i, k, 47);
                let (kx, ky) = ((r(1) * 13.).floor() - 6., (r(2) * 13.).floor() - 6.);
                let k = f32::hypot(kx, ky).max(1.);
                // Riak pendek lebih pelan dan lebih rendah, seperti gelombang air.
                let laju = (9.81 * TAU * k / PETAK).sqrt();
                let sudut = TAU * (kx * u + ky * v) - laju * t * 0.5 + r(3) * TAU;
                sudut.sin() * ombak / (k * 1.8)
            })
            .sum()
    });
    let mut g = Geometry::plane(uk.x, uk.y).rotate_x(-PI / 2.);
    for (uv, q) in g.uvs.iter_mut().zip(&g.positions) {
        *uv = vec2(q.x, q.z) / PETAK;
    }
    let m = Material::standard(warna).roughness(0.06).normal_map(riak);
    Node::mesh(g, m).with_position(p).shadows(false, false)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn efek_sama_untuk_waktu_yang_sama_dan_berubah_menurut_waktu() {
        let titik = |t| match &bara(Vec3::ZERO, 1., t, 20).object {
            Object::Particles(p) => p.items.iter().map(|q| q.position).collect::<Vec<_>>(),
            _ => vec![],
        };
        assert_eq!(titik(0.4), titik(0.4));
        assert_ne!(titik(0.4), titik(0.5));
        assert!((0..600).all(|i| (0.6..1.4).contains(&kedip(i as f32 / 60., 3))));
    }

    #[test]
    fn bidang_api_menghadap_kamera() {
        let mata = vec3(3., 1., 3.);
        for n in api(Vec3::ZERO, 1., 0., 1, 6., mata) {
            let hadap = n.local_matrix().transform_vector3(Vec3::Z);
            assert!(hadap.dot((mata - n.position).with_y(0.).normalize()) > 0.99);
        }
    }
}
