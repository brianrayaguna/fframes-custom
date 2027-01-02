//! Satu jadwal untuk lukisan, kamera, cahaya, tulisan dan kontak bunyi.
use fframes::{
    AudioTimestamp, AudioTrack, FFramesContext, Frame, MediaProvider, Svgr, media::CaptionTrack,
    svgr,
};

use crate::{Kamera, Kuas, Nada, Panggung, SKALA, gambar, halus};

/// Laju produksi Inverium. Semua nomor frame dihitung dari awal film.
pub const FPS: usize = crate::profil::Profil::Inverium.fps();

#[derive(Clone, Copy, Debug)]
pub enum Saat<'a> {
    Awal,
    /// Frame tetap dari awal film, untuk bagian tanpa ucapan.
    Frame(usize),
    /// Awal kata terakhir dalam frasa unik, termasuk frasa lintas cue.
    Kata(&'a str),
    /// Awal jeda tepat sebelum kata terakhir. Untuk hal yang boleh diketahui lebih dulu.
    Jeda(&'a str),
}

#[derive(Clone, Copy, Debug)]
pub enum Sambung {
    Potong(Kamera),
    /// Ganti isi sambil mempertahankan posisi kamera terakhir.
    Padan,
    /// Pusat dalam koordinat lukisan pada kedalaman 1.
    Rembes {
        pusat: (f32, f32),
        lama: usize,
    },
}

#[derive(Clone, Copy, Debug)]
pub struct Aksen<'a> {
    pub berkas: &'a str,
    /// Detik dari awal berkas sampai kontak.
    pub puncak: f32,
    /// Izinkan bunyi sebelum kontak. Matikan bila bunyi membocorkan jawaban.
    pub antisipasi: bool,
    pub gain_db: f32,
}

/// Label siap baca pada koordinat layar, di atas penyatu warna.
#[derive(Clone, Copy, Debug)]
pub struct Label<'a> {
    pub berkas: &'a str,
    pub kiri_atas: (f32, f32),
    /// Jumlah frame minimum dengan tulisan utuh setelah peralihan.
    pub baca: usize,
}

#[derive(Clone, Copy, Debug)]
pub struct Arahan<'a> {
    pub saat: Saat<'a>,
    /// Nama lukisan atau kunci untuk fungsi penggambar episode.
    pub isi: &'a str,
    pub sambung: Sambung,
    pub nada: Nada,
    /// Bergerak sesudah peralihan. Tanpa tujuan kamera diam.
    pub tujuan: Option<Kamera>,
    /// Frame diam tambahan sesudah kamera tiba, sebelum potongan berikutnya.
    pub tahan: usize,
    pub label: Option<Label<'a>>,
    pub aksen: Option<Aksen<'a>>,
}

impl<'a> Arahan<'a> {
    pub fn baru(saat: Saat<'a>, isi: &'a str, sambung: Sambung, nada: Nada) -> Self {
        Self {
            saat,
            isi,
            sambung,
            nada,
            tujuan: None,
            tahan: 0,
            label: None,
            aksen: None,
        }
    }
}

#[derive(Debug)]
struct Bidikan<'a> {
    arahan: Arahan<'a>,
    mulai: usize,
    lama: usize,
    rembes: usize,
    dari: Kamera,
    ke: Kamera,
}

#[derive(Debug)]
pub struct Rangkaian<'a> {
    daftar: Vec<Bidikan<'a>>,
    masuk: usize,
    panjang: usize,
}

/// Keadaan pada satu frame, termasuk pose terakhir yang ditahan di bawah tinta.
#[derive(Debug)]
pub struct Tampilan<'a> {
    pub isi: &'a str,
    pub lokal: usize,
    pub panggung: Panggung,
    pub nada: Nada,
    pub label: Option<Label<'a>>,
    pub bawah: Option<(&'a str, usize)>,
    pub maju: f32,
    pusat: (f32, f32),
}

fn bersih(s: &str) -> String {
    s.trim_matches(|c: char| !c.is_alphanumeric() && c != '%')
        .to_lowercase()
}

fn frame(t: f64) -> usize {
    (t * FPS as f64).ceil() as usize
}

fn batas_waktu(
    transkrip: &CaptionTrack,
    masuk: usize,
    panjang: usize,
    arahan: &[Arahan<'_>],
) -> Result<Vec<usize>, String> {
    let mut kata = Vec::new();
    let mut akhir = 0.;
    for cue in transkrip.cues() {
        if cue.words.is_empty() {
            return Err(format!("Perlu waktu per kata pada {:.3} dtk", cue.start));
        }
        for w in &cue.words {
            if w.start < akhir {
                return Err(format!("Kata tumpang tindih di {:?}", w.text));
            }
            kata.push((bersih(&w.text), frame(w.start), frame(akhir)));
            akhir = w.end;
        }
    }
    let perlu_kata = arahan
        .iter()
        .any(|a| matches!(a.saat, Saat::Kata(_) | Saat::Jeda(_)));
    if (kata.is_empty() && perlu_kata) || masuk >= panjang || frame(akhir) > panjang - masuk {
        return Err("Periksa isi transkrip, awal narasi dan durasi film".into());
    }
    if !matches!(arahan.first().map(|a| a.saat), Some(Saat::Awal)) {
        return Err("Mulai dengan Saat::Awal".into());
    }
    let waktu = |saat| {
        let frasa = match saat {
            Saat::Awal => return Ok(0),
            Saat::Frame(n) => return Ok(n),
            Saat::Kata(frasa) | Saat::Jeda(frasa) => frasa,
        };
        let cari: Vec<_> = frasa.split_whitespace().map(bersih).collect();
        if cari.is_empty() || cari.iter().any(String::is_empty) {
            return Err(format!("Pemicu kosong: {frasa:?}"));
        }
        let mut cocok = kata
            .windows(cari.len())
            .filter(|w| w.iter().zip(&cari).all(|(a, b)| a.0 == *b));
        let Some((_, awal, jeda)) = cocok.next().and_then(|w| w.last()) else {
            return Err(format!("Frasa tidak ditemukan: {frasa:?}"));
        };
        if cocok.next().is_some() {
            return Err(format!("Frasa berulang, tambahkan konteks: {frasa:?}"));
        }
        match saat {
            Saat::Jeda(_) if jeda >= awal => Err(format!("Tidak ada jeda sebelum {frasa:?}")),
            Saat::Jeda(_) => Ok(masuk + jeda),
            _ => Ok(masuk + awal),
        }
    };
    let mut batas = arahan
        .iter()
        .map(|a| waktu(a.saat))
        .collect::<Result<Vec<_>, _>>()?;
    batas.push(panjang);
    Ok(batas)
}

impl<'a> Bidikan<'a> {
    fn baru(
        a: Arahan<'a>,
        mulai: usize,
        akhir: usize,
        sebelumnya: Option<Kamera>,
    ) -> Result<Self, String> {
        let salah = |pesan: &str| format!("{} (F{}): {pesan}", a.isi, mulai);
        if mulai >= akhir || a.isi.trim().is_empty() {
            return Err(salah("Periksa isi dan urutan pemicu"));
        }
        let lama = akhir - mulai;
        let dari = match a.sambung {
            Sambung::Potong(k) => k,
            _ => sebelumnya.ok_or_else(|| salah("Tentukan kamera pertama dengan Potong"))?,
        };
        let ke = a.tujuan.unwrap_or(dari);
        if [dari, ke]
            .iter()
            .any(|k| !k.x.is_finite() || !k.y.is_finite() || !k.zum.is_finite() || k.zum <= 0.)
        {
            return Err(salah("Posisi atau zum kamera tidak sah"));
        }
        let mut rembes = 0;
        if let Sambung::Rembes { pusat, lama: n } = a.sambung {
            let (x, y, _) = Panggung::new(dari, (960., 540.)).titik(pusat.0, pusat.1, 1.);
            if !(2..=lama).contains(&n)
                || !(0.0..=1920.0).contains(&x)
                || !(0.0..=1080.0).contains(&y)
            {
                return Err(salah("Periksa durasi dan pusat rembesan di layar"));
            }
            rembes = n;
        }
        if a.tahan > lama - rembes || (ke != dari && lama - rembes - a.tahan < 2) {
            return Err(salah("Tidak ada waktu untuk gerak kamera"));
        }
        if let Some(l) = a.label
            && (l.berkas.is_empty() || l.baca == 0 || l.baca > lama - rembes)
        {
            return Err(salah(
                "Periksa berkas label dan waktu baca setelah peralihan",
            ));
        }
        if let Some(s) = a.aksen
            && (s.berkas.is_empty()
                || !s.puncak.is_finite()
                || s.puncak < 0.
                || !s.gain_db.is_finite())
        {
            return Err(salah("Periksa berkas, waktu atau gain aksen"));
        }
        Ok(Self {
            arahan: a,
            mulai,
            lama,
            rembes,
            dari,
            ke,
        })
    }
}

impl<'a> Rangkaian<'a> {
    /// Susun sekali sebelum render. `masuk` adalah frame pertama rekaman narasi,
    /// `panjang` mencakup pembuka dan ekor film. Waktu kata relatif terhadap rekaman.
    pub fn susun(
        transkrip: &CaptionTrack,
        masuk: usize,
        panjang: usize,
        arahan: &[Arahan<'a>],
    ) -> Result<Self, String> {
        let batas = batas_waktu(transkrip, masuk, panjang, arahan)?;
        let mut daftar: Vec<Bidikan> = Vec::with_capacity(arahan.len());
        for (&a, b) in arahan.iter().zip(batas.windows(2)) {
            let kamera = daftar.last().map(|lama| lama.ke);
            daftar.push(Bidikan::baru(a, b[0], b[1], kamera)?);
        }
        Ok(Self {
            daftar,
            masuk,
            panjang,
        })
    }

    /// Periksa aset yang dipakai langsung oleh rangkaian. Isi tiap lukisan
    /// dan rekaman narasi tetap diperiksa oleh pembuat episode.
    pub fn periksa_media<'m>(&self, media: &'m dyn MediaProvider<'m>) -> Result<(), String> {
        let png = |nama: &str| {
            media
                .resolve_image(nama)
                .ok_or_else(|| format!("Gambar hilang: {nama}"))
        };
        png("derau.png")?;
        for b in &self.daftar {
            if let Some(l) = b.arahan.label {
                let m = &png(l.berkas)?.metadata;
                let (x, y) = l.kiri_atas;
                let lebar = m.width as f32 / SKALA;
                let tinggi = m.height as f32 / SKALA;
                if !(0.0..=1920.0 - lebar).contains(&x) || !(0.0..=1080.0 - tinggi).contains(&y) {
                    return Err(format!("F{}: label {} keluar kanvas", b.mulai, l.berkas));
                }
            }
            if let Some(s) = b.arahan.aksen {
                let bunyi = media
                    .resolve_audio(s.berkas)
                    .ok_or_else(|| format!("Bunyi hilang: {}", s.berkas))?;
                if s.puncak >= bunyi.duration_in_seconds() {
                    return Err(format!("F{}: puncak di luar berkas {}", b.mulai, s.berkas));
                }
            }
        }
        Ok(())
    }

    pub fn panjang(&self) -> usize {
        self.panjang
    }

    /// Titik pemeriksaan global, mengikuti rekaman yang dipakai.
    pub fn batas(&self) -> impl Iterator<Item = (usize, &'a str)> + '_ {
        self.daftar.iter().map(|b| (b.mulai, b.arahan.isi))
    }

    /// Trek kering untuk Profil::Inverium.narasi.
    pub fn narasi<'b>(&self, berkas: &'b str) -> AudioTrack<'b> {
        AudioTrack::new(
            berkas,
            AudioTimestamp::Frame(self.masuk)..AudioTimestamp::Eof,
        )
    }

    /// Tanpa antisipasi, sumber mulai tepat pada frame pemicu dan kontak menyusul dalam 5 ms.
    pub fn aksen(&self) -> impl Iterator<Item = AudioTrack<'a>> + '_ {
        self.daftar.iter().filter_map(|b| {
            let s = b.arahan.aksen?;
            let trek = if s.antisipasi {
                AudioTrack::contact(s.berkas, b.mulai as f32 / FPS as f32, s.puncak, 1., 0.)
            } else {
                // Mixer meredam 5 ms pertama sumber yang dipotong. Pertahankan
                // bagian itu agar puncak tetap utuh dan masih di frame yang sama.
                AudioTrack::new(
                    s.berkas,
                    AudioTimestamp::Frame(b.mulai)..AudioTimestamp::Eof,
                )
                .offset((s.puncak - 0.005).max(0.))
                .action()
            };
            Some(trek.gain_db(s.gain_db))
        })
    }

    /// Pencarian acak untuk render paralel. Di luar durasi, tahan frame terakhir.
    pub fn pada(&self, indeks: usize) -> Tampilan<'a> {
        let i = self.daftar.partition_point(|b| b.mulai <= indeks) - 1;
        let b = &self.daftar[i];
        let lokal = indeks.min(self.panjang - 1) - b.mulai;
        let mut kamera = b.dari;
        let mut nada = b.arahan.nada;
        let mut bawah = None;
        let mut pusat = (0., 0.);
        let mut maju = 1.;
        if lokal < b.rembes {
            let lama = &self.daftar[i - 1];
            bawah = Some((lama.arahan.isi, lama.lama - 1));
            maju = halus(0., b.rembes as f32, (lokal + 1) as f32);
            nada = lama.arahan.nada.campur(nada, maju);
            if let Sambung::Rembes { pusat: titik, .. } = b.arahan.sambung {
                let (x, y, _) = Panggung::new(kamera, (960., 540.)).titik(titik.0, titik.1, 1.);
                pusat = (x, y);
            }
        } else if b.dari != b.ke {
            let u = halus(
                0.,
                (b.lama - b.rembes - b.arahan.tahan - 1) as f32,
                (lokal - b.rembes) as f32,
            );
            kamera = b.dari.menuju(b.ke, u);
        }
        Tampilan {
            isi: b.arahan.isi,
            lokal,
            panggung: Panggung::new(kamera, (960., 540.)),
            nada,
            label: if bawah.is_none() {
                b.arahan.label
            } else {
                None
            },
            bawah,
            maju,
            pusat,
        }
    }
}

impl<'a> Tampilan<'a> {
    /// Gambar lapisan episode memakai frame lokal. Bekukan pose sebelumnya saat tinta masuk.
    pub fn lukis<'m>(
        &self,
        kuas: &Kuas,
        f: &Frame,
        ctx: &FFramesContext<'m, '_>,
        lapis: impl Fn(&'a str, usize, &Panggung) -> Svgr<'m>,
    ) -> Svgr<'m> {
        let mut isi = lapis(self.isi, self.lokal, &self.panggung);
        if let Some((nama, terakhir)) = self.bawah {
            let lama = lapis(nama, terakhir, &self.panggung);
            let (x, y) = self.pusat;
            let radius = x.max(1920. - x).hypot(y.max(1080. - y) * 1.2);
            let baru = kuas.rembes(
                f,
                ctx,
                "inverium-rembes",
                self.maju,
                self.pusat,
                radius,
                None,
                isi,
            );
            isi = svgr!(<g>{lama}{baru}</g>);
        }
        let k = self.panggung.kamera;
        let warna = kuas.penyatu_kamera(f, ctx, self.nada, k);
        let teks = self.label.map(|l| {
            gambar(
                ctx,
                l.berkas,
                format!("translate({},{})", l.kiri_atas.0, l.kiri_atas.1),
                1.,
            )
        });
        svgr!(<g>{isi}{warna}{teks}</g>)
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn jadwal_tanpa_ucapan_memakai_nomor_frame() {
        let kosong = CaptionTrack::from_json(r#"{"cues":[]}"#).unwrap();
        let k = Kamera {
            x: 960.,
            y: 540.,
            zum: 1.,
        };
        let a = |saat| Arahan::baru(saat, "a", Sambung::Potong(k), Nada::SIANG);
        let susun = |d: &[Arahan<'static>]| Rangkaian::susun(&kosong, 0, 48, d);
        let r = susun(&[a(Saat::Awal), a(Saat::Frame(20))]).unwrap();
        assert_eq!(r.batas().map(|b| b.0).collect::<Vec<_>>(), [0, 20]);
        assert_eq!((r.pada(19).lokal, r.pada(20).lokal), (19, 0));
        assert!(susun(&[a(Saat::Awal), a(Saat::Frame(48))]).is_err());
        assert!(susun(&[a(Saat::Awal), a(Saat::Kata("api"))]).is_err());
    }
}
