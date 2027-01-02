// Dibuat dari profil.json. Jalankan python3 scripts/aset-bersama/kontrak.py setelah menyuntingnya.
/// Profil produksi untuk episode bernarasi.
#[derive(Clone, Copy)]
pub enum Profil {
    Flofarana,
    Geoverum,
    Hypoverum,
    Inverium,
}

impl Profil {
    /// Jumlah frame per detik.
    pub const fn fps(self) -> usize {
        match self {
            Self::Flofarana => 30,
            Self::Geoverum => 30,
            Self::Hypoverum => 60,
            Self::Inverium => 24,
        }
    }
    /// Kenyaringan narasi sebelum dicampur.
    pub const fn narasi_lufs(self) -> f32 {
        match self {
            Self::Flofarana => -14.8,
            Self::Geoverum => -15.5,
            Self::Hypoverum => -15.5,
            Self::Inverium => -16.5,
        }
    }
}
