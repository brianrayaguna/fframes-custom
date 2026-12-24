//! Penempatan bunyi pada frame, 30 fps.
use crate::gerak::ease;
use fframes::{AudioTimestamp::*, AudioTrack};

/// Letakkan aksen berkas pada `frame`. `accent`: jarak aksen dari awal berkas, dalam detik.
pub fn hit(file: &'static str, frame: f32, accent: f32, gain: f32) -> AudioTrack<'static> {
    let start = frame / 30. - accent;
    let track = AudioTrack::new(file, Second(start.max(0.))..Eof).gain_db(gain);
    if start < 0. {
        track.offset(-start)
    } else {
        track
    }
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
                .rate(low + (high - low) * k)
                .gain_db(gain + 2. * k)
        })
        .collect()
}
/// Suasana tempat dari frame `a` sampai `b`. Berkas harus sepanjang adegannya.
pub fn place(file: &'static str, a: f32, b: f32, gain: f32) -> AudioTrack<'static> {
    AudioTrack::new(file, Second(a / 30.)..Second(b / 30.))
        .gain_db(gain)
        .fade_in(0.25)
        .fade_out(0.35)
}
