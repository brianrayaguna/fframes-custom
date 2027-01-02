//! Pustaka gambar Inverium: panggung berlapis, pose tokoh yang dilukis utuh, rembesan tinta, label, dan penyatu warna.
//!
//! `README.md` menunjukkan cara memakainya di proyek. Semua ukuran memakai kanvas 1920 × 1080. Gambar PNG dari mesin kuas berukuran 4/3 kali kanvas.
mod adegan;
mod film;
mod gerak;
mod label;
mod panggung;
#[path = "../../profil.rs"]
pub mod profil;
mod tokoh;
mod warna;

pub use adegan::{Aksen, Arahan, FPS, Label, Rangkaian, Saat, Sambung, Tampilan};
pub use film::{Dalam, Film, Lukisan, pose_pada};
pub use gerak::{Kunci, acak, antara, halus, keluar, melambat, membal, napas};
pub use label::{judul, pita};
pub use panggung::{Kamera, Panggung, gambar, tegak};
pub use tokoh::{Lentur, Sendi, Tekuk, Urutan, kedip};
pub use warna::{Kuas, Nada, nada_pada};

/// Piksel gambar per satuan kanvas.
pub const SKALA: f32 = 4. / 3.;
