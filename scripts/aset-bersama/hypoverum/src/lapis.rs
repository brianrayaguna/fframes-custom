//! Illustrated cutouts in the same perspective scene as solid props.
//! Build the textured meshes once, then place copies around their local pivots.

use std::sync::Arc;

use fframes::three_d::*;

use crate::gerak::halus;

/// A sprite with a pivot measured from the top left, in fractions of its image.
#[derive(Debug, Clone)]
pub struct Lapisan {
    node: Node,
    pub lebar: f32,
    pub tinggi: f32,
}

impl Lapisan {
    /// Width is in metres. Unlit paint preserves the shading of an illustration.
    pub fn baru(texture: Texture, lebar: f32, poros: (f32, f32)) -> Self {
        let tinggi = lebar * texture.height as f32 / texture.width as f32;
        let mesh = Geometry::plane(lebar, tinggi).translate(
            (0.5 - poros.0) * lebar,
            (poros.1 - 0.5) * tinggi,
            0.,
        );
        let bahan = Material::unlit(Rgb::WHITE)
            .map(Arc::new(texture))
            .transparent();
        Self {
            node: Node::mesh(mesh, bahan).shadows(false, false),
            lebar,
            tinggi,
        }
    }

    /// Decode a rectangular part of an atlas without sampling neighbouring cells.
    pub fn potong(
        atlas: &image::RgbaImage,
        area: [u32; 4],
        lebar: f32,
        poros: (f32, f32),
    ) -> Option<Self> {
        let [x, y, w, h] = area;
        if w == 0
            || h == 0
            || x.checked_add(w)? > atlas.width()
            || y.checked_add(h)? > atlas.height()
        {
            return None;
        }
        let rgba = image::imageops::crop_imm(atlas, x, y, w, h).to_image();
        Some(Self::baru(
            Texture::from_rgba8(w, h, &rgba, true),
            lebar,
            poros,
        ))
    }

    /// Place the pivot in parent coordinates, turning counterclockwise in radians.
    pub fn pasang(&self, s: &mut Scene, induk: Option<NodeId>, posisi: Vec3, sudut: f32) -> NodeId {
        let n = self.node.clone().with_position(posisi).rotate_z(sudut);
        match induk {
            Some(i) => s.add_to(i, n),
            None => s.add(n),
        }
    }
}

/// One reach and release. All points use the same parent space and times are seconds.
#[derive(Clone, Copy, Debug)]
pub struct Jangkau {
    pub awal: Vec3,
    pub tujuan: Vec3,
    pub mulai: f32,
    pub kontak: f32,
    pub selesai: f32,
    pub tinggi: f32,
}

impl Jangkau {
    /// Fingertip or grip, including the return stroke.
    pub fn tangan(&self, t: f32) -> Vec3 {
        if t <= self.mulai || t >= self.selesai {
            return self.awal;
        }
        let u = if t < self.kontak {
            halus((t - self.mulai) / (self.kontak - self.mulai))
        } else {
            halus((self.selesai - t) / (self.selesai - self.kontak))
        };
        self.awal.lerp(self.tujuan, u) + Vec3::Y * (4. * self.tinggi * u * (1. - u))
    }

    /// A carried object stays put when the hand withdraws.
    pub fn benda(&self, t: f32) -> Vec3 {
        if t >= self.kontak {
            self.tujuan
        } else {
            self.tangan(t)
        }
    }
}

impl Lapisan {
    /// Aim a horizontal sprite in the XY plane. `jangkauan` is the distance
    /// from pivot to grip divided by the total sprite width (strictly positive).
    pub fn arahkan(
        &self,
        s: &mut Scene,
        induk: Option<NodeId>,
        bahu: Vec3,
        tujuan: Vec3,
        jangkauan: f32,
    ) -> NodeId {
        let d = tujuan - bahu;
        let id = self.pasang(s, induk, bahu, d.y.atan2(d.x));
        s[id].scale.x = d.truncate().length() / (self.lebar * jangkauan).max(f32::EPSILON);
        id
    }
}

/// Parts of a waist-up character. Reuse the rig for multiple actors in a scene.
#[derive(Debug, Clone)]
pub struct Boneka {
    pub badan: Lapisan,
    pub kepala: Lapisan,
    pub tunjuk: Lapisan,
    pub genggam: Lapisan,
}

/// Attachment points in local metres, positive Y up. Positive Z faces the camera.
#[derive(Clone, Copy, Debug)]
pub struct Pose {
    pub leher: Vec3,
    pub miring: f32,
    pub bahu: [Vec3; 2],
    pub tangan: [Vec3; 2],
    pub menunjuk: [bool; 2],
}

/// Hand landmarks are measured on the original artwork, relative to the shoulder.
#[derive(Clone, Copy, Debug)]
pub struct Sendi {
    pub ujung: f32,
    pub kepal: f32,
    pub muka: Vec3,
    pub lebar_muka: f32,
}

impl Boneka {
    /// Attach a pose and an optional expression texture to the same root.
    /// A texture can come from PNG or from an animated `Wajah`.
    pub fn pasang(
        &self,
        s: &mut Scene,
        induk: NodeId,
        pose: Pose,
        sendi: Sendi,
        muka: Option<Arc<Texture>>,
    ) -> NodeId {
        self.badan.pasang(s, Some(induk), Vec3::ZERO, 0.);
        for i in 0..2 {
            let (lengan, jarak) = if pose.menunjuk[i] {
                (&self.tunjuk, sendi.ujung)
            } else {
                (&self.genggam, sendi.kepal)
            };
            lengan.arahkan(s, Some(induk), pose.bahu[i], pose.tangan[i], jarak);
        }
        let kepala = self.kepala.pasang(s, Some(induk), pose.leher, pose.miring);
        if let Some(t) = muka {
            let w = sendi.lebar_muka;
            let h = w * t.height as f32 / t.width as f32;
            s.add_to(
                kepala,
                crate::papan::gambar(t, w, h, true).with_position(sendi.muka),
            );
        }
        kepala
    }
}

/// Ambient sprites in local metres. No simulation history is needed when seeking.
#[derive(Clone, Copy, Debug)]
pub enum Suasana {
    Asap,
    Api,
    KilauAir,
}

impl Suasana {
    /// Evaluate independent looping particles with staggered birth times.
    pub fn partikel(self, t: f32, jumlah: usize) -> Vec<Particle> {
        (0..jumlah)
            .map(|i| {
                let fase = i as f32 * 2.399963;
                let laju = match self {
                    Self::Api => 1.55,
                    Self::Asap => 0.21,
                    Self::KilauAir => 0.68,
                };
                let umur = (t * laju * (1. + 0.2 * fase.sin()) + fase).rem_euclid(1.);
                let pudar = 4. * umur * (1. - umur);
                match self {
                    Self::Asap => Particle::new(
                        vec3(
                            umur * 0.19 + 0.04 * (fase + umur * 6.).sin(),
                            0.34 * umur,
                            0.,
                        ),
                        0.025 + umur * 0.11,
                        0xffe1bf,
                    )
                    .opacity(pudar * 0.11),
                    Self::Api => Particle::new(
                        vec3(
                            0.053 * fase.cos() * (1. - umur) + 0.015 * (t * 9. + umur * 3.).sin(),
                            0.16 * umur,
                            0.,
                        ),
                        0.045 * (1.1 - umur),
                        Rgb::hex(0xffef82).lerp(Rgb::hex(0xff3b0a), umur),
                    )
                    .opacity(pudar * 0.63),
                    Self::KilauAir => Particle::new(
                        vec3(
                            0.53 * fase.sin() + 0.03 * umur,
                            0.11 * (fase * 1.71).cos(),
                            0.,
                        ),
                        0.003 + 0.008 * pudar,
                        0xffedbc,
                    )
                    .opacity(pudar.powi(6) * 0.8),
                }
            })
            .collect()
    }

    /// Place with `Node::at` or attach to a moving source with `Scene::add_to`.
    pub fn simpul(self, t: f32, jumlah: usize) -> Node {
        let campur = match self {
            Self::Asap => Blending::Normal,
            _ => Blending::Additive,
        };
        Node::particles(self.partikel(t, jumlah), campur)
    }
}

/// Safe area for screen-facing subjects. This checks projection, not occlusion.
#[derive(Debug, Clone, Copy)]
pub struct Bingkai {
    pub lebar: f32,
    pub tinggi: f32,
    pub tepi: f32,
}

impl Bingkai {
    /// Test the full diameter of a billboard, with a margin in screen pixels.
    pub fn terlihat(&self, c: &Camera, p: Vec3, diameter: f32) -> bool {
        let Some(q) = c.project(p, self.lebar, self.tinggi) else {
            return false;
        };
        if q.z < c.near || q.z > c.far || diameter < 0. {
            return false;
        }
        let r = self.tepi + c.pixel_size(p, diameter, self.tinggi) * 0.5;
        q.x >= r && q.y >= r && q.x <= self.lebar - r && q.y <= self.tinggi - r
    }
}

/// Focus for an opaque painted backdrop. Transparent planes do not write the
/// opaque depth buffer, so a camera-wide depth blur would soften the actor too.
#[derive(Debug, Clone)]
pub struct Fokus(Vec<Arc<Texture>>);

impl Fokus {
    /// Prepare five focus levels once. The maximum sigma is in source pixels.
    pub fn baru(img: &image::RgbaImage, sigma: f32) -> Self {
        let texture = |im: &image::RgbaImage| {
            Arc::new(Texture::from_rgba8(im.width(), im.height(), im, true))
        };
        let mut levels = vec![texture(img)];
        for i in 1..=4 {
            levels.push(texture(&image::imageops::fast_blur(
                img,
                sigma * i as f32 / 4.,
            )));
        }
        Self(levels)
    }

    /// Original texture for building a layer without decoding the image twice.
    pub fn tajam(&self) -> Texture {
        self.0[0].as_ref().clone()
    }

    /// Choose a level from sharp (0) to soft (1). No image processing per frame.
    pub fn atur(&self, s: &mut Scene, id: NodeId, kabur: f32) {
        let i = (kabur.clamp(0., 1.) * (self.0.len() - 1) as f32).round() as usize;
        if let Some(m) = s[id].material_mut() {
            m.map = Some(self.0[i].clone());
        }
    }
}
