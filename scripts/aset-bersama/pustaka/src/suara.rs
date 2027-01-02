//! Campuran sesuai profil dan penempatan bunyi pada 30 fps.
#[path = "../../audio/produksi.rs"]
mod produksi;
pub use produksi::Profil;

use crate::gerak::ease;
use fframes::{AudioTimestamp::*, AudioTrack};

/// Letakkan aksen berkas pada `frame`. `accent`: jarak aksen dari awal berkas, dalam detik.
pub fn hit(file: &'static str, frame: f32, accent: f32, gain: f32) -> AudioTrack<'static> {
    AudioTrack::contact(file, frame / 30., accent, 1., 0.).gain_db(gain)
}
/// Bunyi hitungan untuk angka yang digerakkan `ease(f, a, b)`: `n - 1` ketukan pada bagian nilai
/// yang sama besar. Nada berjalan dari `low` ke `high`.
pub fn count(
    file: &'static str,
    (a, b): (f32, f32),
    n: usize,
    (low, high): (f32, f32),
    gain: f32,
) -> Vec<AudioTrack<'static>> {
    (1..n)
        .map(|i| {
            let k = i as f32 / n as f32;
            let (mut lo, mut hi) = (a, b);
            for _ in 0..24 {
                let mid = (lo + hi) / 2.;
                if ease(mid, a, b) < k {
                    lo = mid;
                } else {
                    hi = mid;
                }
            }
            AudioTrack::new(file, Second(lo / 30.)..Eof)
                .accent()
                .rate(low + (high - low) * k)
                .gain_db(gain + 2. * k)
        })
        .collect()
}
/// Suasana tempat dari frame `a` sampai `b`. Berkas harus sepanjang adegannya.
pub fn place(file: &'static str, a: f32, b: f32, gain: f32) -> AudioTrack<'static> {
    AudioTrack::new(file, Second(a / 30.)..Second(b / 30.))
        .ambience()
        .gain_db(gain)
        .fade_in(0.25)
        .fade_out(0.35)
}

#[cfg(test)]
mod tests {
    use super::*;
    use fframes::SoundRole;

    #[test]
    fn kontak_satu_detik_di_setiap_profil() {
        for (profil, frame) in [
            (Profil::Flofarana, 30),
            (Profil::Geoverum, 30),
            (Profil::Hypoverum, 60),
            (Profil::Inverium, 24),
        ] {
            let trek = profil.kontak("tap", frame, 0., 1., 0.);
            assert!(matches!(trek.range.start, Second(1.)));
        }
    }

    #[test]
    fn peran_dan_waktu_bunyi() {
        let tap = hit("tap", 3., 0.2, -5.);
        assert_eq!(tap.mix.role, SoundRole::Action);
        assert!((tap.mix.offset - 0.1).abs() < 1e-6);
        assert_eq!(place("room", 0., 90., -9.).mix.role, SoundRole::Ambience);
        let ticks = count("tick", (0., 30.), 2, (1., 2.), -8.);
        assert_eq!(ticks[0].mix.role, SoundRole::Accent);
    }
}
