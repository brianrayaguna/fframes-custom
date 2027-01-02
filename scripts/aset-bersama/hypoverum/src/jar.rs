//! Pembaca jaring yang ditulis `alat/pahat.py`, serta mata goyang untuk ruang 3D.
use crate::tinta::{polos, tempel};
use fframes::three_d::*;
use std::{
    collections::HashMap,
    path::{Path, PathBuf},
    sync::Arc,
};

/// Satu bagian pahatan dengan bahannya.
pub type Bagian = (Arc<Geometry>, Material);

/// Folder proyek berisi `film/` dan `gambar/kain/`. Kain dimuat sekali.
#[derive(Debug)]
pub struct Gudang {
    akar: PathBuf,
    kain: HashMap<String, Arc<Texture>>,
}

struct Baca<'a>(&'a [u8]);
impl Baca<'_> {
    fn ambil(&mut self, n: usize) -> &[u8] {
        let (a, b) = self.0.split_at(n);
        self.0 = b;
        a
    }
    fn bulat(&mut self, n: usize) -> Vec<u32> {
        let (isi, _) = self.ambil(n * 4).as_chunks::<4>();
        isi.iter().map(|b| u32::from_le_bytes(*b)).collect()
    }
    fn pecahan(&mut self, n: usize) -> Vec<f32> {
        self.bulat(n).into_iter().map(f32::from_bits).collect()
    }
    fn titik(&mut self, n: usize) -> Vec<Vec3> {
        let v = self.pecahan(n * 3);
        v.as_chunks::<3>()
            .0
            .iter()
            .map(|p| Vec3::from_slice(p))
            .collect()
    }
}

impl Gudang {
    pub fn new(akar: impl AsRef<Path>) -> Self {
        Self {
            akar: akar.as_ref().to_path_buf(),
            kain: HashMap::new(),
        }
    }
    /// # Panics
    /// Jika berkas tidak ada. Jalankan tahap gambarnya lebih dahulu.
    fn isi(&self, nama: &str) -> Vec<u8> {
        let p = self.akar.join(nama);
        std::fs::read(&p).unwrap_or_else(|e| panic!("{}: {e}", p.display()))
    }
    /// `film/<nama>.png` sebagai tekstur yang berulang `x` kali `y`.
    ///
    /// # Panics
    /// Jika berkas tidak ada atau bukan gambar.
    pub fn tekstur(&self, nama: &str, x: f32, y: f32) -> Arc<Texture> {
        let t = Texture::decode(&self.isi(&format!("film/{nama}.png"))).expect("tekstur");
        Arc::new(t.repeat(x, y))
    }
    /// Semua bagian dari `film/<nama>.jar`.
    ///
    /// # Panics
    /// Jika berkas pahatan atau kainnya tidak ada.
    pub fn jaring(&mut self, nama: &str) -> Vec<Bagian> {
        let data = self.isi(&format!("film/{nama}.jar"));
        let mut b = Baca(&data);
        let banyak = b.bulat(1)[0];
        (0..banyak)
            .map(|_| {
                let k = b.bulat(4);
                let (nt, nv, ni) = (k[1] as usize, k[2] as usize, k[3] as usize);
                let kain = String::from_utf8_lossy(b.ambil(nt)).into_owned();
                let (p, n) = (b.titik(nv), b.titik(nv));
                let uv = b.pecahan(nv * 2);
                let uv = uv
                    .as_chunks::<2>()
                    .0
                    .iter()
                    .map(|p| Vec2::from_slice(p))
                    .collect();
                let geo = Geometry::new(p, n, uv, b.bulat(ni));
                let mut m = Material::standard(k[0]);
                if !kain.is_empty() {
                    if !self.kain.contains_key(&kain) {
                        let png = self.isi(&format!("gambar/kain/{kain}.png"));
                        let t = Texture::decode(&png).expect("kain").repeat(1., 1.);
                        self.kain.insert(kain.clone(), Arc::new(t));
                    }
                    m = m.map(self.kain[&kain].clone());
                }
                (Arc::new(geo), m)
            })
            .collect()
    }
}

/// Mata goyang: bidang putih cembung, pupil gelap 55 persen diameter, dan satu kilau.
#[derive(Clone, Debug)]
pub struct Mata {
    bola: Arc<Geometry>,
    pejam: Arc<Geometry>,
}
impl Default for Mata {
    fn default() -> Self {
        let kelopak: Vec<Vec3> = (0..=12)
            .map(|i| {
                let a = (i as f32 / 12. - 0.5) * 2.4;
                vec3(a.sin() * 0.95, -a.cos() * 0.5 + 0.3, 0.52)
            })
            .collect();
        Self {
            bola: Arc::new(Geometry::sphere(1., 40, 28)),
            pejam: Arc::new(Geometry::tube(&kelopak, 0.10, 10)),
        }
    }
}
impl Mata {
    /// Pasang satu mata berjari-jari `r` di `p`, menghadap +Z setelah diputar `hadap`.
    /// `lirik` -1..1 ke kanan dan ke atas. `buka` 1 terbuka dan 0 terpejam.
    #[allow(clippy::too_many_arguments)]
    pub fn pasang(
        &self,
        s: &mut Scene,
        induk: NodeId,
        p: Vec3,
        hadap: Quat,
        r: f32,
        lirik: Vec2,
        buka: f32,
    ) {
        let g = Node::group().with_position(p).with_rotation(hadap);
        let g = s.add_to(induk, g.scaled(r));
        if buka < 0.08 {
            s.add_to(g, Node::mesh(self.pejam.clone(), polos(0x1a0f0d)));
            return;
        }
        let b = buka.clamp(0.1, 1.);
        let putih = Node::mesh(self.bola.clone(), polos(0xffffff));
        s.add_to(g, putih.scaled3(1., b, 0.50));
        let l = lirik.clamp_length_max(1.) * 0.40;
        let muka = (1. - l.length_squared()).sqrt() * 0.50;
        let arah = vec3(l.x * 0.5, l.y * 0.5, 1.).normalize();
        let pupil = Node::mesh(self.bola.clone(), polos(0x160c0c))
            .at(l.x, l.y * b, muka - 0.06)
            .with_rotation(Quat::from_rotation_arc(Vec3::Z, arah));
        s.add_to(g, pupil.scaled3(0.55, 0.55 * b, 0.15));
        let kilau = Node::mesh(self.bola.clone(), tempel(0xffffff));
        let kilau = kilau.at(l.x - 0.18, l.y * b + 0.20 * b, muka + 0.08);
        s.add_to(g, kilau.scaled3(0.16, 0.16 * b, 0.05));
    }
}

/// Sisa goyangan pupil `dt` detik setelah hentakan.
pub fn goyang(dt: f32, kuat: f32) -> f32 {
    if dt < 0. {
        return 0.;
    }
    (-5.5 * dt).exp() * (dt * 24.).sin() * kuat
}

/// Bukaan kelopak tujuh frame pada 30 fps, mulai pada detik `saat`.
pub fn kedip(t: f32, saat: f32) -> f32 {
    const BUKA: [f32; 7] = [1., 0.70, 0.38, 0., 0.38, 0.70, 1.];
    let i = ((t - saat) * 30. + 0.01).floor().max(0.) as usize;
    BUKA.get(i).copied().unwrap_or(1.)
}
