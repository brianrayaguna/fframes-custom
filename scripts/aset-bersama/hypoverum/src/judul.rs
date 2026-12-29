//! Judul 3D: huruf muncul satu per satu, jatuh, lalu diam. Letaknya dalam satuan kanvas dan
//! kemiringannya mengikuti ruang adegan.
use crate::gerak::cepat;
use crate::panggung::Kanvas;
use fframes::three_d::*;
use fframes::{Svgr, svgr};
use std::collections::HashMap;
use std::sync::{Arc, Mutex, PoisonError};

pub const PUTIH: u32 = 0xffffff;
/// Untuk angka penentu.
pub const KUNING: u32 = 0xffd23f;
/// Untuk bahaya atau batas.
pub const MERAH: u32 = 0xff4a36;
/// Warna kontur, sama dengan tinta benda dekat.
const TINTA: u32 = 0x1a100b;
/// Tebal kontur sebagai bagian dari tinggi huruf.
const GARIS: f32 = 0.040;
const SPASI: f32 = 0.27;
const JARAK: f32 = 4.0;

/// Potongan satu baris: teks, warna, dan ukurannya terhadap baris itu.
pub type Potong<'a> = (&'a str, u32, f32);

/// Letak garis dasar baris pertama, tinggi huruf dalam satuan kanvas, dan kemiringan dalam derajat.
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Letak {
    pub x: f32,
    pub y: f32,
    pub besar: f32,
    pub yaw: f32,
    pub pitch: f32,
    pub roll: f32,
}
impl Letak {
    pub fn di(x: f32, y: f32, besar: f32) -> Self {
        Self {
            x,
            y,
            besar,
            yaw: 0.,
            pitch: 0.,
            roll: 0.,
        }
    }
    pub fn miring(self, yaw: f32, pitch: f32, roll: f32) -> Self {
        Self {
            yaw,
            pitch,
            roll,
            ..self
        }
    }
}

#[derive(Clone)]
struct Glif {
    isi: Arc<Geometry>,
    garis: Arc<Geometry>,
    maju: f32,
}

/// Satu fon. Huruf dibuat sekali, jadi simpan di struct video.
pub struct Judul {
    fon: Vec<u8>,
    glif: Mutex<HashMap<char, Option<Glif>>>,
    kanvas: Kanvas,
    perender: Renderer,
}
impl std::fmt::Debug for Judul {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.write_str("Judul")
    }
}
impl Judul {
    /// `fon` adalah isi berkas TTF atau OTF. `lebar` dan `tinggi` adalah ukuran file video.
    pub fn new(fon: &[u8], kanvas: Kanvas, lebar: usize, tinggi: usize) -> Self {
        Self {
            fon: fon.to_vec(),
            glif: Mutex::default(),
            kanvas,
            perender: Renderer::new(lebar as u32, tinggi as u32).tone_mapping(ToneMapping::Linear),
        }
    }

    /// `None` untuk spasi dan huruf yang tidak ada di fon.
    fn glif(&self, c: char) -> Option<Glif> {
        self.glif
            .lock()
            .unwrap_or_else(PoisonError::into_inner)
            .entry(c)
            .or_insert_with(|| {
                if c.is_whitespace() {
                    return None;
                }
                let g = Geometry::text_glyphs(&self.fon, &c.to_string(), 1., 0.16, 0.014)
                    .ok()?
                    .into_iter()
                    .next()?;
                let mut garis = g.geometry.clone();
                for (p, n) in garis.positions.iter_mut().zip(&g.geometry.normals) {
                    *p += *n * GARIS;
                }
                garis.update_bounds();
                Some(Glif {
                    isi: Arc::new(g.geometry),
                    garis: Arc::new(garis),
                    maju: g.advance,
                })
            })
            .clone()
    }

    /// Lebar satu baris, dalam tinggi huruf.
    pub fn lebar(&self, baris: &[Potong]) -> f32 {
        baris
            .iter()
            .map(|(w, _, k)| {
                k * w
                    .chars()
                    .map(|c| self.glif(c).map_or(SPASI, |g| g.maju))
                    .sum::<f32>()
            })
            .sum()
    }

    fn kamera() -> Camera {
        Camera::perspective(30.)
            .at(0., 0., JARAK)
            .look_at(Vec3::ZERO)
    }

    /// Baris rata tengah di `l`, `t` detik sejak huruf pertama muncul.
    pub fn gambar<'a>(&self, baris: &[&[Potong]], l: Letak, t: f32) -> Svgr<'a> {
        if t < 0. {
            return Svgr::empty();
        }
        let v = self.kanvas;
        let px = 2. * JARAK * 15_f32.to_radians().tan() / v.tinggi;
        let mut s = Scene::new().background(Background::Transparent);
        s.add(Node::light(Light::ambient(Rgb::WHITE, 1.0)));
        s.add(Node::light(Light::sun(Rgb::WHITE, 2.7, vec3(3., 4., 7.))));
        let q = Quat::from_rotation_z(l.roll.to_radians())
            * Quat::from_rotation_y(l.yaw.to_radians())
            * Quat::from_rotation_x(l.pitch.to_radians());
        let induk = s.add(
            Node::group()
                .with_position(vec3(
                    (l.x - v.lebar / 2.) * px,
                    (v.tinggi / 2. - l.y) * px,
                    0.,
                ))
                .with_rotation(q)
                .scaled(l.besar * px),
        );
        let (mut urut, mut y) = (0_u16, 0.);
        for (n, b) in baris.iter().enumerate() {
            if n > 0 {
                y -= b.iter().fold(0., |m: f32, p| m.max(p.2)) * 0.95;
            }
            let mut x = -self.lebar(b) * 0.5;
            for (teks, warna, k) in b.iter() {
                for ch in teks.chars() {
                    let Some(h) = self.glif(ch) else {
                        x += SPASI * k;
                        continue;
                    };
                    let maju = h.maju * k;
                    let u = ((t - f32::from(urut) / 30.) / 0.26).clamp(0., 1.);
                    urut += 1;
                    if u > 0. {
                        // Membesar melewati ukurannya sekitar sepersepuluh, lalu kembali.
                        let w = u - 1.;
                        let m = (1. + 2.7 * w.powi(3) + 1.7 * w * w).max(0.02);
                        let sisa = 1. - cepat(u, 0., 1.);
                        let id = s.add_to(
                            induk,
                            Node::mesh(h.isi, Material::standard(*warna).roughness(0.9))
                                .with_position(vec3(x + maju * 0.5 * (1. - m), y + 0.35 * sisa, 0.))
                                .with_rotation(Quat::from_rotation_z(-0.5 * sisa))
                                .scaled(k * m)
                                .shadows(false, false),
                        );
                        s.add_to(
                            id,
                            Node::mesh(h.garis, Material::unlit(TINTA).side(Side::Back))
                                .shadows(false, false),
                        );
                    }
                    x += maju;
                }
            }
        }
        let g = self.perender.render(&s, &Self::kamera());
        svgr!(<image href={g.href()} x="0" y="0" width={v.lebar} height={v.tinggi} />)
    }
}

#[cfg(test)]
mod uji {
    use super::*;

    #[test]
    fn satuan_kanvas_sesuai_dengan_kamera() {
        // Rumus letak di `gambar` harus membalik proyeksi kamera judul.
        for v in [Kanvas::TEGAK, Kanvas::DATAR] {
            let px = 2. * JARAK * 15_f32.to_radians().tan() / v.tinggi;
            let p = vec3((300. - v.lebar / 2.) * px, (v.tinggi / 2. - 400.) * px, 0.);
            let q = Judul::kamera().project(p, v.lebar, v.tinggi).unwrap();
            assert!(
                (q.x - 300.).abs() < 0.5 && (q.y - 400.).abs() < 0.5,
                "{q:?}"
            );
        }
    }
}
