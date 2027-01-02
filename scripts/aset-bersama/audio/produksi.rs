//! Titik awal produksi. Pasang pada trek sebelum pengaturan akhir per adegan.
//! Semua waktu caption memakai detik sumber narasi setelah penyuntingan tempo.
use fframes::{AudioTrack, Compressor, Ducking, media::CaptionTrack};

#[path = "../profil.rs"]
mod profil;
pub use profil::Profil;

impl Profil {
    /// Ratakan masukan sebelum kompresi agar ambang mengikuti kerasnya rekaman.
    /// Pasang ride, koreksi EQ dan de-esser yang diperlukan pada trek masukan.
    pub fn narasi<'a>(self, track: AudioTrack<'a>, kata: Option<&CaptionTrack>) -> AudioTrack<'a> {
        track
            .normalize_lufs(-20.)
            .compress(Compressor {
                threshold_db: -19.,
                ratio: 2.,
                attack: 0.008,
                release: 0.120,
                ..Default::default()
            })
            .normalize_lufs(self.narasi_lufs())
            .speech(kata)
    }

    /// Musik utuh. Sesuaikan aransemen sebelum menambah pengurangan frekuensi.
    pub fn musik(self, track: AudioTrack<'_>) -> AudioTrack<'_> {
        let jarak = 13.;
        self.bed(track.normalize_lufs(self.narasi_lufs() - jarak - self.duck().depth_db))
    }

    /// Gunakan gain bersama dari pengukuran versi utuh untuk menjaga rasio instrumen.
    pub fn instrumen(self, track: AudioTrack<'_>, gain_db: f32) -> AudioTrack<'_> {
        self.bed(track.gain_db(gain_db))
    }

    fn duck(self) -> Ducking {
        let (depth_db, release) = match self {
            Self::Geoverum => (-4., 0.55),
            Self::Flofarana => (-3., 0.4),
            Self::Hypoverum | Self::Inverium => (-4., 0.65),
        };
        Ducking {
            depth_db,
            attack: 0.15,
            hold: 0.15,
            release,
            merge_gap: 0.8,
        }
    }

    fn bed(self, track: AudioTrack<'_>) -> AudioTrack<'_> {
        track.music().duck(self.duck())
    }

    /// Lapisan suasana utama. Untuk lapisan tambahan, atur gain relatifnya.
    pub fn suasana(self, track: AudioTrack<'_>) -> AudioTrack<'_> {
        let jarak = match self {
            Self::Geoverum => 18.,
            Self::Flofarana => 20.,
            Self::Hypoverum | Self::Inverium => 19.,
        };
        track.ambience().normalize_lufs(self.narasi_lufs() - jarak)
    }

    /// Aksen sumber dan bagian yang dilewati dalam detik. Untuk FPS khusus
    /// gunakan `AudioTrack::contact` langsung dengan waktu kontak dalam detik.
    pub fn kontak(
        self,
        file: &str,
        frame: usize,
        aksen: f32,
        laju: f32,
        offset: f32,
    ) -> AudioTrack<'_> {
        AudioTrack::contact(file, frame as f32 / self.fps() as f32, aksen, laju, offset)
    }
}
