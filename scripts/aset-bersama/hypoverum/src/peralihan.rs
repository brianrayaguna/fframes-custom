//! Efek satu layar: potongan antaradegan, kabur, dan kontras akhir.
use crate::panggung::Kanvas;
use fframes::{Frame, Shader, ShaderUniforms, Svgr, svgr};

/// Efek yang membaca gambar di bawahnya. Simpan satu di struct video.
#[derive(Debug)]
pub struct Peralihan {
    geser: Shader,
    kabur: Shader,
    nada: Shader,
    kanvas: Kanvas,
}
impl Peralihan {
    pub fn untuk(kanvas: Kanvas) -> Self {
        Self {
            geser: Shader::sksl(include_str!("geser.sksl")),
            kabur: Shader::sksl(include_str!("kabur.sksl")),
            nada: Shader::sksl(include_str!("nada.sksl")),
            kanvas,
        }
    }
    fn penuh<'a>(&self, href: fframes::media::ImageData<'static>) -> Svgr<'a> {
        let k = self.kanvas;
        svgr!(<image href={href.href()} x="0" y="0" width={k.lebar} height={k.tinggi} />)
    }
    /// Potongan menyamping. `u` = waktu video dikurangi waktu potongan, dalam detik. `arah` 1
    /// ke kanan dan -1 ke kiri. Gambar di atas kedua adegan, di bawah caption.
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
    /// Potongan memutar, untuk pindah tempat atau waktu.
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
    /// Kaburkan semua yang sudah digambar, untuk judul di atas adegan. `warna` 0 menjadi kelabu.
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
    /// Kontras akhir gaya tinta: tinta dan bayangan lebih gelap, bidang terang lebih terang.
    /// `kuat` 0..1, biasanya 1. Gambar di atas adegan, di bawah judul dan caption.
    pub fn nada<'a>(&self, frame: &Frame, kuat: f32) -> Svgr<'a> {
        self.penuh(
            self.nada
                .draw(frame, ShaderUniforms::new().float("uKuat", kuat)),
        )
    }
}

#[cfg(test)]
mod uji {
    use super::*;

    #[test]
    fn shader_bisa_dikompilasi() {
        let p = Peralihan::untuk(Kanvas::DATAR);
        for s in [&p.geser, &p.kabur, &p.nada] {
            fframes_skia_renderer::render::compile_shader(s).expect("shader peralihan");
        }
    }
}
