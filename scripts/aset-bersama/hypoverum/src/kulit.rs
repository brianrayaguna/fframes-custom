//! Smooth skinned surfaces from simple solids.
//!
//! A part of the body or of the clothes is a list of solids, each tied to one bone. They melt
//! into one surface without seams, and every vertex follows the bones of the solids near it.
use fframes::three_d::*;
use std::collections::HashMap;

#[derive(Debug, Clone, Copy)]
pub enum Padat {
    /// Radii `ra` at `a` and `rb` at `b`, round ends.
    Kapsul(Vec3, Vec3, f32, f32),
    /// The same with flat ends: a sleeve, a trouser leg.
    Tabung(Vec3, Vec3, f32, f32),
    /// Centre, half sizes and turn.
    Elips(Vec3, Vec3, Quat),
}
impl Padat {
    pub fn jarak(self, p: Vec3) -> f32 {
        match self {
            Padat::Kapsul(a, b, ra, rb) => {
                let ab = b - a;
                let t = ((p - a).dot(ab) / ab.length_squared().max(1e-9)).clamp(0., 1.);
                (p - a - ab * t).length() - (ra + (rb - ra) * t)
            }
            Padat::Tabung(a, b, ra, rb) => {
                let ab = b - a;
                let l = ab.length().max(1e-5);
                let y = (p - a).dot(ab) / l;
                let r = (p - a - ab * (y / l)).length();
                let t = (y / l).clamp(0., 1.);
                let bulat = 0.010;
                let dx = r - (ra + (rb - ra) * t) + bulat;
                let dy = (y - l * 0.5).abs() - l * 0.5 + bulat;
                vec2(dx.max(0.), dy.max(0.)).length() + dx.max(dy).min(0.) - bulat
            }
            Padat::Elips(c, r, q) => {
                let p = q.inverse() * (p - c);
                let k0 = (p / r).length();
                let k1 = (p / (r * r)).length();
                if k1 < 1e-6 {
                    -r.min_element()
                } else {
                    k0 * (k0 - 1.) / k1
                }
            }
        }
    }
    fn batas(self) -> Aabb {
        let (a, b, r) = match self {
            Padat::Kapsul(a, b, ra, rb) | Padat::Tabung(a, b, ra, rb) => (a, b, ra.max(rb)),
            Padat::Elips(c, r, _) => (c, c, r.max_element()),
        };
        Aabb {
            min: a.min(b) - r,
            max: a.max(b) + r,
        }
    }
}
fn lebur(a: f32, b: f32, k: f32) -> f32 {
    let h = (k - (a - b).abs()).max(0.) / k;
    a.min(b) - h * h * k * 0.25
}

/// Solids that melt together over `lebur` meters, cut below `bawah`.
#[derive(Debug, Clone)]
pub struct Bagian {
    pub padat: Vec<(Padat, usize)>,
    pub lebur: f32,
    /// Lower end of a shirt or a coat, with the height of the wave of its folds.
    pub kelim: Option<(f32, f32)>,
    /// Thickness added on every side.
    pub tebal: f32,
    /// Reach of a bone beyond its solid: small keeps fingers apart, large bends softly.
    pub lunak: f32,
    /// Distance between the vertices.
    pub petak: f32,
}
impl Bagian {
    pub fn new(padat: Vec<(Padat, usize)>, lebur: f32) -> Self {
        Self {
            padat,
            lebur,
            kelim: None,
            tebal: 0.,
            lunak: 0.016,
            petak: 0.0085,
        }
    }
    pub fn jarak(&self, p: Vec3) -> f32 {
        let mut d = 1e3;
        for (q, _) in &self.padat {
            d = lebur(d, q.jarak(p), self.lebur);
        }
        d -= self.tebal;
        if let Some((y, lipat)) = self.kelim {
            // Folds run down from the waist and grow towards the hem.
            let a = p.x.atan2(p.z);
            let turun = ((y + 0.20 - p.y) / 0.20).clamp(0., 1.);
            d += lipat * turun * ((a * 7.).sin() * 0.6 + (a * 11. + 1.3).sin() * 0.4);
            let b = y - p.y;
            let k = 0.014;
            d = -lebur(-d, -b, k);
        }
        d
    }
    fn normal(&self, p: Vec3) -> Vec3 {
        let e = 0.002;
        let f = |v: Vec3| self.jarak(p + v) - self.jarak(p - v);
        vec3(f(Vec3::X * e), f(Vec3::Y * e), f(Vec3::Z * e)).normalize_or(Vec3::Y)
    }
    /// Point of the surface in front (`depan`) or at the back of `x`, `y`.
    pub fn permukaan(&self, x: f32, y: f32, depan: bool) -> Option<(Vec3, Vec3)> {
        let s = if depan { 1. } else { -1. };
        let mut p = vec3(x, y, s * 0.5);
        for _ in 0..80 {
            let d = self.jarak(p);
            if d < 0.0004 {
                return Some((p, self.normal(p)));
            }
            p.z -= s * d * 0.8;
            if p.z * s < -0.5 {
                break;
            }
        }
        None
    }
    fn bobot(&self, p: Vec3) -> ([u16; 4], [f32; 4]) {
        let mut w: HashMap<usize, f32> = HashMap::new();
        for (q, j) in &self.padat {
            let v = (-q.jarak(p).max(-2. * self.lunak) / self.lunak).exp();
            let e = w.entry(*j).or_default();
            *e = e.max(v);
        }
        let mut w: Vec<_> = w.into_iter().collect();
        w.sort_by(|a, b| b.1.total_cmp(&a.1).then(a.0.cmp(&b.0)));
        w.truncate(4);
        let jumlah: f32 = w.iter().map(|w| w.1).sum::<f32>().max(1e-30);
        let (mut j, mut b) = ([0; 4], [0.; 4]);
        for (i, (n, v)) in w.into_iter().enumerate() {
            j[i] = n as u16;
            b[i] = v / jumlah;
        }
        if b[0] == 0. {
            b[0] = 1.;
        }
        (j, b)
    }
    fn bidang(&self) -> (Vec3, Vec3) {
        let b = self
            .padat
            .iter()
            .fold(Aabb::EMPTY, |a, (q, _)| a.union(q.batas()));
        let tepi = self.tebal + self.lebur + self.petak * 2.;
        (b.min - tepi, b.max + tepi)
    }
    /// Triangles of the surface (surface nets), with texture coordinates for [`pola`].
    /// The front half and the back half lie side by side in the texture.
    pub fn jaring(&self) -> Geometry {
        let h = self.petak;
        let (min, max) = self.bidang();
        let n = ((max - min) / h).ceil();
        let (nx, ny, nz) = (n.x as usize + 1, n.y as usize + 1, n.z as usize + 1);
        let id = |x: usize, y: usize, z: usize| x + nx * (y + ny * z);
        let mut f = vec![0.; nx * ny * nz];
        for z in 0..nz {
            for y in 0..ny {
                for x in 0..nx {
                    f[id(x, y, z)] = self.jarak(min + vec3(x as f32, y as f32, z as f32) * h);
                }
            }
        }
        let mut titik = vec![];
        let mut no = vec![u32::MAX; f.len()];
        for z in 0..nz - 1 {
            for y in 0..ny - 1 {
                for x in 0..nx - 1 {
                    let c: [f32; 8] =
                        std::array::from_fn(|i| f[id(x + (i & 1), y + (i >> 1 & 1), z + (i >> 2))]);
                    let dalam = c.iter().filter(|v| **v < 0.).count();
                    if dalam == 0 || dalam == 8 {
                        continue;
                    }
                    let (mut p, mut k) = (Vec3::ZERO, 0.);
                    for i in 0..8 {
                        for s in 0..3 {
                            let j = i | 1 << s;
                            if j != i && (c[i] < 0.) != (c[j] < 0.) {
                                let sudut = |i: usize| {
                                    vec3((i & 1) as f32, (i >> 1 & 1) as f32, (i >> 2) as f32)
                                };
                                p += sudut(i).lerp(sudut(j), c[i] / (c[i] - c[j]));
                                k += 1.;
                            }
                        }
                    }
                    let mut p = min + (vec3(x as f32, y as f32, z as f32) + p / k) * h;
                    for _ in 0..2 {
                        p -= self.normal(p) * self.jarak(p).clamp(-h, h);
                    }
                    no[id(x, y, z)] = titik.len() as u32;
                    titik.push(p);
                }
            }
        }
        let mut segi: Vec<[u32; 3]> = vec![];
        for z in 1..nz - 1 {
            for y in 1..ny - 1 {
                for x in 1..nx - 1 {
                    let a = f[id(x, y, z)] < 0.;
                    let mut sisi = |lain: usize, q: [usize; 4]| {
                        if a == (f[lain] < 0.) {
                            return;
                        }
                        let q = q.map(|q| no[q]);
                        if q.contains(&u32::MAX) {
                            return;
                        }
                        let q = if a { q } else { [q[3], q[2], q[1], q[0]] };
                        segi.push([q[0], q[1], q[2]]);
                        segi.push([q[0], q[2], q[3]]);
                    };
                    sisi(
                        id(x + 1, y, z),
                        [
                            id(x, y - 1, z - 1),
                            id(x, y, z - 1),
                            id(x, y, z),
                            id(x, y - 1, z),
                        ],
                    );
                    sisi(
                        id(x, y + 1, z),
                        [
                            id(x - 1, y, z - 1),
                            id(x - 1, y, z),
                            id(x, y, z),
                            id(x, y, z - 1),
                        ],
                    );
                    sisi(
                        id(x, y, z + 1),
                        [
                            id(x - 1, y - 1, z),
                            id(x, y - 1, z),
                            id(x, y, z),
                            id(x - 1, y, z),
                        ],
                    );
                }
            }
        }
        // Vertices on the border between front and back are doubled.
        let l = max - min;
        let mut peta: HashMap<(u32, bool), u32> = HashMap::new();
        let (mut p2, mut n2, mut uv, mut js, mut ws, mut ix) =
            (vec![], vec![], vec![], vec![], vec![], vec![]);
        for s in segi {
            let depan = s.iter().map(|i| titik[*i as usize].z).sum::<f32>() >= 0.;
            for i in s {
                let k = *peta.entry((i, depan)).or_insert_with(|| {
                    let p = titik[i as usize];
                    let (j, w) = self.bobot(p);
                    p2.push(p);
                    n2.push(self.normal(p));
                    let u = (p.x - min.x) / l.x * 0.5;
                    uv.push(vec2(if depan { u } else { u + 0.5 }, (max.y - p.y) / l.y));
                    js.push(j);
                    ws.push(w);
                    p2.len() as u32 - 1
                });
                ix.push(k);
            }
        }
        let mut g = Geometry::new(p2, n2, uv, ix);
        g.skin = Some(SkinWeights {
            joints: js,
            weights: ws,
        });
        g
    }
    /// Texture for [`Self::jaring`]: `warna(x, y, depan)` is asked four times per pixel.
    pub fn pola(&self, warna: impl Fn(f32, f32, bool) -> u32) -> Texture {
        let (min, max) = self.bidang();
        let l = max - min;
        let (w, h) = (2048_u32, 1024_u32);
        let mut px = Vec::with_capacity((w * h * 4) as usize);
        for y in 0..h {
            for x in 0..w {
                let mut c = [0_u32; 3];
                for (a, b) in [(0.25, 0.25), (0.75, 0.25), (0.25, 0.75), (0.75, 0.75)] {
                    let u = (x as f32 + a) / w as f32 * 2.;
                    let v = (y as f32 + b) / h as f32;
                    let depan = u < 1.;
                    let q = warna(min.x + u.fract() * l.x, min.y + l.y * (1. - v), depan);
                    for (i, c) in c.iter_mut().enumerate() {
                        *c += q >> (16 - 8 * i) & 255;
                    }
                }
                px.extend(c.map(|c| (c / 4) as u8));
                px.push(255);
            }
        }
        Texture::from_rgba8(w, h, &px, true)
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn permukaan_tertutup() {
        let b = Bagian::new(
            vec![
                (
                    Padat::Kapsul(vec3(0., 0., 0.), vec3(0.1, -0.08, 0.), 0.04, 0.03),
                    0,
                ),
                (
                    Padat::Kapsul(vec3(0.1, -0.08, 0.), vec3(0.2, -0.16, 0.), 0.03, 0.02),
                    1,
                ),
            ],
            0.013,
        );
        let g = b.jaring();
        // Every edge is used once in each direction by the vertices at the same place.
        let k = |i: u32| g.positions[i as usize].to_array().map(f32::to_bits);
        let mut sisi: HashMap<_, i32> = HashMap::new();
        let mut terbalik = 0;
        for t in g.indices.chunks(3) {
            let [a, b, c] = [t[0], t[1], t[2]].map(|i| g.positions[i as usize]);
            let n = (b - a).cross(c - a);
            if n.length() > 1e-9 && n.dot(g.normals[t[0] as usize]) < 0. {
                terbalik += 1;
            }
            for (a, b) in [(0, 1), (1, 2), (2, 0)] {
                *sisi.entry((k(t[a]), k(t[b]))).or_default() += 1;
                *sisi.entry((k(t[b]), k(t[a]))).or_default() -= 1;
            }
        }
        let lubang = sisi.values().filter(|v| **v != 0).count();
        assert_eq!(lubang, 0);
        assert!(terbalik * 500 < g.indices.len(), "{terbalik}");
        let mut bobot: HashMap<_, _> = HashMap::new();
        let s = g.skin.as_ref().expect("skin");
        for i in 0..g.positions.len() {
            let v = (s.joints[i], s.weights[i].map(f32::to_bits));
            assert_eq!(*bobot.entry(k(i as u32)).or_insert(v), v);
        }
    }
}
