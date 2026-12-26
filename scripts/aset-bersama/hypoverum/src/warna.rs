//! Colors shared by every drawing of the profile.

/// Outline of the character and of things close to the camera.
pub const GARIS: &str = "#38251d";
pub const KULIT: &str = "#fefdfd";
pub const KULIT_TEDUH: &str = "#b9acab";
/// Caption word that carries the point.
pub const MERAH: &str = "#f01414";

fn olah(warna: u32, f: impl Fn(usize, f32) -> f32) -> String {
    let k: [u8; 3] =
        std::array::from_fn(|i| f(i, ((warna >> (16 - 8 * i)) & 255) as f32).clamp(0., 255.) as u8);
    format!("#{:02x}{:02x}{:02x}", k[0], k[1], k[2])
}
pub fn hex(warna: u32) -> String {
    olah(warna, |_, v| v)
}
/// The shade of a color: darker and a little cooler.
pub fn teduh(warna: u32) -> String {
    olah(warna, |i, v| v * [0.70, 0.71, 0.80][i])
}
/// The lit edge of a color.
pub fn terang(warna: u32) -> String {
    olah(warna, |i, v| v + (255. - v) * [0.32, 0.30, 0.24][i])
}
