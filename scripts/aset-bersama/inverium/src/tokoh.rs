//! Tokoh dari pose yang dilukis utuh. Gerak besar memakai urutan pose, gerak kecil melengkungkan satu gambar.
use crate::{SKALA, acak};
use fframes::{FFramesContext, Frame, Shader, ShaderUniforms, Svgr, svgr};

/// Urutan pose: nama gambar dan detik mulainya.
#[derive(Debug, Clone)]
pub struct Urutan(Vec<(f32, String)>);
impl Urutan {
    /// `json` berisi `[[detik, "nama"], ...]` menurut urutan waktu.
    pub fn new(json: &str) -> Result<Self, String> {
        let v: Vec<(f32, String)> = serde_json::from_str(json).map_err(|e| e.to_string())?;
        if v.is_empty() || v.windows(2).any(|w| w[0].0 > w[1].0) {
            return Err("urutan pose kosong atau tidak menurut waktu".into());
        }
        Ok(Self(v))
    }
    /// Nama pose pada detik `t`.
    pub fn pada(&self, t: f32) -> &str {
        let i = self.0.partition_point(|x| x.0 <= t + 1e-4);
        &self.0[i.saturating_sub(1)].1
    }
}

/// Letak satu bagian tokoh di bidang lukisan. Semua jarak memakai satuan kanvas.
/// Gunakan titik yang sama untuk menempatkan gambar dan meneruskan kontak ke benda lain.
#[derive(Clone, Copy, Debug)]
pub struct Sendi {
    /// Titik tumpu di dalam gambar, dihitung dari kiri atas.
    pub poros: (f32, f32),
    /// Posisi poros di lukisan sebelum kamera.
    pub posisi: (f32, f32),
    /// Putaran searah jarum jam dalam derajat.
    pub sudut: f32,
    pub skala: f32,
}

impl Sendi {
    /// Posisi titik lokal, misalnya ujung telunjuk, setelah putaran dan skala.
    pub fn titik(self, lokal: (f32, f32)) -> (f32, f32) {
        let (s, c) = self.sudut.to_radians().sin_cos();
        let x = (lokal.0 - self.poros.0) * self.skala;
        let y = (lokal.1 - self.poros.1) * self.skala;
        (self.posisi.0 + c * x - s * y, self.posisi.1 + s * x + c * y)
    }

    /// Transformasi untuk gambar lokal. Kamera dan paralaks diterapkan sekali di luar sendi.
    pub fn letak(self, panggung: &crate::Panggung, dalam: f32) -> String {
        let (x, y) = self.titik((0., 0.));
        let layar = panggung.letak(x, y, dalam);
        format!("{layar} rotate({}) scale({})", self.sudut, self.skala)
    }
}

/// Satu lengkungan. Gambar berputar berangsur dari `poros` ke arah `ujung`, dalam piksel gambar.
#[derive(Debug, Clone, Copy)]
pub struct Tekuk {
    pub poros: (f32, f32),
    pub ujung: (f32, f32),
    /// Derajat, searah jarum jam. Jaga di bawah 4; gerak lebih besar memakai pose baru.
    pub sudut: f32,
    /// Jarak tegak lurus dari sumbu yang masih ikut bergerak.
    pub lebar: f32,
}
#[derive(Debug)]
pub struct Lentur(Shader);
impl Default for Lentur {
    fn default() -> Self {
        Self::new()
    }
}
impl Lentur {
    pub fn new() -> Self {
        Self(Shader::sksl(include_str!("lentur.sksl")))
    }
    pub fn shader(&self) -> &Shader {
        &self.0
    }
    /// Gambar `nama` dengan paling banyak tiga lengkungan. `tf` menaruh sudut kiri atasnya.
    pub fn gambar<'a>(
        &self,
        f: &Frame,
        ctx: &FFramesContext<'a, '_>,
        nama: &str,
        tf: String,
        tekuk: &[Tekuk],
    ) -> Svgr<'a> {
        let Some(im) = ctx.get_image(nama) else {
            return Svgr::empty();
        };
        let (w, h) = (im.metadata.width as f32, im.metadata.height as f32);
        let ambil = |i: usize| {
            tekuk.get(i).copied().unwrap_or(Tekuk {
                poros: (0., 0.),
                ujung: (0., -1.),
                sudut: 0.,
                lebar: 1.,
            })
        };
        let (a, b, c) = (ambil(0), ambil(1), ambil(2));
        let mut u = ShaderUniforms::new()
            .float2("uUkuran", w, h)
            .image("uGambar", im);
        for (n, k) in [("uA", a), ("uB", b), ("uC", c)] {
            u = u.float4(n, k.poros.0, k.poros.1, k.ujung.0, k.ujung.1);
        }
        let l = self.0.draw(
            f,
            u.float3(
                "uSudut",
                a.sudut.to_radians(),
                b.sudut.to_radians(),
                c.sudut.to_radians(),
            )
            .float3("uLebar", a.lebar, b.lebar, c.lebar),
        );
        svgr!(<g transform={tf}><image href={l.href()} x="0" y="0" width={w / SKALA} height={h / SKALA} /></g>)
    }
}
/// Tutup kelopak pada detik `t`: 0 terbuka, 0,5 setengah, 1 tertutup. Jarak kedipan 2,4 sampai 5,2 detik.
pub fn kedip(t: f32, benih: usize) -> f32 {
    let mut a = 0.8 + acak(benih, 3) * 2.;
    let mut i = 0;
    while a <= t {
        match t - a {
            x if x < 0.084 => return 0.5,
            x if x < 0.167 => return 1.,
            x if x < 0.25 => return 0.5,
            _ => {}
        }
        i += 1;
        a += 2.4 + 2.8 * acak(benih, 10 + i);
    }
    0.
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn titik_kontak_mengikuti_putaran_lalu_kamera() {
        let tangan = Sendi {
            poros: (20., 30.),
            posisi: (810., 430.),
            skala: 2.,
            sudut: 90.,
        };
        assert_eq!(tangan.titik(tangan.poros), tangan.posisi);
        let kontak = tangan.titik((45., 40.));
        assert_eq!(kontak, (790., 480.));
        let kamera = crate::Kamera::bidik(kontak, (540., 250.), 1.25);
        let p = crate::Panggung::new(kamera, (960., 540.));
        assert_eq!(p.titik(kontak.0, kontak.1, 1.), (540., 250., 1.25));
    }
    #[test]
    fn urutan_memilih_pose() {
        let u = Urutan::new(r#"[[0,"a"],[0.5,"b"],[1,"c"]]"#).unwrap();
        assert_eq!(
            (u.pada(0.), u.pada(0.49), u.pada(0.5), u.pada(9.)),
            ("a", "a", "b", "c")
        );
        assert!(Urutan::new("[]").is_err() && Urutan::new(r#"[[1,"a"],[0,"b"]]"#).is_err());
    }
    #[test]
    fn kedipan_jarang_dan_singkat() {
        let n = (0..24 * 60)
            .filter(|i| kedip(*i as f32 / 24., 4) == 1.)
            .count();
        assert!(
            (20..=60).contains(&n),
            "{n} bingkai tertutup dalam satu menit"
        );
    }
}
