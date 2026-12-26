//! Lapisan akhir gambar 1080 x 1920: langit, kabut, sinar, dan warna film.
//! Shader hanya berjalan di backend Skia. Buat satu kali di konstruktor dengan
//! [`shader_foto`] atau [`shader_awan`].
use fframes::{
    FFramesContext, Frame, Shader, ShaderUniforms, Svgr, media::ImageData, svgr, three_d::*,
};

pub fn shader_foto() -> Shader {
    Shader::sksl(include_str!("shaders/foto.sksl"))
}
pub fn shader_awan() -> Shader {
    Shader::sksl(include_str!("shaders/awan.sksl"))
}
fn rgb(c: u32) -> [f32; 3] {
    [16, 8, 0].map(|s| ((c >> s) & 255) as f32 / 255.)
}
/// Letak kaki langit (0..1920) untuk kamera ini.
pub fn ufuk(c: &Camera) -> f32 {
    let d = c.forward();
    let p = c.position + vec3(d.x, 0., d.z).normalize_or(Vec3::X) * 2000.;
    c.project(p, 1080., 1920.).map_or(-300., |q| q.y)
}
/// Rona untuk [`foto`]. `langit` adalah nama berkas di media proyek.
#[derive(Clone, Copy)]
pub struct Foto {
    pub langit: &'static str,
    pub putar: f32,
    pub terang_langit: f32,
    pub ufuk: (u32, f32),
    /// paparan, kontras, jenuh, vinyet
    pub grade: [f32; 4],
    pub bayang: (u32, f32),
    pub terang: (u32, f32),
    /// arah matahari dunia dan kuat pendarnya
    pub surya: (Vec3, f32),
}
impl Foto {
    /// Siang jernih di pegunungan: bayang biru kabut, terang gading.
    pub fn jernih() -> Self {
        Self {
            langit: "langit-awan.jpg",
            putar: 0.,
            terang_langit: 1.05,
            ufuk: (0xb9c6cc, 0.045),
            grade: [1.0, 0.52, 0.90, 0.44],
            bayang: (0x10303c, 0.32),
            terang: (0xfff3dc, 0.8),
            surya: (vec3(0., 0.3, -1.), 0.),
        }
    }
    /// Pagi berkabut keemasan.
    pub fn emas() -> Self {
        Self {
            langit: "langit-emas.jpg",
            terang_langit: 1.05,
            ufuk: (0xe3c79a, 0.05),
            grade: [1.0, 0.48, 0.96, 0.44],
            terang: (0xffeccd, 0.8),
            ..Self::jernih()
        }
    }
    pub fn fajar() -> Self {
        Self {
            langit: "langit-fajar.jpg",
            terang_langit: 0.95,
            ufuk: (0xc9ae98, 0.06),
            ..Self::jernih()
        }
    }
    pub fn kabut() -> Self {
        Self {
            langit: "langit-misty.jpg",
            terang_langit: 1.0,
            ufuk: (0xaab6b9, 0.12),
            grade: [1.0, 0.52, 0.80, 0.48],
            ..Self::jernih()
        }
    }
    /// Meja kerja dengan lampu minyak.
    pub fn meja() -> Self {
        Self {
            terang_langit: 0.,
            ufuk: (0x0b0806, 0.),
            grade: [1.04, 0.55, 0.92, 0.62],
            bayang: (0x1a2a30, 0.22),
            terang: (0xffe9c8, 0.7),
            ..Self::jernih()
        }
    }
    /// Peta 3D: latar kabut gelap.
    pub fn peta() -> Self {
        Self {
            langit: "langit-teduh.jpg",
            terang_langit: 0.55,
            ufuk: (0x6d8590, 0.10),
            grade: [1.02, 0.55, 0.92, 0.46],
            ..Self::jernih()
        }
    }
    /// Senja biru dengan cahaya lampu.
    pub fn senja() -> Self {
        Self {
            langit: "langit-senja.jpg",
            putar: 0.,
            terang_langit: 0.42,
            ufuk: (0x3a4a5c, 0.05),
            grade: [1.05, 0.5, 1.0, 0.5],
            bayang: (0x06283c, 0.42),
            terang: (0xfff0dc, 0.7),
            surya: (vec3(0., 0.05, -1.), 0.),
        }
    }
    /// Siang cerah di pesisir.
    pub fn siang() -> Self {
        Self {
            langit: "langit-siang-pesisir.jpg",
            terang_langit: 1.15,
            ufuk: (0xb0b7b0, 0.03),
            surya: (vec3(0., 0.3, -1.), 0.),
            ..Self::jernih()
        }
    }
    /// Langit mendung.
    pub fn mendung() -> Self {
        Self {
            langit: "langit-mendung.jpg",
            terang_langit: 0.95,
            ufuk: (0xaeb3b0, 0.03),
            grade: [1.0, 0.5, 0.78, 0.48],
            bayang: (0x0c2a30, 0.35),
            terang: (0xf6f4ea, 0.8),
            surya: (vec3(0., 0.3, -1.), 0.),
            ..Self::jernih()
        }
    }
}
/// Lapisan akhir dengan langit panorama. Render 3D memakai latar transparan. `ukur` adalah ukuran render.
pub fn foto<'a>(
    sh: &Shader,
    frame: &Frame,
    ctx: &FFramesContext<'a, '_>,
    img: &ImageData<'static>,
    ukur: (f32, f32),
    c: &Camera,
    l: &Foto,
) -> Svgr<'a> {
    let Some(sky) = ctx.get_image(l.langit) else {
        return Svgr::empty();
    };
    let (m, r, a) = (c.forward(), c.right(), c.up_vector());
    let (u, b, t) = (rgb(l.ufuk.0), rgb(l.bayang.0), rgb(l.terang.0));
    let tan = 1. / c.projection_matrix(1080. / 1920.).y_axis.y;
    let sun = c.project(c.position + l.surya.0.normalize() * 500., 1080., 1920.);
    let sinar = sun.map_or([0.; 4], |q| [q.x, q.y, l.surya.1, 0.]);
    let q = ShaderUniforms::new()
        .image("uImg", img)
        .float2("uImgSize", ukur.0, ukur.1)
        .image("uLangit", sky)
        .float2("uLangitUkur", 5120., 1367.)
        .float3("uMaju", m.x, m.y, m.z)
        .float3("uKanan", r.x, r.y, r.z)
        .float3("uAtas", a.x, a.y, a.z)
        .float("uTan", tan)
        .float4("uUfuk", u[0], u[1], u[2], l.ufuk.1)
        .float4(
            "uAtur",
            l.putar,
            l.terang_langit,
            frame.index as f32 / 30.,
            5.,
        )
        .float4("uGrade", l.grade[0], l.grade[1], l.grade[2], l.grade[3])
        .float4("uBayang", b[0], b[1], b[2], l.bayang.1)
        .float4("uTerang", t[0], t[1], t[2], l.terang.1)
        .float4("uSinar", sinar[0], sinar[1], sinar[2], sinar[3]);
    let layer = sh.draw(frame, q);
    svgr!(<image href={layer.href()} x="0" y="0" width="1080" height="1920" />)
}
/// Rona untuk [`awan`].
#[derive(Clone, Copy)]
pub struct Awan {
    pub top: u32,
    pub hor: u32,
    pub sun: (f32, f32, f32, f32),
    pub horizon: f32,
    pub sky: bool,
    /// hujan, fatamorgana, tetes lensa, bawah air
    pub cuaca: [f32; 4],
    /// paparan, kontras, jenuh, vinyet
    pub grade: [f32; 4],
    pub tint: u32,
    pub hangat: f32,
    pub pisah: Option<f32>,
    pub kilat: f32,
    /// muka air dingin: letak y (0..1920), kuat, kelembutan, -
    pub dingin: [f32; 4],
}
impl Awan {
    /// Letakkan kaki langit sesuai kamera.
    pub fn untuk(mut self, c: &Camera) -> Self {
        self.horizon = ufuk(c).clamp(-300., 2400.);
        self
    }
    pub fn terik() -> Self {
        Self {
            top: 0x5f93ad,
            hor: 0xf7e2b8,
            sun: (250., 250., 0.75, 0.30),
            horizon: 1000.,
            sky: true,
            cuaca: [0., 5., 0., 0.],
            grade: [0.92, 0.42, 0.92, 0.42],
            tint: 0x14242c,
            hangat: 0.8,
            pisah: None,
            kilat: 0.,
            dingin: [0.; 4],
        }
    }
    pub fn peta() -> Self {
        Self {
            top: 0x081a26,
            hor: 0x1f4a58,
            sun: (540., 300., 0.05, 0.5),
            horizon: -1.,
            cuaca: [0.; 4],
            grade: [1.12, 0.52, 1.08, 0.5],
            tint: 0x04243a,
            hangat: 0.7,
            ..Self::terik()
        }
    }
    pub fn ruang() -> Self {
        Self {
            sky: false,
            cuaca: [0.; 4],
            grade: [1.1, 0.5, 1.0, 0.58],
            tint: 0x0c2230,
            hangat: 1.0,
            ..Self::terik()
        }
    }
    /// Hujan dengan tetes di lensa.
    pub fn basah() -> Self {
        Self {
            top: 0x2f424e,
            hor: 0x8fa6ae,
            sun: (540., 200., 0.02, 0.95),
            cuaca: [1., 0., 0.5, 0.],
            grade: [1.0, 0.52, 0.92, 0.5],
            tint: 0x06283c,
            hangat: 0.1,
            ..Self::terik()
        }
    }
}
/// Lapisan akhir dengan langit prosedural, hujan, dan efek bawah air. `ukur` adalah ukuran render.
pub fn awan(
    sh: &Shader,
    frame: &Frame,
    img: &ImageData<'static>,
    ukur: (f32, f32),
    l: &Awan,
) -> Svgr<'static> {
    let (a, b, t) = (rgb(l.top), rgb(l.hor), rgb(l.tint));
    let u = ShaderUniforms::new()
        .image("uImg", img)
        .float2("uImgSize", ukur.0, ukur.1)
        .float4("uTop", a[0], a[1], a[2], 1.)
        .float4("uHor", b[0], b[1], b[2], 1.)
        .float4("uSun", l.sun.0, l.sun.1, l.sun.2, l.sun.3)
        .float("uHorizon", l.horizon / 1920.)
        .float("uT", frame.index as f32 / 30.)
        .float("uSky", if l.sky { 1. } else { 0. })
        .float4("uCuaca", l.cuaca[0], l.cuaca[1], l.cuaca[2], l.cuaca[3])
        .float4("uGrade", l.grade[0], l.grade[1], l.grade[2], l.grade[3])
        .float4("uTint", t[0], t[1], t[2], l.hangat)
        .float4(
            "uDingin",
            l.dingin[0],
            l.dingin[1],
            l.dingin[2],
            l.dingin[3],
        )
        .float4(
            "uPisah",
            l.pisah.unwrap_or(0.),
            if l.pisah.is_some() { 1. } else { 0. },
            l.kilat,
            5.,
        );
    let layer = sh.draw(frame, u);
    svgr!(<image href={layer.href()} x="0" y="0" width="1080" height="1920" />)
}

#[cfg(test)]
mod tests {
    #[test]
    fn shader_dapat_dikompilasi() {
        for shader in [super::shader_foto(), super::shader_awan()] {
            fframes_skia_renderer::render::compile_shader(&shader).expect("shader");
        }
    }
}
