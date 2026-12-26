//! Medan dari data elevasi, dan pita rute atau sungai di atasnya.
use crate::bentuk::grid;
use fframes::three_d::*;

/// Medan elevasi di kisi `w` x `h`, koordinat u,v 0..1 dengan v = 0 di utara.
pub struct Medan {
    pub z: Vec<f32>,
    pub w: usize,
    pub h: usize,
    pub sx: f32,
    pub sz: f32,
    pub k: f32,
    pub dasar: f32,
}
impl Medan {
    pub fn tinggi(&self, u: f32, v: f32) -> f32 {
        let (x, y) = (
            (u * self.w as f32 - 0.5).clamp(0., self.w as f32 - 1.001),
            (v * self.h as f32 - 0.5).clamp(0., self.h as f32 - 1.001),
        );
        let (i, j) = (x as usize, y as usize);
        let (a, b) = (x.fract(), y.fract());
        let g = |i: usize, j: usize| self.z[j * self.w + i];
        let t = (g(i, j) * (1. - a) + g(i + 1, j) * a) * (1. - b)
            + (g(i, j + 1) * (1. - a) + g(i + 1, j + 1) * a) * b;
        (t * self.k).max(self.dasar)
    }
    pub fn dunia(&self, p: Vec2, naik: f32) -> Vec3 {
        vec3(
            (p.x - 0.5) * self.sx,
            self.tinggi(p.x, p.y) + naik,
            (p.y - 0.5) * self.sz,
        )
    }
    pub fn di(&self, x: f32, z: f32) -> f32 {
        self.tinggi(x / self.sx + 0.5, z / self.sz + 0.5)
    }
    pub fn jala(&self, nu: usize, nv: usize) -> Geometry {
        grid(nu, nv, |u, v| (self.dunia(vec2(u, v), 0.), vec2(u, v)))
    }
}
/// Pita datar mengikuti titik, lebar per titik.
pub fn pita(p: &[Vec3], lebar: impl Fn(usize) -> f32) -> Geometry {
    let n = p.len();
    let (mut pos, mut nor, mut uv, mut idx) = (vec![], vec![], vec![], vec![]);
    for i in 0..n {
        let d = (p[(i + 1).min(n - 1)] - p[i.saturating_sub(1)]).normalize_or(Vec3::X);
        let s = d.cross(Vec3::Y).normalize_or(Vec3::Z) * lebar(i) * 0.5;
        for (q, t) in [(p[i] - s, 0.), (p[i] + s, 1.)] {
            pos.push(q);
            nor.push(Vec3::Y);
            uv.push(vec2(t, i as f32));
        }
        if i + 1 < n {
            let a = (i * 2) as u32;
            idx.extend([a, a + 1, a + 2, a + 1, a + 3, a + 2]);
        }
    }
    Geometry::new(pos, nor, uv, idx)
}
/// Pita yang menempel pada medan: tiap tepi naik `naik` di atas titik tertinggi sekitarnya.
pub fn pita_medan(m: &Medan, l: &[Vec2], naik: f32, lebar: impl Fn(usize) -> f32) -> Geometry {
    let p: Vec<Vec3> = l.iter().map(|q| m.dunia(*q, 0.)).collect();
    let n = p.len();
    let (mut pos, mut nor, mut uv, mut idx) = (vec![], vec![], vec![], vec![]);
    for i in 0..n {
        let d = p[(i + 1).min(n - 1)] - p[i.saturating_sub(1)];
        let s = vec3(-d.z, 0., d.x).normalize_or(Vec3::Z);
        let w = lebar(i) * 0.5;
        for k in 0..5 {
            let t = k as f32 / 2. - 1.;
            let q = p[i] + s * w * t;
            let y = [-0.35f32, 0., 0.35]
                .iter()
                .map(|e| m.di(q.x + s.x * w * e, q.z + s.z * w * e))
                .fold(0f32, f32::max);
            pos.push(vec3(q.x, y + naik * (1. - 0.6 * t * t), q.z));
            nor.push((Vec3::Y + s * t * 0.5).normalize());
            uv.push(vec2(k as f32 / 4., i as f32));
            if k < 4 && i + 1 < n {
                let a = (i * 5 + k) as u32;
                idx.extend([a, a + 1, a + 5, a + 1, a + 6, a + 5]);
            }
        }
    }
    Geometry::new(pos, nor, uv, idx)
}
