//! Lukisan panjang berlapis yang disusuri kamera.
use crate::{Kunci, SKALA};
use fframes::{FFramesContext, Svgr, svgr};

/// Gambar dengan titik kiri atas di (0,0) sebelum transformasi. Kosong jika berkas tidak ada.
pub fn gambar<'a>(ctx: &FFramesContext<'a, '_>, nama: &str, tf: String, tampak: f32) -> Svgr<'a> {
    if tampak <= 0.003 {
        return Svgr::empty();
    }
    let Some(im) = ctx.get_image(nama) else {
        return Svgr::empty();
    };
    let (w, h) = (
        im.metadata.width as f32 / SKALA,
        im.metadata.height as f32 / SKALA,
    );
    svgr!(<g transform={tf} opacity={tampak}><image href={im.href()} x="0" y="0" width={w} height={h} /></g>)
}

/// Titik pusat kamera pada lapisan tokoh dan perbesarannya.
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Kamera {
    pub x: f32,
    pub y: f32,
    pub zum: f32,
}
impl Kamera {
    /// Tempatkan satu titik lukisan di layar pada kedalaman 1. Zum harus positif.
    pub fn bidik(titik: (f32, f32), layar: (f32, f32), zum: f32) -> Self {
        Self {
            x: titik.0 - (layar.0 - 960.) / zum,
            y: titik.1 - (layar.1 - 540.) / zum,
            zum,
        }
    }

    /// Interpolasi transformasi layar agar sasaran tidak melengkung saat pan dan zum bersamaan.
    pub fn menuju(self, ke: Self, u: f32) -> Self {
        if u <= 0. {
            return self;
        }
        if u >= 1. {
            return ke;
        }
        let zum = crate::antara(self.zum, ke.zum, u);
        let geser = |a, b| crate::antara(a * self.zum, b * ke.zum, u) / zum;
        Self {
            x: geser(self.x, ke.x),
            y: geser(self.y, ke.y),
            zum,
        }
    }

    /// Kunci berisi [x, y, zum].
    pub fn pada(k: &[Kunci<3>], t: f32) -> Self {
        let [x, y, zum] = Kunci::pada(k, t);
        Self { x, y, zum }
    }
}

/// Menempatkan gambar menurut kedalamannya.
///
/// `dalam` 1 adalah lapisan tokoh, 0 tidak bergerak sama sekali (langit jauh), dan di atas 1 adalah latar depan.
/// Koordinat ditulis seperti terlihat saat kamera berada di `asal`, yaitu pusat bidikan pertama adegan.
#[derive(Debug, Clone, Copy)]
pub struct Panggung {
    pub kamera: Kamera,
    pub asal: (f32, f32),
}
impl Panggung {
    pub fn new(kamera: Kamera, asal: (f32, f32)) -> Self {
        Self { kamera, asal }
    }
    /// Sudut kiri atas dan kanan bawah yang harus tertutup lukisan pada kedalaman ini.
    pub fn bidang_terlihat(&self, dalam: f32) -> ((f32, f32), (f32, f32)) {
        let (x, y, z) = self.titik(0., 0., dalam);
        ((-x / z, -y / z), ((1920. - x) / z, (1080. - y) / z))
    }

    /// Posisi dan skala di layar untuk titik (x, y) pada kedalaman tertentu.
    pub fn titik(&self, x: f32, y: f32, dalam: f32) -> (f32, f32, f32) {
        let z = self.kamera.zum.powf(dalam);
        let (gx, gy) = (
            (self.kamera.x - self.asal.0) * dalam,
            (self.kamera.y - self.asal.1) * dalam,
        );
        (
            (x - gx - self.asal.0) * z + 960.,
            (y - gy - self.asal.1) * z + 540.,
            z,
        )
    }
    /// Transformasi SVG untuk isi yang titik asalnya diletakkan di (x, y).
    pub fn letak(&self, x: f32, y: f32, dalam: f32) -> String {
        let (sx, sy, z) = self.titik(x, y, dalam);
        format!("translate({sx:.2},{sy:.2}) scale({z:.5})")
    }
    pub fn gambar<'a>(
        &self,
        ctx: &FFramesContext<'a, '_>,
        nama: &str,
        x: f32,
        y: f32,
        dalam: f32,
    ) -> Svgr<'a> {
        self.gambar_skala(ctx, nama, x, y, dalam, 1.)
    }
    pub fn gambar_skala<'a>(
        &self,
        ctx: &FFramesContext<'a, '_>,
        nama: &str,
        x: f32,
        y: f32,
        dalam: f32,
        skala: f32,
    ) -> Svgr<'a> {
        let Some(im) = ctx.get_image(nama) else {
            return Svgr::empty();
        };
        let (sx, sy, z) = self.titik(x, y, dalam);
        let (w, h) = (
            im.metadata.width as f32 / SKALA * z * skala,
            im.metadata.height as f32 / SKALA * z * skala,
        );
        if sx > 1930. || sy > 1090. || sx + w < -10. || sy + h < -10. {
            return Svgr::empty(); // di luar layar
        }
        gambar(
            ctx,
            nama,
            format!("translate({sx:.2},{sy:.2}) scale({:.5})", z * skala),
            1.,
        )
    }

    /// Tanah atau laut yang membentang dari cakrawala ke kamera. Setiap baris bergeser menurut
    /// kedalamannya: diam di `cakrawala`, ikut tokoh di `tapak`. Rumah, orang dan bayangan pada
    /// kedalaman lain tetap menempel ke tanah. Untuk kamera yang bergeser mendatar dengan zum 1.
    pub fn letak_tanah(&self, x: f32, y: f32, cakrawala: f32, tapak: f32) -> String {
        let per_baris = (self.kamera.x - self.asal.0) / (tapak - cakrawala);
        let (dx, dy, _) = self.titik(0., 0., 0.);
        format!(
            "translate({dx:.2},{dy:.2}) matrix(1,0,{:.6},1,{:.3},0) translate({x:.2},{y:.2})",
            -per_baris,
            per_baris * cakrawala
        )
    }
}

/// Benda yang bergoyang dari pangkalnya, misalnya rumput. `goyang` dalam derajat.
pub fn tegak<'a>(
    ctx: &FFramesContext<'a, '_>,
    p: &Panggung,
    nama: &str,
    (x, y): (f32, f32),
    dalam: f32,
    goyang: f32,
) -> Svgr<'a> {
    let Some(im) = ctx.get_image(nama) else {
        return Svgr::empty();
    };
    let h = im.metadata.height as f32 / SKALA;
    gambar(
        ctx,
        nama,
        format!(
            "{} translate(0,{h:.1}) skewX({goyang:.3}) translate(0,{:.1})",
            p.letak(x, y, dalam),
            -h
        ),
        1.,
    )
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn paralaks_mengikuti_kedalaman() {
        let awal = Panggung::new(
            Kamera {
                x: 960.,
                y: 540.,
                zum: 1.,
            },
            (960., 540.),
        );
        assert_eq!(awal.titik(300., 200., 0.4), (300., 200., 1.));
        let p = Panggung::new(
            Kamera {
                x: 1060.,
                y: 540.,
                zum: 1.,
            },
            (960., 540.),
        );
        assert_eq!(p.titik(300., 200., 0.).0, 300.);
        assert_eq!(p.titik(300., 200., 1.).0, 200.);
        assert_eq!(p.titik(300., 200., 1.5).0, 150.);
    }
    #[test]
    fn tanah_bergeser_menurut_baris() {
        let k = Kamera {
            x: 1060.,
            y: 540.,
            zum: 1.,
        };
        // Geser 100 piksel, cakrawala 300, tapak 800: kemiringan -0,2 dan imbangan 60.
        assert_eq!(
            Panggung::new(k, (960., 540.)).letak_tanah(-480., 0., 300., 800.),
            "translate(0.00,0.00) matrix(1,0,-0.200000,1,60.000,0) translate(-480.00,0.00)"
        );
    }
}
