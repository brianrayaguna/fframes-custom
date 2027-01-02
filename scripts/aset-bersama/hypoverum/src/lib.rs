//! Panggung, gerak, judul, dan caption untuk gaya tinta profil Hypoverum.
//! `README.md` menunjukkan cara memakainya di proyek.
pub mod benda;
pub mod caption;
pub mod gerak;
#[cfg(feature = "judul")]
pub mod jar;
#[cfg(feature = "judul")]
pub mod judul;
pub mod panggung;
pub mod peralihan;
#[cfg(feature = "judul")]
pub mod sambung;
#[cfg(feature = "judul")]
pub mod tinta;
#[cfg(feature = "judul")]
pub mod tokoh3d;
pub mod wajah;

pub use caption::Kata;
#[cfg(feature = "judul")]
pub use judul::{Judul, Letak};
pub use panggung::{Dinding, Kam, Kanvas, Lantai, Lembar, Taruh};
pub use peralihan::Peralihan;
#[cfg(feature = "judul")]
pub use sambung::Sambungan;
