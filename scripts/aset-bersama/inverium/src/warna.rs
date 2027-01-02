//! Rembesan tinta dan penyatu warna seluruh gambar.
use crate::{Kamera, antara, halus};
use fframes::{Color, FFramesContext, Frame, Shader, ShaderUniforms, Svgr, svgr};

/// Suasana warna satu adegan. Warna ditulis 0 sampai 1.
#[derive(Debug, Clone, Copy)]
pub struct Nada {
    /// Warna yang dicampurkan ke bagian gelap.
    pub teduh: [f32; 3],
    /// Warna sumber cahaya dan letaknya di layar.
    pub cahaya: [f32; 3],
    pub sumber: [f32; 2],
    /// Kekuatan cahaya, 0 sampai 0,5.
    pub kuat: f32,
    /// Gelap di tepi layar, 0 sampai 0,5.
    pub tepi: f32,
    pub saturasi: f32,
}
impl Nada {
    pub const SIANG: Self = Self {
        teduh: [0.23, 0.29, 0.47],
        cahaya: [1., 0.94, 0.69],
        sumber: [1100., 240.],
        kuat: 0.2,
        tepi: 0.14,
        saturasi: 1.18,
    };
    pub const SENJA: Self = Self {
        teduh: [0.3, 0.16, 0.4],
        cahaya: [1., 0.66, 0.36],
        sumber: [1300., 420.],
        kuat: 0.3,
        tepi: 0.28,
        saturasi: 1.12,
    };
    pub const MALAM: Self = Self {
        teduh: [0.2, 0.1, 0.34],
        cahaya: [1., 0.54, 0.23],
        sumber: [960., 640.],
        kuat: 0.36,
        tepi: 0.42,
        saturasi: 1.1,
    };
    pub const MENDUNG: Self = Self {
        teduh: [0.2, 0.3, 0.44],
        cahaya: [1., 0.95, 0.76],
        sumber: [1150., 330.],
        kuat: 0.2,
        tepi: 0.3,
        saturasi: 1.3,
    };
    pub const KERTAS: Self = Self {
        teduh: [0.5, 0.36, 0.42],
        cahaya: [1., 0.96, 0.8],
        sumber: [1300., 200.],
        kuat: 0.08,
        tepi: 0.07,
        saturasi: 1.12,
    };

    pub fn campur(self, b: Self, u: f32) -> Self {
        let l = |x: f32, y: f32| antara(x, y, u);
        Self {
            teduh: std::array::from_fn(|i| l(self.teduh[i], b.teduh[i])),
            cahaya: std::array::from_fn(|i| l(self.cahaya[i], b.cahaya[i])),
            sumber: std::array::from_fn(|i| l(self.sumber[i], b.sumber[i])),
            kuat: l(self.kuat, b.kuat),
            tepi: l(self.tepi, b.tepi),
            saturasi: l(self.saturasi, b.saturasi),
        }
    }
}
/// Suasana pada waktu `t`. Daftar berisi (awal peralihan, lama, suasana) menurut urutan waktu.
pub fn nada_pada(daftar: &[(f32, f32, Nada)], t: f32) -> Nada {
    let mut o = daftar.first().map_or(Nada::SIANG, |d| d.2);
    for (a, lama, n) in daftar.iter().skip(1) {
        o = o.campur(*n, halus(*a, a + lama.max(0.001), t));
    }
    o
}

#[derive(Debug)]
pub struct Kuas {
    rembes: Shader,
    penyatu: Shader,
}
impl Default for Kuas {
    fn default() -> Self {
        Self::new()
    }
}
impl Kuas {
    pub fn new() -> Self {
        Self {
            rembes: Shader::sksl(include_str!("rembes.sksl")),
            penyatu: Shader::sksl(include_str!("penyatu.sksl")),
        }
    }
    /// Shader untuk diuji dengan `compile_shader`.
    pub fn shader(&self) -> [&Shader; 2] {
        [&self.rembes, &self.penyatu]
    }
    /// Isi merembes masuk dari `pusat` seperti cat air. Perlu `derau.png` dari `kuas/derau.py`.
    /// `maju` 0 sampai 1, `skala` jari-jari akhir, `tinta` warna pigmen di tepi. `id` unik per rembesan.
    #[allow(clippy::too_many_arguments)]
    pub fn rembes<'a>(
        &self,
        f: &Frame,
        ctx: &FFramesContext<'a, '_>,
        id: &'static str,
        maju: f32,
        pusat: (f32, f32),
        skala: f32,
        tinta: Option<Color>,
        isi: Svgr<'a>,
    ) -> Svgr<'a> {
        if maju <= 0. {
            return Svgr::empty();
        }
        let Some(d) = ctx.get_image("derau.png").filter(|_| maju < 1.) else {
            return isi;
        };
        let u = |c: f32| {
            ShaderUniforms::new()
                .float("uMaju", maju)
                .float2("uPusat", pusat.0, pusat.1)
                .float("uCincin", c)
                .float("uSkala", skala)
                .image("uDerau", d)
        };
        let m = self.rembes.draw(f, u(0.));
        let tepi = tinta.map(|w| {
            let c = self.rembes.draw(f, u(1.));
            let j = format!("{id}-tepi");
            svgr!(<g><mask id={j.clone()} maskUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><image href={c.href()} x="0" y="0" width="1920" height="1080" /></mask><rect width="1920" height="1080" fill={w} opacity="0.5" mask={format!("url(#{j})")} /></g>)
        });
        svgr!(<g>
            <mask id={id} maskUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><image href={m.href()} x="0" y="0" width="1920" height="1080" /></mask>
            <g mask={format!("url(#{id})")}>{isi}</g>{tepi}
        </g>)
    }
    /// Lapisan terakhir di atas seluruh gambar. Letakkan di luar topeng dan grup beropasitas.
    /// `geser` adalah pusat kamera, supaya butir kertas ikut bergerak bersama lukisan.
    pub fn penyatu<'a>(
        &self,
        f: &Frame,
        ctx: &FFramesContext<'a, '_>,
        n: Nada,
        geser: (f32, f32),
    ) -> Svgr<'a> {
        self.penyatu_kamera(
            f,
            ctx,
            n,
            Kamera {
                x: geser.0,
                y: geser.1,
                zum: 1.,
            },
        )
    }

    /// Kunci butir ke bidang tokoh. Sumber cahaya tetap dalam koordinat layar.
    pub fn penyatu_kamera<'a>(
        &self,
        f: &Frame,
        ctx: &FFramesContext<'a, '_>,
        n: Nada,
        kamera: Kamera,
    ) -> Svgr<'a> {
        let Some(d) = ctx.get_image("derau.png") else {
            return Svgr::empty();
        };
        let l = self.penyatu.draw(
            f,
            ShaderUniforms::new()
                .float3("uTeduh", n.teduh[0], n.teduh[1], n.teduh[2])
                .float3("uCahaya", n.cahaya[0], n.cahaya[1], n.cahaya[2])
                .float2("uSumber", n.sumber[0], n.sumber[1])
                .float2("uGeser", kamera.x, kamera.y)
                .float("uZum", kamera.zum)
                .float("uKuat", n.kuat)
                .float("uTepi", n.tepi)
                .float("uSat", n.saturasi)
                .image("uDerau", d),
        );
        svgr!(<image href={l.href()} x="0" y="0" width="1920" height="1080" />)
    }
}
