//! Solid titles inside the scene: letters appear one per frame, drop and settle. They are
//! placed by pixel on the picture and turned into the room.
//!
//! Call [`Judul::tulis`] in every frame with the camera that renders it.
use crate::gerak::lenting;
use crate::kamera::Kanvas;
use fframes::three_d::*;
use std::collections::HashMap;
use std::sync::{Arc, Mutex, PoisonError};

pub const PUTIH: u32 = 0xffffff;
/// For the number that carries the point.
pub const KUNING: u32 = 0xffd21e;
/// For danger or a limit.
pub const MERAH: u32 = 0xff4a36;
const TINTA: u32 = 0x140d10;
/// Outline, as a part of the em.
const GARIS: f32 = 0.026;
const SPASI: f32 = 0.27;

/// A piece of a line: text, color, and its size relative to the line.
pub type Potong<'a> = (&'a str, u32, f32);

/// Place on the picture in pixels, distance from the camera in meters, tilt in degrees.
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Letak {
    pub x: f32,
    /// Baseline of the first line.
    pub y: f32,
    /// Measured along the view. With depth of field, the distance of the
    /// focus is used instead.
    pub jarak: f32,
    /// Height of the em in pixels.
    pub besar: f32,
    pub yaw: f32,
    pub pitch: f32,
    pub roll: f32,
    /// Own light: high at night, low in a bright place.
    pub nyala: f32,
}
impl Letak {
    pub fn di(x: f32, y: f32, jarak: f32, besar: f32) -> Self {
        Self {
            x,
            y,
            jarak,
            besar,
            yaw: 0.,
            pitch: 0.,
            roll: 0.,
            nyala: 0.62,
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
    /// For a bright place, where a glowing title would lose its edges.
    pub fn siang(self) -> Self {
        Self {
            nyala: 0.10,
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
/// One font. Letters are built once and kept; hold it in the video.
pub struct Judul {
    fon: Vec<u8>,
    glif: Mutex<HashMap<char, Option<Glif>>>,
    kanvas: Kanvas,
}
impl std::fmt::Debug for Judul {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.write_str("Judul")
    }
}
impl Judul {
    /// `fon` is the content of a TTF or OTF file.
    pub fn new(fon: &[u8]) -> Self {
        Self {
            fon: fon.to_vec(),
            glif: Mutex::default(),
            kanvas: Kanvas::TEGAK,
        }
    }
    /// Picture that the pixels of [`Letak`] refer to; 9:16 without this call.
    pub fn kanvas(self, kanvas: Kanvas) -> Self {
        Self { kanvas, ..self }
    }
    /// `None` for a space and for a letter that the font does not have.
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
    /// Width of a line in ems.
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
    /// Writes centred lines at `l`, `t` seconds after the first letter appears.
    pub fn tulis(&self, s: &mut Scene, c: &Camera, baris: &[&[Potong]], l: Letak, t: f32) {
        if t < 0. {
            return;
        }
        // In focus, so that the letters stay sharp in front of a blurred place.
        let jarak = c.focus.map_or(l.jarak, |f| f.distance);
        let tinggi = c
            .ortho_height
            .unwrap_or_else(|| 2. * jarak * (c.fov.to_radians() * 0.5).tan());
        let px = tinggi / self.kanvas.tinggi;
        let (kanan, atas, depan) = (c.right(), c.up_vector(), c.forward());
        let pusat = c.position
            + depan * jarak
            + kanan * ((l.x - self.kanvas.lebar / 2.) * px)
            + atas * ((self.kanvas.tinggi / 2. - l.y) * px);
        let q = Quat::from_mat3(&Mat3::from_cols(kanan, atas, -depan))
            * Quat::from_rotation_z(l.roll.to_radians())
            * Quat::from_rotation_y(l.yaw.to_radians())
            * Quat::from_rotation_x(l.pitch.to_radians());
        let g = s.add(
            Node::group()
                .with_position(pusat)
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
                        let m = lenting(u).max(0.02);
                        let id = s.add_to(
                            g,
                            Node::mesh(
                                h.isi,
                                Material::standard(*warna)
                                    .roughness(0.45)
                                    .emissive(*warna, l.nyala)
                                    .no_fog(),
                            )
                            .with_position(vec3(
                                x + maju * 0.5 * (1. - m),
                                y + 0.35 * (1. - u).powi(2),
                                0.,
                            ))
                            .with_rotation(Quat::from_rotation_z(-0.5 * (1. - u).powi(2)))
                            .scaled(k * m)
                            .shadows(false, false),
                        );
                        s.add_to(
                            id,
                            Node::mesh(h.garis, Material::unlit(TINTA).side(Side::Back).no_fog())
                                .shadows(false, false),
                        );
                    }
                    x += maju;
                }
            }
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::kamera::Kamera;

    #[test]
    fn judul_berada_di_piksel_yang_diminta() {
        for (kabur, v) in [
            (0., Kanvas::TEGAK),
            (4., Kanvas::TEGAK),
            (4., Kanvas::DATAR),
        ] {
            let j = Judul::new(&[]).kanvas(v);
            let mut k = Kamera::BADAN.arah(25., 12.);
            k.kabur = kabur;
            let (mut s, c) = (Scene::new(), k.kamera());
            j.tulis(&mut s, &c, &[], Letak::di(300., 400., 2., 150.), 1.);
            let (_, n) = s.nodes().next().unwrap();
            let p = c.project(n.position, v.lebar, v.tinggi).unwrap();
            assert!(
                (p.x - 300.).abs() < 0.5 && (p.y - 400.).abs() < 0.5,
                "{p:?}"
            );
        }
    }
}
