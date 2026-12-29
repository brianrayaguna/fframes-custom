//! Efek satu layar: potongan antaradegan, kabur, dan kontras akhir.
use crate::benda::ASAP;
use crate::panggung::{Kanvas, Lembar};
use fframes::{FFramesContext, Frame, Shader, ShaderUniforms, Svgr, svgr};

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
    /// Gumpalan asap naik dan menutup layar pada potongan (`u` = 0), lalu menipis ke atas.
    /// Berlangsung dari 0,45 detik sebelum sampai 0,55 detik sesudah potongan.
    pub fn asap<'a>(&self, ctx: &FFramesContext<'a, '_>, u: f32) -> Option<Svgr<'a>> {
        if !(-0.45..0.55).contains(&u) {
            return None;
        }
        // `naik` 0 tersembunyi di bawah layar, 1 menutup seluruh layar, 2 lewat di atas layar.
        let naik = if u < 0. {
            1. - (-u / 0.45).powi(2)
        } else {
            1. + (u / 0.55).powi(2)
        };
        let Kanvas { lebar, tinggi } = self.kanvas;
        let besar = lebar.max(tinggi) * 0.62;
        let gumpal = (0..24)
            .filter_map(|i| {
                let g = ctx.get_image(ASAP[i % 4].berkas)?;
                let (k, b) = ((i % 4) as f32, (i / 4) as f32);
                let x = lebar * (k + 0.5 * (b % 2.)) / 3.5;
                let y = tinggi * (1. - naik) * 1.65 + tinggi * b / 5.;
                let s = besar * (0.86 + 0.09 * ((i * 7) % 4) as f32);
                let t = format!("translate({x} {y}) rotate({})", u * 26. + (i * 53) as f32);
                Some(svgr!(<g transform={t}>
                    <image href={g.href()} x={-s / 2.} y={-s / 2.} width={s} height={s} />
                </g>))
            })
            .collect::<Vec<_>>();
        Some(svgr!(<g>{gumpal}</g>))
    }
    /// Benda besar yang melintas di depan lensa dan menutup layar tepat pada potongan.
    /// Pilih gambar yang padat di tengah. `arah` 1 ke kanan dan -1 ke kiri.
    pub fn tutup<'a>(
        &self,
        ctx: &FFramesContext<'a, '_>,
        l: Lembar,
        u: f32,
        arah: f32,
    ) -> Option<Svgr<'a>> {
        if !(-0.3..0.3).contains(&u) {
            return None;
        }
        let g = ctx.get_image(l.berkas)?;
        let Kanvas { lebar, tinggi } = self.kanvas;
        // Bagian tengah 45% gambar harus lebih besar daripada layar.
        let s = (lebar / l.w).max(tinggi / l.h) / 0.45;
        let (w, h) = (l.w * s, l.h * s);
        let jalan = (u / 0.3).powi(3) * 0.55 + u / 0.3 * 0.45;
        let x = lebar / 2. + jalan * arah * (lebar + w) / 2. - w / 2.;
        Some(
            svgr!(<image href={g.href()} x={x} y={(tinggi - h) / 2.} width={w} height={h} preserveAspectRatio="none" />),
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
