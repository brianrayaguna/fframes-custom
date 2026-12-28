//! Camera moves in 3D, and cuts over the finished picture.
use crate::gerak::{halus, keluar};
use fframes::three_d::{Bloom, Camera, Renderer, Vec3, vec3};
use fframes::{Frame, Shader, ShaderUniforms, Svgr, svgr};

pub const LEBAR: f32 = 1080.;
pub const TINGGI: f32 = 1920.;

/// Size of the `viewBox`, in its units. Titles, captions and cuts are laid out on it.
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Kanvas {
    pub lebar: f32,
    pub tinggi: f32,
}
impl Default for Kanvas {
    fn default() -> Self {
        Self::TEGAK
    }
}
impl Kanvas {
    /// 9:16, for a short.
    pub const TEGAK: Self = Self {
        lebar: LEBAR,
        tinggi: TINGGI,
    };
    /// 16:9, for a long video.
    pub const DATAR: Self = Self {
        lebar: 1920.,
        tinggi: 1080.,
    };
}

/// A camera that looks at a point from a distance.
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Kamera {
    /// Point of the scene in the middle of the picture.
    pub tuju: Vec3,
    pub jarak: f32,
    /// Way around the point and above it, in degrees. 0, 0 looks along -Z.
    pub putar: f32,
    pub naik: f32,
    pub miring: f32,
    /// Vertical field of view in degrees.
    pub fov: f32,
    /// Blur of what is out of focus, in pixels. The point `tuju` is sharp.
    pub kabur: f32,
}
impl Default for Kamera {
    fn default() -> Self {
        Self::BADAN
    }
}
impl Kamera {
    /// The whole figure, with its feet over the captions.
    pub const UTUH: Self = Self {
        tuju: vec3(0., 0.42, 0.),
        jarak: 5.0,
        putar: 0.,
        naik: 4.,
        miring: 0.,
        fov: 30.,
        kabur: 6.,
    };
    /// From the knees up.
    pub const BADAN: Self = Self {
        tuju: vec3(0., 0.60, 0.),
        jarak: 3.6,
        ..Self::UTUH
    };
    /// Head and shoulders.
    pub const WAJAH: Self = Self {
        tuju: vec3(0., 0.84, 0.),
        jarak: 2.1,
        ..Self::UTUH
    };
    /// The whole figure on a 16:9 picture, with its feet over the captions.
    pub const UTUH_DATAR: Self = Self {
        tuju: vec3(0., 0.60, 0.),
        jarak: 3.7,
        ..Self::UTUH
    };
    /// From the knees up, 16:9.
    pub const BADAN_DATAR: Self = Self {
        tuju: vec3(0., 0.75, 0.),
        jarak: 2.5,
        ..Self::UTUH
    };
    /// Head and shoulders, 16:9.
    pub const WAJAH_DATAR: Self = Self {
        tuju: vec3(0., 0.93, 0.),
        jarak: 1.6,
        ..Self::UTUH
    };

    pub fn di(self, x: f32, y: f32, z: f32) -> Self {
        Self {
            tuju: vec3(x, y, z),
            ..self
        }
    }
    pub fn arah(self, putar: f32, naik: f32) -> Self {
        Self {
            putar,
            naik,
            ..self
        }
    }
    pub fn jarak(self, jarak: f32) -> Self {
        Self { jarak, ..self }
    }
    pub fn campur(self, b: Self, t: f32) -> Self {
        let m = |a: f32, b: f32| a + (b - a) * t;
        Self {
            tuju: self.tuju.lerp(b.tuju, t),
            // Even steps of zoom look even as a ratio.
            jarak: self.jarak * (b.jarak / self.jarak).powf(t),
            putar: m(self.putar, b.putar),
            naik: m(self.naik, b.naik),
            miring: m(self.miring, b.miring),
            fov: m(self.fov, b.fov),
            kabur: m(self.kabur, b.kabur).max(0.),
        }
    }
    /// Slow push that never stops: `laju` is the growth of the picture per second, 0.06 to
    /// 0.10. A negative value pulls back.
    pub fn dorong(self, t: f32, laju: f32) -> Self {
        Self {
            jarak: self.jarak / (1. + laju).powf(t),
            ..self
        }
    }
    /// Drifts around the subject, in degrees per second. Near and far things part.
    pub fn kitar(self, t: f32, laju: f32) -> Self {
        Self {
            putar: self.putar + laju * t,
            ..self
        }
    }
    /// Pulls back from a detail to the whole: fast at first, then almost still.
    pub fn buka(detail: Self, utuh: Self, t: f32, lama: f32) -> Self {
        detail.campur(utuh, keluar(t / lama))
    }
    /// Quick move to the thing the voice names; 0.4 s is a good length.
    pub fn sergap(self, tuju: Self, t: f32, lama: f32) -> Self {
        self.campur(tuju, halus(t / lama))
    }
    /// Follows keys `(second, camera)`.
    pub fn ikuti(t: f32, k: &[(f32, Self)]) -> Self {
        let Some(i) = k.iter().rposition(|k| k.0 <= t) else {
            return k.first().map_or_else(Self::default, |k| k.1);
        };
        match k.get(i + 1) {
            Some(b) => k[i]
                .1
                .campur(b.1, halus((t - k[i].0) / (b.0 - k[i].0).max(1e-4))),
            None => k[i].1,
        }
    }
    /// Shake of a hit `t` seconds ago; `besar` 1 is strong.
    pub fn guncang(self, t: f32, besar: f32) -> Self {
        if t < 0. {
            return self;
        }
        let a = besar * 0.025 * self.jarak * (-t * 6.5).exp();
        Self {
            tuju: self.tuju + vec3((t * 71.).sin(), (t * 93. + 1.).sin(), 0.) * a,
            miring: self.miring + a * 9. * (t * 60. + 2.).sin(),
            ..self
        }
    }
    /// Breathing of a hand-held camera.
    pub fn pegang(self, t: f32) -> Self {
        let a = 0.004 * self.jarak;
        Self {
            tuju: self.tuju + vec3((t * 1.9).sin(), (t * 2.7 + 1.).sin(), 0.) * a,
            ..self
        }
    }
    pub fn kamera(self) -> Camera {
        let c = Camera::perspective(self.fov)
            .orbit(self.tuju, self.jarak, self.putar, self.naik)
            .roll(self.miring.to_radians());
        if self.kabur > 0.05 {
            c.focus_on(self.tuju, self.kabur)
        } else {
            c
        }
    }
    /// Where a point of the scene lands on a 9:16 picture.
    pub fn di_layar(self, p: Vec3) -> Option<(f32, f32)> {
        self.di_kanvas(p, Kanvas::TEGAK)
    }
    /// Where a point of the scene lands on `k`.
    pub fn di_kanvas(self, p: Vec3, k: Kanvas) -> Option<(f32, f32)> {
        self.kamera()
            .project(p, k.lebar, k.tinggi)
            .map(|p| (p.x, p.y))
    }
}

/// Renderer with the exposure of the profile: lamps glow, white surfaces do not.
pub fn perender(w: usize, h: usize) -> Renderer {
    Renderer::new(w as u32, h as u32)
        .exposure(0.88)
        .bloom(Bloom {
            strength: 0.4,
            radius: 0.6,
            threshold: 1.9,
        })
}

/// Smeared cuts and full-picture looks. Keep one on the video.
#[derive(Debug)]
pub struct Peralihan {
    geser: Shader,
    kabur: Shader,
    film: Shader,
    kanvas: Kanvas,
}
impl Default for Peralihan {
    fn default() -> Self {
        Self::untuk(Kanvas::TEGAK)
    }
}
impl Peralihan {
    pub fn untuk(kanvas: Kanvas) -> Self {
        Self {
            geser: Shader::sksl(include_str!("geser.sksl")),
            kabur: Shader::sksl(include_str!("kabur.sksl")),
            film: Shader::sksl(include_str!("film.sksl")),
            kanvas,
        }
    }
    fn penuh<'a>(&self, href: fframes::media::ImageData<'static>) -> Svgr<'a> {
        let k = self.kanvas;
        svgr!(<image href={href.href()} x="0" y="0" width={k.lebar} height={k.tinggi} />)
    }
    /// Sideways cut. `u` is the time to the cut in seconds (negative before it) and `arah`
    /// is 1 to the right, -1 to the left. Draw it over both scenes, below the captions.
    pub fn geser<'a>(&self, frame: &Frame, u: f32, arah: f32) -> Option<Svgr<'a>> {
        let (pusat, lebar) = if (-0.18..0.).contains(&u) {
            let k = (u + 0.18) / 0.18;
            (-0.20 * k.powf(2.6), 0.10 * k.powf(3.))
        } else if (0. ..0.2).contains(&u) {
            let k = (-u / 0.034).exp();
            (0.30 * k, 0.14 * k)
        } else {
            return None;
        };
        let (a, b) = ((pusat - lebar) * arah, (pusat + lebar) * arah);
        Some(
            self.penuh(
                self.geser.draw(
                    frame,
                    ShaderUniforms::new()
                        .float2("uPutar", 0., 0.)
                        .float2("uGeser", a, b),
                ),
            ),
        )
    }
    /// Turning cut, for a change of place or time.
    pub fn putar<'a>(&self, frame: &Frame, u: f32, arah: f32) -> Option<Svgr<'a>> {
        let (a, b) = if (-0.18..0.).contains(&u) {
            let k = ((u + 0.18) / 0.18).powi(3);
            (-150. * k, -110. * k)
        } else if (0. ..0.2).contains(&u) {
            let k = (-u / 0.036).exp();
            (150. * k, 100. * k)
        } else {
            return None;
        };
        let r = std::f32::consts::PI / 180. * arah;
        Some(
            self.penuh(
                self.geser.draw(
                    frame,
                    ShaderUniforms::new()
                        .float2("uPutar", a * r, b * r)
                        .float2("uGeser", 0., 0.),
                ),
            ),
        )
    }
    /// Contrast, warmth and a soft dark edge over the finished 3D picture. Draw it before
    /// titles and captions.
    pub fn film<'a>(&self, frame: &Frame) -> Svgr<'a> {
        self.penuh(self.film.draw(frame, ShaderUniforms::new()))
    }
    /// Blurs what is drawn so far, for a title over a scene. `warna` 0 is grey.
    pub fn kabur<'a>(&self, frame: &Frame, sigma: f32, warna: f32) -> Option<Svgr<'a>> {
        (sigma > 0.3).then(|| {
            self.penuh(
                self.kabur.draw(
                    frame,
                    ShaderUniforms::new()
                        .float("uSigma", sigma)
                        .float("uWarna", warna),
                ),
            )
        })
    }
}
/// A slanted edge uncovers `isi` within 0.33 s, `t` seconds after its cue.
pub fn serong<'a>(id: &str, isi: Svgr<'a>, t: f32) -> Svgr<'a> {
    if t <= 0. {
        return Svgr::empty();
    }
    if t >= 0.34 {
        return isi;
    }
    let x = crate::gerak::kunci(
        t,
        &[
            (0., 0.),
            (0.08, 430.),
            (0.15, 780.),
            (0.22, 1080.),
            (0.33, 2700.),
        ],
    );
    let d = format!(
        "M -90 -20 L {x:.1} -20 L {:.1} 3000 L -90 3000 Z",
        x - 1510.
    );
    let id = id.to_owned();
    let klip = format!("url(#{id})");
    svgr!(<g><clipPath id={id}><path d={d} /></clipPath><g clip-path={klip}>{isi}</g></g>)
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn titik_tengah_tetap() {
        let (x, y) = Kamera::BADAN
            .di(0.3, 0.7, 0.1)
            .di_layar(vec3(0.3, 0.7, 0.1))
            .expect("in view");
        assert!((x - 540.).abs() < 1. && (y - 960.).abs() < 1.);
    }
    #[test]
    fn tokoh_datar_di_atas_caption() {
        let y = |k: Kamera, t: f32| {
            let (_, y) = k.di_kanvas(vec3(0., t, 0.), Kanvas::DATAR).unwrap();
            y
        };
        // Feet of the whole figure, and the top of the head in every size.
        assert!(y(Kamera::UTUH_DATAR, 0.) < 930.);
        for k in [Kamera::UTUH_DATAR, Kamera::BADAN_DATAR, Kamera::WAJAH_DATAR] {
            assert!(y(k, crate::tokoh::TINGGI) > 40., "{k:?}");
        }
    }
    #[test]
    fn dorong_sesuai_laju() {
        let k = Kamera::BADAN;
        assert!((k.jarak / k.dorong(1., 0.08).jarak - 1.08).abs() < 1e-5);
    }
}
