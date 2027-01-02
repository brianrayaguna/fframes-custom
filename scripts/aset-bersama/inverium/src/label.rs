//! Pita nama dan judul kuas.
use crate::{Kuas, SKALA, gambar, halus, keluar, membal};
use fframes::{FFramesContext, Frame, Svgr};

/// Pita nama terbuka dari tengah pada `masuk` dan menutup pada `pergi`. `c` adalah titik tengahnya.
#[allow(clippy::too_many_arguments)]
pub fn pita<'a>(
    ctx: &FFramesContext<'a, '_>,
    nama: &str,
    t: f32,
    masuk: f32,
    pergi: f32,
    c: (f32, f32),
    skala: f32,
    miring: f32,
) -> Svgr<'a> {
    let b = membal(masuk, t) * (1. - halus(pergi - 0.18, pergi, t));
    let Some(im) = ctx.get_image(nama).filter(|_| b > 0.02) else {
        return Svgr::empty();
    };
    let (w, h) = (
        im.metadata.width as f32 / SKALA,
        im.metadata.height as f32 / SKALA,
    );
    gambar(
        ctx,
        nama,
        format!(
            "translate({:.1},{:.1}) rotate({miring}) scale({:.3},{:.3}) translate({:.1},{:.1})",
            c.0,
            c.1 + (t * 1.7).sin() * 2.5,
            skala * b,
            skala * (0.55 + 0.45 * b),
            -w / 2.,
            -h / 2.
        ),
        1.,
    )
}
/// Judul tersapu dari kiri selama 0,9 detik, lalu memudar pada `pergi`. `c` adalah titik tengahnya.
#[allow(clippy::too_many_arguments)]
pub fn judul<'a>(
    kuas: &Kuas,
    f: &Frame,
    ctx: &FFramesContext<'a, '_>,
    id: &'static str,
    nama: &str,
    t: f32,
    masuk: f32,
    pergi: f32,
    c: (f32, f32),
    skala: f32,
) -> Svgr<'a> {
    let Some(im) = ctx.get_image(nama).filter(|_| t > masuk && t < pergi) else {
        return Svgr::empty();
    };
    let (w, h) = (
        im.metadata.width as f32 / SKALA * skala,
        im.metadata.height as f32 / SKALA * skala,
    );
    let (x, y) = (c.0 - w / 2., c.1 - h / 2.);
    let isi = gambar(
        ctx,
        nama,
        format!("translate({x:.1},{y:.1}) scale({skala})"),
        1. - halus(pergi - 0.5, pergi, t),
    );
    kuas.rembes(
        f,
        ctx,
        id,
        keluar(masuk, masuk + 0.9, t),
        (x + w * 0.1, c.1),
        (w * 0.9).hypot(h * 0.6),
        None,
        isi,
    )
}
