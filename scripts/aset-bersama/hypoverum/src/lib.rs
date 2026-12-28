//! Character, places, camera and captions of the Hypoverum profile, in 3D.
//! `README.md` shows how a project uses them.
pub mod benda;
pub mod bicara;
pub mod caption;
pub mod gerak;
pub mod judul;
pub mod kamera;
pub mod kostum;
pub mod kulit;
pub mod lapis;
pub mod papan;
pub mod rangka;
pub mod tempat;
pub mod tokoh;
pub mod wajah;
pub mod warna;

pub use benda::Benda;
pub use bicara::Suara;
pub use caption::Kata;
pub use gerak::{Gerak, Naskah};
pub use judul::{Judul, Letak};
pub use kamera::{Kamera, Kanvas, Peralihan};
pub use kostum::Kostum;
pub use tempat::Koleksi;
pub use tokoh::{Pegang, Tokoh};
