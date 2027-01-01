//! Sambungan antarbidikan di ruang 3D. Kamera mempercepat di akhir bidikan, lalu meneruskan
//! arah yang sama di awal bidikan berikutnya. Potongan tanpa cara masuk tetap langsung.
use crate::tinta::{Rupa, busa_air, smin};
use fframes::three_d::*;
use std::sync::Arc;

/// Cara masuk ke sebuah bidikan.
#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Cara {
    /// Meluncur maju menembus sasaran.
    Maju,
    /// Ditarik mundur keluar dari ruang.
    Mundur,
    /// Mengibas pandangan dalam derajat: kanan positif, atas positif.
    Kibas(f32, f32),
    /// Berputar pada sumbu lensa.
    Putar,
    /// Gumpalan awan, debu atau asap menutup lensa.
    Tutup { warna: u32, arah: Arah },
}

/// Arah kamera saat menembus gumpalan.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Arah {
    Naik,
    Turun,
    Samping,
}
impl Arah {
    fn tegak(self) -> f32 {
        match self {
            Arah::Naik => 1.,
            Arah::Turun => -1.,
            Arah::Samping => 0.,
        }
    }
}

/// Lama percepatan di akhir bidikan, detik.
pub const KELUAR: f32 = 0.20;
/// Lama perlambatan di awal bidikan, detik.
pub const MASUK: f32 = 0.30;
/// Lama gumpalan melintas di tiap sisi potongan, detik.
pub const LINTAS: f32 = 0.30;

/// Daftar sambungan untuk satu video.
#[derive(Clone)]
pub struct Sambungan {
    mulai: Vec<f32>,
    akhir: f32,
    cara: Vec<Option<Cara>>,
    ulang: Option<Cara>,
    gumpal: Arc<Geometry>,
}
impl std::fmt::Debug for Sambungan {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.debug_struct("Sambungan")
            .field("mulai", &self.mulai)
            .field("cara", &self.cara)
            .finish_non_exhaustive()
    }
}

impl Sambungan {
    /// `mulai` berisi awal tiap bidikan dan `akhir` lama video, dalam detik.
    /// `tabel` berisi nomor bidikan yang dimasuki beserta caranya.
    ///
    /// # Panics
    /// Jika `mulai` tidak urut, atau `tabel` memuat bidikan 0, bidikan yang tidak ada,
    /// atau bidikan yang sama dua kali.
    pub fn new(mulai: &[f32], akhir: f32, tabel: &[(usize, Cara)]) -> Self {
        assert!(
            mulai.windows(2).all(|w| w[0] < w[1]) && mulai.last().is_some_and(|a| *a < akhir),
            "awal bidikan harus urut dan lebih kecil daripada lama video"
        );
        let mut cara = vec![None; mulai.len()];
        for &(n, c) in tabel {
            assert!(n > 0 && n < mulai.len(), "bidikan {n} tidak punya potongan");
            assert!(
                cara[n].replace(c).is_none(),
                "bidikan {n} tercatat dua kali"
            );
        }
        Self {
            mulai: mulai.to_vec(),
            akhir,
            cara,
            ulang: None,
            gumpal: Arc::new(gumpal()),
        }
    }
    /// Sambungkan akhir video ke awalnya untuk putaran ulang.
    pub fn ulang(mut self, c: Cara) -> Self {
        self.ulang = Some(c);
        self
    }
    /// Banyaknya potongan yang disambung dan yang langsung.
    pub fn hitung(&self) -> (usize, usize) {
        let n = self.cara.iter().flatten().count();
        (n, self.mulai.len() - 1 - n)
    }
    /// Terapkan pada bidikan `n` saat `t` detik video. `rasio` adalah lebar dibagi tinggi.
    /// Nilai kembali 1 saat judul boleh tampil penuh dan 0 saat judul harus hilang.
    pub fn terapkan(
        &self,
        n: usize,
        t: f32,
        rasio: f32,
        s: &mut Scene,
        cam: &mut Camera,
        r: &mut Rupa,
    ) -> f32 {
        let (Some(&mulai), Some(&masuk)) = (self.mulai.get(n), self.cara.get(n)) else {
            return 1.;
        };
        let masuk = if n == 0 { self.ulang } else { masuk };
        let keluar = match self.cara.get(n + 1) {
            Some(c) => *c,
            None => self.ulang,
        };
        let mut pudar = 1.;
        let u = (t - mulai).max(0.);
        if let Some(c) = masuk {
            if u < MASUK {
                let k = 1. - u / MASUK;
                gerak(cam, r, c, k.powi(3), k * k, 1.);
            }
            if let Cara::Tutup { warna, arah } = c
                && u < LINTAS
            {
                self.tutup(s, cam, r, rasio, warna, arah, u);
            }
        }
        let v = (t - self.mulai.get(n + 1).copied().unwrap_or(self.akhir)).min(0.);
        if let Some(c) = keluar {
            if v > -KELUAR {
                let k = 1. + v / KELUAR;
                gerak(cam, r, c, k.powi(3), k * k, -1.);
                pudar = 1. - k;
            }
            if let Cara::Tutup { warna, arah } = c
                && v > -LINTAS
            {
                self.tutup(s, cam, r, rasio, warna, arah, v);
                pudar = (-v / 0.18).min(1.);
            }
        }
        pudar
    }

    /// Gumpalan di ruang kamera. Menutup layar tepat saat `u` = 0.
    #[allow(clippy::too_many_arguments)]
    fn tutup(
        &self,
        s: &mut Scene,
        c: &Camera,
        r: &mut Rupa,
        rasio: f32,
        warna: u32,
        arah: Arah,
        u: f32,
    ) {
        let jauh = 0.9;
        let t = jauh * (c.fov.to_radians() * 0.5).tan();
        let maju = (c.target - c.position).normalize();
        let (ka, at) = (c.right(), c.up_vector());
        let k = u / LINTAS;
        let laju = k.signum() * (0.35 * k.abs() + 0.65 * k.abs().powi(2));
        // Satuan di sini setengah tinggi layar. Gumpalan berjari-jari sekitar 0,55.
        let (gx, gy) = (0.19, 0.25);
        let kolom = (2. * rasio / gx).ceil() as u32 + 2;
        let baris = 10_u32;
        let (px, py) = ((kolom - 1) as f32 * 0.5, (baris - 1) as f32 * 0.5);
        let naik = arah.tegak();
        // Kamera naik: awan turun di layar. Menyamping: gumpalan melaju ke kiri.
        let (sx, sy) = if naik == 0. {
            (-laju * (rasio + px * gx + 0.85), 0.)
        } else {
            (0., -laju * naik * (1. + py * gy + 0.75))
        };
        let isi = (0..kolom * baris)
            .map(|i| {
                let (m, n) = ((i % kolom) as f32, (i / kolom) as f32);
                let x = (m - px + 0.5 * (n % 2.) - 0.25) * gx + sx + rentang(i * 3, -0.06, 0.06);
                let y = (n - py) * gy + sy + rentang(i * 3 + 1, -0.07, 0.07);
                let p = c.position
                    + maju * (jauh + rentang(i * 3 + 2, 0., 0.16))
                    + (ka * x + at * y) * t;
                let b = t * rentang(i + 40, 0.50, 0.62);
                Mat4::from_scale_rotation_translation(
                    vec3(b, b * 0.72, b),
                    Quat::from_rotation_y(i as f32 * 1.7 + u),
                    p,
                )
            })
            .collect::<Vec<_>>();
        s.add(
            Node::instanced(self.gumpal.clone(), busa_air(warna), Instances::new(isi))
                .shadows(false, true),
        );
        // Cahaya kedua sisi bertemu di nada yang sama agar warna gumpalan tidak melompat.
        let w = (1. - k.abs()).clamp(0., 1.).powf(0.6);
        let l = |a: [f32; 3], b: [f32; 3]| std::array::from_fn(|i| a[i] + (b[i] - a[i]) * w);
        r.gelap = l(r.gelap, [0.52, 0.56, 0.68]);
        r.terang = l(r.terang, [1.03, 0.98, 0.88]);
        r.nada_gelap = l(r.nada_gelap, [0.42, 0.50, 0.60]);
        r.nada_terang = l(r.nada_terang, [1.02, 1.0, 0.96]);
        r.cerah += (1.04 - r.cerah) * w;
        r.kuat += (3.2 - r.kuat) * w;
        let sinar = (ka * -4. + at * 6. - maju * 5.).normalize();
        r.matahari = r.matahari.normalize().lerp(sinar, w) * 8.;
    }
}

fn putar_pandang(c: Camera, yaw: f32, naik: f32) -> Camera {
    let d = c.target - c.position;
    let q = Quat::from_axis_angle(c.right(), naik.to_radians())
        * Quat::from_rotation_y(-yaw.to_radians());
    let p = c.position;
    c.look_at(p + q * d)
}
/// Geser kamera sepanjang garis pandang sebesar `k` dari jarak ke sasaran.
fn jarak(mut c: Camera, k: f32, lebar: f32) -> Camera {
    let (p, g) = (c.position, c.target);
    c.fov += lebar;
    c.position(p.lerp(g, k)).look_at(g + (g - p) * 0.05)
}
/// `k` 0..1 kekuatan sambungan. `sisi` -1 untuk keluar dan 1 untuk masuk.
fn gerak(cam: &mut Camera, r: &mut Rupa, cara: Cara, k: f32, laju: f32, sisi: f32) {
    let c = *cam;
    let keluar = sisi < 0.;
    match cara {
        Cara::Maju => {
            *cam = if keluar {
                jarak(c, 0.70 * k, 10. * k)
            } else {
                jarak(c, -0.22 * k, 16. * k)
            };
            r.gerak[2] += 0.16 * laju;
        }
        Cara::Mundur => {
            *cam = if keluar {
                jarak(c, -0.35 * k, 14. * k)
            } else {
                jarak(c, 0.62 * k, 8. * k)
            };
            r.gerak[2] += 0.14 * laju;
        }
        Cara::Kibas(a, b) => {
            *cam = putar_pandang(c, -sisi * a * k, -sisi * b * k);
            r.gerak[0] += a * 5.5 * laju;
            r.gerak[1] += b * 6.5 * laju;
        }
        Cara::Putar => {
            cam.roll -= sisi * 1.5 * k;
            r.gerak[2] += 0.05 * laju;
        }
        Cara::Tutup { arah, .. } => {
            let naik = arah.tegak();
            let yaw = if naik == 0. { -sisi * 7. * k } else { 0. };
            *cam = putar_pandang(c, yaw, -sisi * 12. * naik * k);
            r.gerak[1] += 45. * naik * laju;
            r.gerak[0] += if naik == 0. { 45. * laju } else { 0. };
        }
    }
}

fn rentang(n: u32, a: f32, b: f32) -> f32 {
    let mut x = n.wrapping_mul(0x9E37_79B9) ^ 0x5bd1_e995;
    x ^= x >> 15;
    x = x.wrapping_mul(0x85eb_ca6b);
    x ^= x >> 13;
    a + (b - a) * (x as f32 / u32::MAX as f32)
}
/// Gumpalan dari tonjolan bulat yang menyatu, tanpa garis tinta di lipatannya.
fn gumpal() -> Geometry {
    let arah: Vec<(Vec3, f32)> = (0..11)
        .map(|i| {
            let y = 1. - (i as f32 + 0.5) / 5.5;
            let a = i as f32 * 2.4 + 1.;
            let r = (1. - y * y).sqrt();
            (
                vec3(a.cos() * r, y, a.sin() * r),
                rentang(40 + i, 0.24, 0.42),
            )
        })
        .collect();
    Geometry::icosahedron(0.5, 9)
        .smooth(180.)
        .deform(move |p, _, _| {
            let n = p.normalize();
            let mut d = 0.30_f32;
            for (a, r) in &arah {
                let c = n.dot(*a) * 0.30;
                let q = r * r * 0.42 - (0.09 - c * c);
                if q > 0. && c > 0. {
                    d = -smin(-d, -(c + q.sqrt()), 0.035);
                }
            }
            n * d
        })
}

#[cfg(test)]
mod tests {
    use super::*;

    const MULAI: [f32; 3] = [0., 2., 5.];
    fn uji(cara: Cara, n: usize, t: f32, rasio: f32) -> (Scene, Camera, Rupa, f32) {
        let j = Sambungan::new(&MULAI, 8., &[(1, cara)]);
        let mut s = Scene::new().background(Background::Transparent);
        let mut c = Camera::perspective(40.).look_at(vec3(0., 1., 0.));
        let mut r = Rupa::siang();
        let p = j.terapkan(n, t, rasio, &mut s, &mut c, &mut r);
        (s, c, r, p)
    }
    const TUTUP: Cara = Cara::Tutup {
        warna: 0xffffff,
        arah: Arah::Samping,
    };

    #[test]
    fn tengah_bidikan_dan_potongan_langsung_tidak_berubah() {
        let asli = Camera::perspective(40.).look_at(vec3(0., 1., 0.));
        for (n, t) in [(0, 1.), (1, 3.5), (1, 4.99), (2, 5.), (2, 7.99)] {
            let (_, c, r, p) = uji(Cara::Maju, n, t, 0.5625);
            assert_eq!(
                (c.position, c.target, c.fov),
                (asli.position, asli.target, asli.fov)
            );
            assert_eq!((r.gerak, p), ([0.; 3], 1.));
        }
    }

    #[test]
    fn arah_gerak_berlanjut_melewati_potongan() {
        // Pandangan menoleh ke kanan di kedua sisi potongan.
        let x = |n, t| {
            let (_, c, ..) = uji(Cara::Kibas(30., 0.), n, t, 0.5625);
            (c.target - c.position).normalize().x
        };
        assert!(x(0, 1.99) > x(0, 1.90) && x(1, 2.10) > x(1, 2.01));
        // Maju: kamera terus mendekati sasaran.
        let z = |n, t| uji(Cara::Maju, n, t, 0.5625).1.position.z;
        assert!(z(0, 1.99) < z(0, 1.90) && z(1, 2.10) < z(1, 2.01));
    }

    fn tertutup(cara: Cara, n: usize, t: f32, rasio: f32) -> f32 {
        let (w, h) = ((240. * rasio) as u32, 240);
        let (s, c, ..) = uji(cara, n, t, rasio);
        let g = Renderer::new(w, h).cpu().render_pixels(&s, &c);
        let (px, _) = g.rgba.as_chunks::<4>();
        px.iter().filter(|p| p[3] > 250).count() as f32 / px.len() as f32
    }

    #[test]
    fn gumpalan_menutup_layar_tepat_saat_potong() {
        for rasio in [9. / 16., 16. / 9.] {
            for arah in [Arah::Naik, Arah::Turun, Arah::Samping] {
                let cara = Cara::Tutup {
                    warna: 0xffffff,
                    arah,
                };
                for (n, t) in [(0, 1.9999), (1, 2.)] {
                    let k = tertutup(cara, n, t, rasio);
                    assert!(k > 0.999, "{arah:?} {rasio} tertutup {k}");
                }
                for (n, t) in [(0, 2. - LINTAS + 0.001), (1, 2. + LINTAS - 0.001)] {
                    let k = tertutup(cara, n, t, rasio);
                    assert!(k < 0.01, "{arah:?} {rasio} tersisa {k}");
                }
            }
        }
    }

    #[test]
    fn judul_hilang_saat_potong() {
        for cara in [Cara::Maju, Cara::Putar, TUTUP] {
            assert!(uji(cara, 0, 1.9999, 0.5625).3 < 0.01);
        }
    }

    #[test]
    fn akhir_video_tersambung_ke_awal() {
        let j = Sambungan::new(&MULAI, 8., &[(1, TUTUP)]).ulang(Cara::Maju);
        assert_eq!(j.hitung(), (1, 1));
        for (n, t) in [(0, 0.), (2, 7.99)] {
            let (mut s, mut c, mut r) = (Scene::new(), Camera::perspective(40.), Rupa::siang());
            j.terapkan(n, t, 0.5625, &mut s, &mut c, &mut r);
            assert!(r.gerak[2] > 0.1);
        }
    }

    #[test]
    #[should_panic(expected = "tidak punya potongan")]
    fn bidikan_yang_tidak_ada_ditolak() {
        Sambungan::new(&MULAI, 8., &[(3, Cara::Maju)]);
    }
}
