//! Lukisan di `film/`, dimuat saat pertama dipakai, dan letaknya dari `daftar.rs`.
use crate::{Panggung, gambar};
use fframes::{
    AudioData, FFramesContext, FontSource, MediaProvider, Svgr, media, usvgr::PreloadedImageData,
};
use std::{
    collections::HashMap,
    path::{Path, PathBuf},
    sync::{Arc, OnceLock},
};

/// Cara sebuah lukisan mengikuti kamera.
#[derive(Debug, Clone, Copy, PartialEq)]
pub enum Dalam {
    /// 1 ikut tokoh, 0 diam, di atas 1 lebih dekat ke lensa.
    Rata(f32),
    /// Lantai atau laut. Lihat [`Panggung::letak_tanah`].
    Tanah { cakrawala: f32, tapak: f32 },
}

/// Satu PNG dan letaknya di kanvas. Ditulis oleh `alat/gambar.sh` ke `src/daftar.rs`.
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Lukisan {
    pub berkas: &'static str,
    pub x: f32,
    pub y: f32,
    pub dalam: Dalam,
}

/// Lukisan yang tampil pada frame lokal. `urut` berisi frame mulai setiap pose, menurut urutan waktu.
pub fn pose_pada(urut: &[(usize, Lukisan)], lokal: usize) -> Lukisan {
    urut[urut.partition_point(|x| x.0 <= lokal).saturating_sub(1)].1
}

impl Panggung {
    /// Pasang lukisan pada kedalamannya.
    pub fn lukisan<'a>(&self, ctx: &FFramesContext<'a, '_>, l: Lukisan) -> Svgr<'a> {
        self.lukisan_geser(ctx, l, (0., 0.))
    }

    /// Seperti [`Panggung::lukisan`], dengan geseran sendiri, misalnya awan atau kapal yang berjalan.
    pub fn lukisan_geser<'a>(
        &self,
        ctx: &FFramesContext<'a, '_>,
        l: Lukisan,
        (dx, dy): (f32, f32),
    ) -> Svgr<'a> {
        let (x, y) = (l.x + dx, l.y + dy);
        match l.dalam {
            Dalam::Rata(d) => self.gambar(ctx, l.berkas, x, y, d),
            Dalam::Tanah { cakrawala, tapak } => {
                gambar(ctx, l.berkas, self.letak_tanah(x, y, cakrawala, tapak), 1.)
            }
        }
    }
}

/// Folder PNG yang diurai saat pertama dipakai. Film panjang memiliki ratusan lukisan, dan satu lukisan
/// selebar layar memakai sekitar 15 MB sesudah diurai. Render per potongan hanya memuat yang tampil.
#[derive(Debug)]
pub struct Film(HashMap<String, (PathBuf, OnceLock<Option<media::ImageData<'static>>>)>);

impl Film {
    /// Daftarkan semua PNG di folder tanpa menguraikannya.
    pub fn buka(folder: impl AsRef<Path>) -> std::io::Result<Self> {
        let mut isi = HashMap::new();
        for x in std::fs::read_dir(folder)? {
            let p = x?.path();
            if p.extension().is_some_and(|e| e == "png")
                && let Some(n) = p.file_name().and_then(|n| n.to_str())
            {
                isi.insert(n.to_owned(), (p.clone(), OnceLock::new()));
            }
        }
        Ok(Self(isi))
    }

    /// Gambar yang hilang tampil kosong tanpa pesan, jadi panggil ini sebelum render.
    pub fn periksa(&self, daftar: &[Lukisan]) -> Result<(), String> {
        let hilang: Vec<_> = daftar
            .iter()
            .map(|l| l.berkas)
            .filter(|n| !self.0.contains_key(*n))
            .collect();
        if hilang.is_empty() {
            Ok(())
        } else {
            Err(format!("PNG hilang di film/: {}", hilang.join(", ")))
        }
    }

    /// Jumlah gambar yang sudah diurai ke memori.
    pub fn terurai(&self) -> usize {
        self.0.values().filter(|x| x.1.get().is_some()).count()
    }
}

fn urai(nama: &str, p: &Path) -> Option<media::ImageData<'static>> {
    let hasil = std::fs::read(p)
        .map_err(|e| e.to_string())
        .and_then(|b| media::decode_image(nama, &b).map_err(|e| format!("{e:?}")));
    match hasil {
        Ok(im) => {
            let metadata = media::ImageMetadata {
                width: im.width,
                height: im.height,
            };
            Some(media::ImageData::new_from_raw_data(
                Arc::new(im),
                nama.to_owned(),
                metadata,
            ))
        }
        Err(e) => {
            fframes::log::error!("{}: {e}", p.display());
            None
        }
    }
}

impl<'a> MediaProvider<'a> for Film {
    fn resolve_image(&'a self, nama: &str) -> Option<&'a media::ImageData<'a>> {
        let (p, isi) = self.0.get(nama)?;
        isi.get_or_init(|| urai(nama, p)).as_ref()
    }
    fn resolve_audio(&'a self, _: &str) -> Option<&'a AudioData<'a>> {
        None
    }
    fn resolve_subtitles(&'a self, _: &str) -> Option<&'a media::Subtitles> {
        None
    }
    fn resolve_video(&'a self, _: &str) -> Option<&'a media::VideoMedia> {
        None
    }
    fn populate_font_source(&'a self, _: &mut dyn FontSource) {}
    fn populate_image_source(&'a self, _: &mut HashMap<String, Arc<PreloadedImageData>>) {}
}

#[cfg(test)]
mod tests {
    use super::*;

    const fn l(berkas: &'static str) -> Lukisan {
        Lukisan {
            berkas,
            x: 0.,
            y: 0.,
            dalam: Dalam::Rata(1.),
        }
    }

    #[test]
    fn pose_ditahan_sampai_pose_berikutnya() {
        let u = [(0, l("a")), (9, l("b")), (11, l("c"))];
        let n = |f| pose_pada(&u, f).berkas;
        assert_eq!((n(0), n(8), n(9), n(10), n(99)), ("a", "a", "b", "b", "c"));
    }

    #[test]
    fn gambar_diurai_saat_dipakai_dan_yang_hilang_dilaporkan() {
        let dir = std::env::temp_dir().join(format!("inverium-film-{}", std::process::id()));
        std::fs::create_dir_all(&dir).unwrap();
        // PNG 1 x 1 merah.
        let png = [
            0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 0, 0, 0, 0x0d, 0x49, 0x48, 0x44, 0x52,
            0, 0, 0, 1, 0, 0, 0, 1, 8, 2, 0, 0, 0, 0x90, 0x77, 0x53, 0xde, 0, 0, 0, 0x0c, 0x49,
            0x44, 0x41, 0x54, 0x78, 0x9c, 0x63, 0xf8, 0xcf, 0xc0, 0, 0, 3, 1, 1, 0, 0xc9, 0xfe,
            0x92, 0xef, 0, 0, 0, 0, 0x49, 0x45, 0x4e, 0x44, 0xae, 0x42, 0x60, 0x82,
        ];
        std::fs::write(dir.join("ada.png"), png).unwrap();
        std::fs::write(dir.join("rusak.png"), b"bukan png").unwrap();
        let f = Film::buka(&dir).unwrap();
        std::fs::remove_file(dir.join("rusak.png")).unwrap();
        assert_eq!(f.terurai(), 0);
        assert_eq!(f.resolve_image("ada.png").unwrap().metadata.width, 1);
        assert_eq!(f.terurai(), 1);
        assert!(f.resolve_image("rusak.png").is_none());
        assert!(f.periksa(&[l("ada.png")]).is_ok());
        assert!(
            f.periksa(&[l("ada.png"), l("x.png")])
                .unwrap_err()
                .contains("x.png")
        );
        std::fs::remove_dir_all(&dir).unwrap();
    }
}
