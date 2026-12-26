//! Mouth and gesture strength read from the narration itself.
use fframes::AudioData;

const LAJU: f32 = 100.;

/// Opening of the mouth over the whole recording. Build it once, for example in a
/// `OnceLock` on the video: `Suara::baca(ctx.get_audio("narasi.wav")?)`.
#[derive(Debug, Clone, Default)]
pub struct Suara {
    /// Opening and width, one entry per 10 ms.
    data: Vec<(f32, f32)>,
}
impl Suara {
    pub fn baca(audio: &AudioData<'_>) -> Self {
        let n = audio.duration_in_samples();
        Self::dari(
            audio.get_range(0..n).unwrap_or(&[]),
            audio.sample_rate() as f32,
        )
    }
    pub fn dari(sampel: &[f32], laju: f32) -> Self {
        let langkah = (laju / LAJU).max(1.);
        let n = (sampel.len() as f32 / langkah) as usize;
        let mentah: Vec<(f32, f32)> = (0..n)
            .map(|i| {
                let tengah = (i as f32 + 0.5) * langkah;
                let a = (tengah - langkah * 1.2).max(0.) as usize;
                let b = ((tengah + langkah * 1.2) as usize).min(sampel.len());
                let s = &sampel[a..b];
                let e = (s.iter().map(|v| v * v).sum::<f32>() / s.len().max(1) as f32).sqrt();
                let silang = s.windows(2).filter(|w| (w[0] < 0.) != (w[1] < 0.)).count() as f32;
                (e, silang / s.len().max(1) as f32 * laju / 2.)
            })
            .collect();
        let mut urut: Vec<f32> = mentah.iter().map(|m| m.0).collect();
        urut.sort_by(f32::total_cmp);
        let keras = urut.get(n * 93 / 100).copied().unwrap_or(0.).max(1e-4);
        let (mut buka, mut lebar) = (0_f32, 0.5_f32);
        let data = mentah
            .iter()
            .map(|(e, hz)| {
                // Hissing sounds keep the teeth together.
                let desis = ((hz - 2600.) / 2600.).clamp(0., 1.);
                let tuju =
                    ((e / keras - 0.07) / 0.93).clamp(0., 1.).powf(0.75) * (1. - 0.65 * desis);
                // Opens fast, closes slower.
                buka += (tuju - buka) * if tuju > buka { 0.55 } else { 0.30 };
                lebar += (((hz - 350.) / 1500.).clamp(0., 1.) - lebar) * 0.25;
                (buka, lebar)
            })
            .collect();
        Self { data }
    }
    /// Mouth at a second of the recording, for [`crate::Pose::bicara`].
    pub fn mulut(&self, detik: f32) -> Option<(f32, f32)> {
        if detik < 0. {
            return None;
        }
        // The mouth leads the sound a little.
        self.data.get(((detik + 0.03) * LAJU) as usize).copied()
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn mulut_ikut_suara() {
        let s: Vec<f32> = (0..48000)
            .map(|i| {
                if i < 24000 {
                    0.
                } else {
                    (i as f32 * 0.03).sin() * 0.5
                }
            })
            .collect();
        let m = Suara::dari(&s, 48000.);
        assert!(m.mulut(0.3).unwrap().0 < 0.02);
        assert!(m.mulut(0.8).unwrap().0 > 0.8);
        assert_eq!(m.mulut(-1.), None);
        assert_eq!(m.mulut(9.), None);
    }
}
