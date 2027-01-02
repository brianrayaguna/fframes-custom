//! Kurva waktu. Semua fungsi memakai detik.

/// Halus di kedua ujung: 0 sebelum `a`, 1 sesudah `b`.
pub fn halus(a: f32, b: f32, t: f32) -> f32 {
    let x = ((t - a) / (b - a)).clamp(0., 1.);
    x * x * x * (x * (x * 6. - 15.) + 10.)
}
/// Cepat di awal lalu melambat.
pub fn keluar(a: f32, b: f32, t: f32) -> f32 {
    1. - (1. - ((t - a) / (b - a)).clamp(0., 1.)).powi(3)
}
/// Melambat sampai hampir berhenti tanpa pernah diam. Cocok untuk kamera yang menahan gambar.
pub fn melambat(a: f32, lama: f32, sisa: f32, t: f32) -> f32 {
    let x = ((t - a) / lama).max(0.);
    (1. - (-4. * x).exp()) * (1. - sisa) + sisa * x.min(4.)
}
pub fn antara(a: f32, b: f32, x: f32) -> f32 {
    a + (b - a) * x
}
/// Muncul membal: 0 sebelum `a`, melewati 1 sedikit, lalu tenang di 1.
pub fn membal(a: f32, t: f32) -> f32 {
    let x = t - a;
    if x <= 0. {
        0.
    } else {
        1. - (-x * 9.).exp() * (x * 15.).cos()
    }
}
/// Napas pelan antara -1 dan 1. `benih` membuat tiap tokoh bernapas pada waktu berbeda.
pub fn napas(t: f32, benih: usize) -> f32 {
    (t * (1.5 + acak(benih, 1) * 0.5) + acak(benih, 2) * std::f32::consts::TAU).sin()
}
/// Angka acak tetap 0..1.
pub fn acak(i: usize, j: usize) -> f32 {
    let x = ((i * 127 + j * 311 + 17) as f32 * 12.9898).sin() * 43_758.547;
    x - x.floor()
}

/// Nilai pada satu waktu, misalnya posisi kamera.
#[derive(Debug, Clone, Copy)]
pub struct Kunci<const N: usize> {
    pub t: f32,
    pub v: [f32; N],
}
impl<const N: usize> Kunci<N> {
    pub const fn new(t: f32, v: [f32; N]) -> Self {
        Self { t, v }
    }
    /// Lengkung mulus lewat semua kunci tanpa berhenti di tengah (Hermite, laju di ujung nol).
    pub fn pada(k: &[Self], t: f32) -> [f32; N] {
        let (Some(a), Some(z)) = (k.first(), k.last()) else {
            return [0.; N];
        };
        if t <= a.t {
            return a.v;
        }
        if t >= z.t {
            return z.v;
        }
        let i = k.iter().rposition(|q| q.t <= t).unwrap_or(0);
        let (p, q) = (k[i], k[i + 1]);
        let d = q.t - p.t;
        let u = (t - p.t) / d;
        // Laju di tiap kunci dibatasi supaya kamera tidak melampaui tujuan.
        let laju = |j: usize, n: usize| -> f32 {
            if j == 0 || j + 1 == k.len() {
                return 0.;
            }
            let (a, b) = (
                (k[j].v[n] - k[j - 1].v[n]) / (k[j].t - k[j - 1].t),
                (k[j + 1].v[n] - k[j].v[n]) / (k[j + 1].t - k[j].t),
            );
            if a * b <= 0. {
                0.
            } else {
                2. * a * b / (a + b)
            }
        };
        std::array::from_fn(|n| {
            let (m0, m1) = (laju(i, n) * d, laju(i + 1, n) * d);
            let (u2, u3) = (u * u, u * u * u);
            (2. * u3 - 3. * u2 + 1.) * p.v[n]
                + (u3 - 2. * u2 + u) * m0
                + (3. * u2 - 2. * u3) * q.v[n]
                + (u3 - u2) * m1
        })
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn kurva_mulai_dan_berakhir_tepat() {
        for f in [halus, keluar] {
            assert_eq!(f(1., 2., 0.5), 0.);
            assert!((f(1., 2., 2.5) - 1.).abs() < 1e-5);
        }
        assert_eq!(membal(1., 0.9), 0.);
        assert!((membal(1., 3.) - 1.).abs() < 0.01);
    }
    #[test]
    fn kunci_tepat_dan_tidak_melampaui() {
        let k = [
            Kunci::new(0., [0.]),
            Kunci::new(2., [100.]),
            Kunci::new(3., [300.]),
        ];
        assert_eq!(Kunci::pada(&k, -1.), [0.]);
        assert!((Kunci::pada(&k, 2.)[0] - 100.).abs() < 1e-3);
        let mut lama = 0.;
        for i in 0..=300 {
            let v = Kunci::pada(&k, i as f32 / 100.)[0];
            assert!(v >= lama - 1e-3 && v <= 300.001);
            lama = v;
        }
    }
}
