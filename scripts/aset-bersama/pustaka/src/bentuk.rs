//! Bentuk dasar, derau, dan warna titik.
use fframes::three_d::*;
use std::{
    f32::consts::{PI, TAU},
    sync::Arc,
};

/// Potongan model: bentuk dan bahannya.
pub type Part = (Geometry, Material);

/// Bilangan acak tetap 0..1 dari dua nomor.
pub fn hash(i: usize, k: usize) -> f32 {
    ((i * 127 + k * 311 + 17) as f32 * 0.618_034 + ((i * i * 7 + k * 13) as f32).sin().abs())
        .fract()
}

pub fn cell(x: i32, y: i32, z: i32) -> f32 {
    let mut n = (x.wrapping_mul(374_761_393)
        ^ y.wrapping_mul(668_265_263)
        ^ z.wrapping_mul(1_274_126_177)) as u32;
    n = (n ^ (n >> 13)).wrapping_mul(1_274_126_177);
    ((n ^ (n >> 16)) & 0xffff) as f32 / 65535.
}

/// Derau nilai halus, 0..1.
pub fn noise(p: Vec3) -> f32 {
    let f = p.floor();
    let t = p - f;
    let t = t * t * (Vec3::splat(3.) - 2. * t);
    let (x, y, z) = (f.x as i32, f.y as i32, f.z as i32);
    let mix = |a: f32, b: f32, t: f32| a + (b - a) * t;
    let row = |y, z| mix(cell(x, y, z), cell(x + 1, y, z), t.x);
    mix(
        mix(row(y, z), row(y + 1, z), t.y),
        mix(row(y, z + 1), row(y + 1, z + 1), t.y),
        t.z,
    )
}

pub fn fbm(p: Vec3) -> f32 {
    0.55 * noise(p)
        + 0.3 * noise(p * 2.1 + Vec3::splat(5.))
        + 0.15 * noise(p * 4.3 + Vec3::splat(9.))
}

pub fn shade(c: [f32; 3], k: f32) -> [u8; 4] {
    let b = |v: f32| (v * k).clamp(0., 255.) as u8;
    [b(c[0]), b(c[1]), b(c[2]), 255]
}

/// Tumpukan penampang persegi bersudut bulat. Profil: (setengah lebar, tinggi, terang).
/// U berjalan 0..1 di tiap sisi, V mengikuti tinggi dibagi `vh`.
pub fn loft(profile: &[(f32, f32, f32)], depth: f32, vh: f32) -> Geometry {
    const N: usize = 96;
    let n = profile.len();
    let (mut p, mut uv, mut col, mut idx) = (vec![], vec![], vec![], vec![]);
    for i in 0..=N {
        let a = i as f32 / N as f32 * TAU + PI / 4.;
        let (s, c) = a.sin_cos();
        let r = (s.abs().powi(14) + c.abs().powi(14)).powf(-1. / 14.);
        let q = (i as f32 / N as f32) * 4.;
        let local = (q.fract() - 0.5) * PI / 2.;
        let u = if i % (N / 4) == 0 {
            q
        } else {
            q.floor() + (local.tan() + 1.) / 2.
        };
        for &(w, y, k) in profile {
            p.push(vec3(s * r * w, y, c * r * w * depth));
            uv.push(vec2(u, 1. - y / vh));
            col.push(Vec4::new(k, k, k, 1.));
        }
    }
    for i in 0..N {
        for j in 0..n - 1 {
            let a = (i * n + j) as u32;
            let m = n as u32;
            idx.extend([a, a + m, a + 1, a + m + 1, a + 1, a + m]);
        }
    }
    let mut g = Geometry::new(p, vec![], uv, idx);
    g.colors = col;
    g.smooth(32.)
}

/// Petak batu lurus untuk bidang datar, bukan mengipas dari pusat.
pub fn planar(mut g: Geometry) -> Geometry {
    g.uvs = g
        .positions
        .iter()
        .map(|p| vec2(p.x * 0.55 + 0.5, p.z * 0.55 + 0.5))
        .collect();
    g
}

/// Permukaan parametrik `nu` x `nv`. `at` memberi posisi dan UV.
pub fn grid(nu: usize, nv: usize, at: impl Fn(f32, f32) -> (Vec3, Vec2)) -> Geometry {
    let (mut p, mut uv, mut idx) = (vec![], vec![], vec![]);
    for j in 0..=nv {
        for i in 0..=nu {
            let (a, b) = at(i as f32 / nu as f32, j as f32 / nv as f32);
            p.push(a);
            uv.push(b);
        }
    }
    let w = nu as u32 + 1;
    for j in 0..nv as u32 {
        for i in 0..nu as u32 {
            let a = j * w + i;
            idx.extend([a, a + w, a + 1, a + 1, a + w, a + w + 1]);
        }
    }
    let mut g = Geometry::new(p, vec![], uv, idx);
    g.compute_vertex_normals();
    g
}

pub fn tint(mut g: Geometry, f: impl Fn(Vec3) -> Rgb) -> Geometry {
    g.colors = g.positions.iter().map(|p| f(*p).0.extend(1.)).collect();
    g
}

/// Arah satuan dari bujur dan lintang (derajat). Kamera `orbit` memakai sudut yang sama.
pub fn dir(lon: f32, lat: f32) -> Vec3 {
    let (a, b) = (lon.to_radians(), lat.to_radians());
    vec3(b.cos() * a.sin(), b.sin(), b.cos() * a.cos())
}

/// Bidang potong setengah lingkaran pada bujur tertentu.
pub fn cut_face(lon: f32, r: f32) -> Geometry {
    grid(24, 72, |u, v| {
        (
            dir(lon, 90. - 180. * v) * (u * r * 0.9995),
            vec2(u.clamp(0.002, 0.998), (1. - v).clamp(0.002, 0.998)),
        )
    })
}

/// Garis lintang dan bujur sebagai tabung tipis.
pub fn wire(r: f32, step: usize, thick: f32) -> Geometry {
    let mut parts = vec![];
    for lat in (-75..=75).step_by(step) {
        let path: Vec<Vec3> = (0..=120)
            .map(|i| dir(i as f32 * 3., lat as f32) * r)
            .collect();
        parts.push(Geometry::tube(&path, thick, 5));
    }
    for lon in (0..360).step_by(step) {
        let path: Vec<Vec3> = (0..=58)
            .map(|i| dir(lon as f32, -87. + i as f32 * 3.) * r)
            .collect();
        parts.push(Geometry::tube(&path, thick, 5));
    }
    Geometry::merge(parts)
}

/// Panah dari titik asal ke bawah (-Y), panjang 1.
pub fn arrow(thick: f32) -> Geometry {
    Geometry::merge([
        Geometry::cylinder(thick, thick, 0.68, 14).translate(0., -0.34, 0.),
        Geometry::cone(thick * 2.6, 0.34, 18)
            .rotate_x(PI)
            .translate(0., -0.83, 0.),
    ])
}

/// Gumpalan tak beraturan dengan UV bola; normalnya dihitung dari bentuk, jadi tidak bersegi.
pub fn lump(seed: f32, rough: f32) -> Geometry {
    let at = |d: Vec3| {
        let q = d * 2.3 + Vec3::splat(seed);
        let n =
            (q.x * 1.7 + q.y).sin() * (q.y * 1.3 - q.z).cos() + 0.5 * (q.z * 3.1 + q.x * 2.).sin();
        let fine = noise(d * 4.2 + Vec3::splat(seed + 40.)) - 0.5;
        let grain = noise(d * 10. + Vec3::splat(seed + 70.)) - 0.5;
        d * (1. + rough * (n + 0.75 * fine + 0.22 * grain))
    };
    let mut g = Geometry::sphere(1., 128, 80);
    for i in 0..g.positions.len() {
        let d = g.positions[i].normalize();
        let a = d.any_orthonormal_vector();
        let b = d.cross(a);
        let e = 0.012;
        let n = ((at((d + a * e).normalize()) - at((d - a * e).normalize()))
            .cross(at((d + b * e).normalize()) - at((d - b * e).normalize())))
        .normalize();
        g.positions[i] = at(d);
        g.normals[i] = if n.dot(d) < 0. { -n } else { n };
    }
    g
}

pub fn tex(w: u32, h: u32, f: impl Fn(f32, f32) -> [u8; 3]) -> Arc<Texture> {
    Arc::new(Texture::from_fn_data(w, h, true, |u, v| {
        let c = f(u, v);
        [c[0], c[1], c[2], 255]
    }))
}

pub fn paint(c: u32) -> Material {
    Material::standard(c).roughness(0.42).env_intensity(0.7)
}

/// Kulit bola. `b`: barat, selatan, timur, utara. `height` memberi tinggi dari bujur dan lintang.
pub fn shell(
    r: f32,
    b: [f32; 4],
    n: (usize, usize),
    global_uv: bool,
    height: impl Fn(f32, f32) -> f32,
) -> Geometry {
    grid(n.0, n.1, |u, v| {
        let (lon, lat) = (b[0] + (b[2] - b[0]) * u, b[3] + (b[1] - b[3]) * v);
        let uv = if global_uv {
            vec2((lon + 180.) / 360., (90. - lat) / 180.)
        } else {
            vec2(u, v)
        };
        (dir(lon, lat) * (r + height(lon, lat)), uv)
    })
}

/// Kain bendera berkibar, pojok kiri atas di titik asal, lebar 1 tinggi 0.7.
pub fn kain(t: f32, seed: f32) -> Geometry {
    grid(18, 10, |u, v| {
        let w = (u * 7. - t * 6. + seed + v * 1.2).sin() * 0.07 * u
            + (u * 13. - t * 9.5).sin() * 0.022 * u;
        (
            vec3(u - 0.03 * u * u, -v * 0.7 - u * u * 0.05, w),
            vec2(u, v),
        )
    })
}
