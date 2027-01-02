//! Latar dengan bahan nyata untuk tokoh bertinta, dirender fframes tanpa Blender.
//!
//! Bayangan dan pantulan dihitung sekali per titik jaring dengan sinar, lalu disimpan ke berkas.
//! Setiap frame cukup dirender raster. Cahaya dibagi ke beberapa kelompok supaya lampu dapat
//! meredup atau berkedip tanpa hitung ulang. Satuan meter, sumbu Y ke atas.
use fframes::{media::ImageData, three_d::*};
use rayon::prelude::*;
use std::{
    collections::HashMap,
    f32::consts::PI,
    hash::{DefaultHasher, Hash, Hasher},
    path::Path,
};

/// Banyak kelompok cahaya yang terangnya dapat diatur sendiri.
pub const KELOMPOK: usize = 3;
/// Kelompok untuk matahari, langit, dan cahaya lain yang tidak berubah.
pub const TETAP: usize = 0;
type Sinar = [Vec3; KELOMPOK];
const GELAP: Sinar = [Vec3::ZERO; KELOMPOK];

#[derive(Clone, Copy, PartialEq, Eq, Hash, Debug)]
pub enum Jenis {
    Biasa,
    /// Memperlihatkan warna bahannya dalam kelompok ini, misalnya bohlam atau layar. Tambahkan
    /// [`Sumber`] jika benda ini juga harus menerangi ruangan.
    Pijar(usize),
    /// Hanya memberi bayangan dan pantulan. Pakai di tempat tokoh bertinta berdiri.
    Hantu,
}

#[derive(Clone, Debug)]
pub struct Benda {
    g: Geometry,
    m: Material,
    jenis: Jenis,
    depan: bool,
    /// 0 untuk benda diam. Selain itu, nomor matriks gerak ditambah satu.
    bagian: usize,
}

/// Sumber cahaya. Titik dan sorot memakai kandela, panel memakai radians.
#[derive(Clone, Copy, Debug)]
pub enum Sumber {
    /// Cahaya sejajar dari arah `dari`. `lebar` 0,01 memberi tepi bayangan siang yang wajar.
    Matahari { dari: Vec3, kuat: Vec3, lebar: f32 },
    /// Panel persegi di `p` yang menghadap `ke`.
    Panel {
        p: Vec3,
        ke: Vec3,
        ukuran: Vec2,
        radians: Vec3,
    },
    /// Bola kecil berjari-jari `jari`.
    Titik { p: Vec3, kuat: Vec3, jari: f32 },
    /// Kerucut dari `p` ke `ke`. `luar` dan `dalam` ialah setengah sudut dalam radian.
    Sorot {
        p: Vec3,
        ke: Vec3,
        kuat: Vec3,
        luar: f32,
        dalam: f32,
    },
}

/// Bahan yang teksturnya dipetakan dalam meter, jadi skalanya sama di semua ukuran benda.
#[derive(Clone, Debug)]
pub struct Bahan {
    pub m: Material,
    /// Banyak pengulangan tekstur per meter.
    pub ulang: f32,
    /// Putar serat tekstur seperempat putaran, misalnya untuk daun meja.
    pub baring: bool,
}
impl Bahan {
    pub fn new(m: Material, ulang: f32) -> Self {
        Self {
            m,
            ulang,
            baring: false,
        }
    }
    pub fn baring(mut self) -> Self {
        self.baring = !self.baring;
        self
    }
    /// Ganti UV jaring dengan letaknya dalam meter.
    pub fn petakan(&self, mut g: Geometry) -> Geometry {
        for ((uv, q), n) in g.uvs.iter_mut().zip(&g.positions).zip(&g.normals) {
            let n = n.abs();
            let (u, v) = if n.y >= n.x && n.y >= n.z {
                (q.x, q.z)
            } else if n.x > n.z {
                (q.z, -q.y)
            } else {
                (q.x, -q.y)
            };
            *uv = if self.baring { vec2(v, u) } else { vec2(u, v) } * self.ulang;
        }
        g
    }
}

/// Isi ruangan. Susun sekali di konstruktor video.
#[derive(Clone, Debug)]
pub struct Susun {
    pub benda: Vec<Benda>,
    pub sumber: Vec<(usize, Sumber)>,
    /// Jarak terjauh antartitik cahaya dalam meter untuk benda berikutnya. Kecilkan di tempat
    /// bayangan harus tajam.
    pub batas: f32,
}
impl Default for Susun {
    fn default() -> Self {
        Self {
            benda: vec![],
            sumber: vec![],
            batas: 0.1,
        }
    }
}
impl Susun {
    /// Tambah satu simpul jaring. `depan` berarti benda ini dapat menutupi lembaran tokoh.
    pub fn tambah(&mut self, n: &Node, jenis: Jenis, depan: bool) {
        self.bagian(n, jenis, depan, 0, 1.);
    }
    pub fn taruh(&mut self, n: &Node, depan: bool) {
        self.tambah(n, Jenis::Biasa, depan);
    }
    /// Tambah jaring yang mengikuti matriks gerak ke-`nomor`. Simpulnya relatif terhadap sendi.
    /// Isi `skala` dengan skala matriks itu supaya kerapatan titiknya tetap dalam meter.
    pub fn bergerak(&mut self, n: &Node, depan: bool, nomor: usize, skala: f32) {
        self.bagian(n, Jenis::Biasa, depan, nomor + 1, skala);
    }
    fn bagian(&mut self, n: &Node, jenis: Jenis, depan: bool, bagian: usize, skala: f32) {
        let Some(q) = n.as_mesh() else { return };
        let g = (*q.geometry).clone().transform(n.local_matrix());
        self.benda.push(Benda {
            g: belah(g, self.batas / skala.max(1e-4)),
            m: q.material.clone(),
            jenis,
            depan,
            bagian,
        });
    }
    /// Balok berukuran `uk` dengan pusat `p`. `tumpul` membulatkan tepinya supaya menangkap cahaya.
    pub fn kotak(&mut self, uk: Vec3, p: Vec3, bahan: &Bahan, tumpul: f32, depan: bool) {
        self.kotak_putar(uk, p, 0., bahan, tumpul, depan);
    }
    pub fn kotak_putar(
        &mut self,
        uk: Vec3,
        p: Vec3,
        putar: f32,
        bahan: &Bahan,
        tumpul: f32,
        depan: bool,
    ) {
        let g = if tumpul > 0. {
            Geometry::rounded_box(uk.x, uk.y, uk.z, tumpul, 2)
        } else {
            Geometry::cuboid(uk.x, uk.y, uk.z)
        };
        let n = Node::mesh(bahan.petakan(g), bahan.m.clone())
            .with_position(p)
            .rotate_y(putar);
        self.taruh(&n, depan);
    }
    /// Dinding tegak dengan jendela atau pintu dalam satu jaring, jadi cahayanya tidak bersambungan.
    /// `uk` berisi lebar, tinggi, dan tebal. `p` ialah tengah alasnya. Tiap lubang berisi x awal,
    /// y awal, x akhir, dan y akhir dari `p`, di dalam batas dinding.
    pub fn dinding(&mut self, uk: Vec3, p: Vec3, putar: f32, lubang: &[[f32; 4]], bahan: &Bahan) {
        let g = bahan.petakan(berlubang(uk, lubang));
        let n = Node::mesh(g, bahan.m.clone())
            .with_position(p)
            .rotate_y(putar);
        self.taruh(&n, false);
    }
    /// Model dengan alas di `p`. Hasil [`isi_model`] dapat disunting sebelum dipasang.
    pub fn model(&mut self, isi: &[Isi], p: Vec3, putar: Quat, skala: f32, depan: bool) {
        for q in isi {
            let n = Node::mesh(q.g.clone(), q.m.clone())
                .with_position(p)
                .with_rotation(putar)
                .scaled(skala);
            self.taruh(&n, depan);
        }
    }
    pub fn cahaya(&mut self, kelompok: usize, s: Sumber) {
        self.sumber.push((kelompok.min(KELOMPOK - 1), s));
    }
}

fn berlubang(uk: Vec3, lubang: &[[f32; 4]]) -> Geometry {
    let garis = |a: f32, b: f32, k: usize| {
        let potong = lubang.iter().flat_map(|l| [l[k], l[k + 2]]);
        let mut v: Vec<f32> = potong.filter(|x| *x > a && *x < b).chain([a, b]).collect();
        v.sort_by(f32::total_cmp);
        v.dedup_by(|a, b| (*a - *b).abs() < 1e-5);
        v
    };
    let (xs, ys) = (garis(-uk.x / 2., uk.x / 2., 0), garis(0., uk.y, 1));
    let (nx, ny) = (xs.len() as i32 - 1, ys.len() as i32 - 1);
    let isi = |i: i32, j: i32| {
        if i < 0 || j < 0 || i >= nx || j >= ny {
            return false;
        }
        let (i, j) = (i as usize, j as usize);
        let (x, y) = ((xs[i] + xs[i + 1]) / 2., (ys[j] + ys[j + 1]) / 2.);
        !(lubang.iter()).any(|l| x > l[0] && x < l[2] && y > l[1] && y < l[3])
    };
    let mut g = Geometry::default();
    let mut ada: HashMap<[i32; 6], u32> = HashMap::new();
    let mut muka = |sudut: [(i32, i32, i32); 4], n: Vec3| {
        let id = sudut.map(|(i, j, z)| {
            let kunci = [i, j, z, n.x as i32, n.y as i32, n.z as i32];
            *ada.entry(kunci).or_insert_with(|| {
                let q = vec3(xs[i as usize], ys[j as usize], z as f32 * uk.z / 2.);
                g.positions.push(q);
                g.normals.push(n);
                g.uvs.push(Vec2::ZERO);
                g.positions.len() as u32 - 1
            })
        });
        let q = id.map(|i| g.positions[i as usize]);
        let [a, b, c, d] = if (q[1] - q[0]).cross(q[2] - q[0]).dot(n) > 0. {
            id
        } else {
            [id[3], id[2], id[1], id[0]]
        };
        g.indices.extend([a, b, c, a, c, d]);
    };
    for (i, j) in (0..nx).flat_map(|i| (0..ny).map(move |j| (i, j))) {
        if !isi(i, j) {
            continue;
        }
        for z in [-1, 1] {
            let sudut = [(i, j, z), (i + 1, j, z), (i + 1, j + 1, z), (i, j + 1, z)];
            muka(sudut, Vec3::Z * z as f32);
        }
        for (d, x) in [(-1, i), (1, i + 1)] {
            if !isi(i + d, j) {
                let sudut = [(x, j, -1), (x, j, 1), (x, j + 1, 1), (x, j + 1, -1)];
                muka(sudut, Vec3::X * d as f32);
            }
        }
        for (d, y) in [(-1, j), (1, j + 1)] {
            if !isi(i, j + d) {
                let sudut = [(i, y, -1), (i, y, 1), (i + 1, y, 1), (i + 1, y, -1)];
                muka(sudut, Vec3::Y * d as f32);
            }
        }
    }
    g.update_bounds();
    g
}

/// Satu jaring dari model.
#[derive(Clone, Debug)]
pub struct Isi {
    /// Nama jaring dan induknya.
    pub nama: String,
    pub g: Geometry,
    pub m: Material,
}
/// Jaring model dengan alas di titik asal dan pusat di tengah. `celup` mengalikan warnanya.
pub fn isi_model(m: &Model, celup: impl Into<Rgb>) -> Vec<Isi> {
    let (a, w) = (m.bounds(), celup.into().0);
    let c = a.center();
    (m.scene.nodes())
        .filter_map(|(id, n)| {
            let q = n.as_mesh()?;
            let g = (*q.geometry).clone().transform(m.scene.world_matrix(id));
            let induk = n.parent().and_then(|i| m.scene[i].name.as_deref());
            let mut bahan = q.material.clone();
            bahan.color = Rgb(bahan.color.0 * w);
            Some(Isi {
                nama: [n.name.as_deref(), induk]
                    .map(Option::unwrap_or_default)
                    .join(" "),
                g: g.translate(-c.x, -a.min.y, -c.z),
                m: bahan,
            })
        })
        .collect()
}

fn acak(i: u32, k: u32) -> f32 {
    let mut x = i.wrapping_mul(0x9e37_79b9) ^ k.wrapping_mul(0x85eb_ca6b);
    x = (x ^ (x >> 16)).wrapping_mul(0x7feb_352d);
    x = (x ^ (x >> 15)).wrapping_mul(0x846c_a68b);
    ((x ^ (x >> 16)) >> 8) as f32 / 16_777_216.
}
fn halus(a: f32, b: f32, x: f32) -> f32 {
    let x = ((x - a) / (b - a)).clamp(0., 1.);
    x * x * (3. - 2. * x)
}
/// Deret R2, merata di persegi satuan.
fn r2(i: u32, geser: Vec2) -> Vec2 {
    let f = |a: f64, g: f32| ((a * f64::from(i) + f64::from(g)).fract()) as f32;
    vec2(f(0.754_877_666, geser.x), f(0.569_840_29, geser.y))
}

/// Belah sisi yang lebih panjang dari `batas` supaya bayangan punya cukup titik.
fn belah(mut g: Geometry, batas: f32) -> Geometry {
    for _ in 0..9 {
        let mut tengah: HashMap<(u32, u32), u32> = HashMap::new();
        let mut baru = Vec::with_capacity(g.indices.len());
        let lama = std::mem::take(&mut g.indices);
        for q in lama.as_chunks::<3>().0 {
            let mut m = [None; 3];
            for k in 0..3 {
                let (i, j) = (q[k], q[(k + 1) % 3]);
                let (a, b) = (g.positions[i as usize], g.positions[j as usize]);
                if a.distance(b) > batas {
                    m[k] = Some(*tengah.entry((i.min(j), i.max(j))).or_insert_with(|| {
                        let (i, j) = (i as usize, j as usize);
                        g.positions.push((a + b) * 0.5);
                        let n = (g.normals[i] + g.normals[j]).normalize_or(g.normals[i]);
                        g.normals.push(n);
                        if !g.uvs.is_empty() {
                            let uv = (g.uvs[i] + g.uvs[j]) * 0.5;
                            g.uvs.push(uv);
                        }
                        g.positions.len() as u32 - 1
                    }));
                }
            }
            let [a, b, c] = *q;
            match m {
                [None, None, None] => baru.extend([a, b, c]),
                [Some(x), Some(y), Some(z)] => {
                    baru.extend([a, x, z, x, b, y, z, y, c, x, y, z]);
                }
                _ => {
                    // Putar sampai sisi pertama terbelah dan sisi terakhir utuh.
                    let (mut v, mut m) = ([a, b, c], m);
                    while m[0].is_none() || m[2].is_some() {
                        v.rotate_left(1);
                        m.rotate_left(1);
                    }
                    let x = m[0].unwrap_or(0);
                    match m[1] {
                        Some(y) => baru.extend([v[0], x, v[2], x, y, v[2], x, v[1], y]),
                        None => baru.extend([v[0], x, v[2], x, v[1], v[2]]),
                    }
                }
            }
        }
        g.indices = baru;
        if tengah.is_empty() {
            break;
        }
    }
    g.colors.clear();
    g.update_bounds();
    g
}

fn albedo(m: &Material, uv: Vec2) -> Vec3 {
    let t = m
        .map
        .as_ref()
        .map_or(Vec3::ONE, |t| t.sample_lod(uv, 5.).truncate());
    (m.color.0 * t).min(Vec3::splat(0.9))
}

fn jumlah(a: &Sinar, b: &Sinar) -> Sinar {
    std::array::from_fn(|k| a[k] + b[k])
}

/// Ruangan yang siap ditembak sinar.
struct Tembak<'a> {
    benda: &'a [Benda],
    pose: RayScene<'a>,
    awal: Vec<u32>,
    langit: &'a Environment,
}
impl<'a> Tembak<'a> {
    fn adegan(benda: &[Benda], gerak: &[Mat4]) -> Scene {
        let mut s = Scene::new();
        for b in benda {
            let g = match b.bagian {
                0 => b.g.clone(),
                i => {
                    b.g.clone()
                        .transform(gerak.get(i - 1).copied().unwrap_or_default())
                }
            };
            let halang = !matches!(b.jenis, Jenis::Pijar(_)) && b.m.opacity >= 1.;
            s.add(Node::mesh(g, b.m.clone()).shadows(halang, true));
        }
        s
    }
    fn new(benda: &'a [Benda], s: &'a Scene, langit: &'a Environment) -> Self {
        let awal = (benda.iter())
            .scan(0, |n, b| {
                let a = *n;
                *n += b.g.indices.len() as u32 / 3;
                Some(a)
            })
            .collect();
        Self {
            benda,
            pose: RayScene::new(s),
            awal,
            langit,
        }
    }
    /// Cahaya yang datang dari arah `d`, memakai iradians `e` yang sudah ada per titik.
    /// `None` jika sinar mengenai sisi belakang, tanda titik asalnya berada di dalam benda.
    fn datang(&self, p: Vec3, d: Vec3, e: &[Vec<Sinar>]) -> Option<Sinar> {
        let mut out = GELAP;
        let Some(h) = self.pose.hit(Ray::new(p, d)) else {
            // Panorama diburamkan supaya piringan matahari tidak menjadi bintik.
            out[TETAP] = self.langit.radiance(d, 0.4);
            return Some(out);
        };
        let i = h.node.index();
        let b = &self.benda[i];
        if let Jenis::Pijar(k) = b.jenis {
            // Kelompok lain sudah dihitung sebagai sumber langsung.
            if k == TETAP {
                out[k] = albedo(&b.m, h.uv);
            }
            return Some(out);
        }
        if !h.front_face && b.m.side != Side::Double {
            return None;
        }
        let t = (h.triangle - self.awal[i]) as usize * 3;
        let a = albedo(&b.m, h.uv) / PI;
        for (k, o) in out.iter_mut().enumerate() {
            let q = |j: usize| e[i][b.g.indices[t + j] as usize][k];
            *o = a * (q(0) * h.barycentric.x + q(1) * h.barycentric.y + q(2) * h.barycentric.z);
        }
        Some(out)
    }
    fn lihat(&self, p: Vec3, q: Vec3) -> bool {
        let mut r = Ray::new(p, q - p);
        r.max = p.distance(q) - 0.002;
        !self.pose.occluded(r)
    }
    /// Cahaya langsung yang membentuk bayangan, lalu cahaya panel lebar yang boleh dihaluskan.
    fn langsung(&self, p: Vec3, n: Vec3, sumber: &[(usize, Sumber)], benih: u32) -> [Sinar; 2] {
        let mut out = [GELAP; 2];
        let geser = vec2(acak(benih, 1), acak(benih, 2));
        for (kelompok, s) in sumber {
            let (banyak, lebar) = match *s {
                Sumber::Sorot { .. } => (1, 0),
                Sumber::Titik { .. } => (8, 0),
                Sumber::Matahari { .. } => (12, 0),
                Sumber::Panel {
                    ukuran, radians, ..
                } if radians.max_element() < 20. => (8, usize::from(ukuran.x * ukuran.y > 0.5)),
                Sumber::Panel { .. } => (20, 0),
            };
            let mut total = Vec3::ZERO;
            for i in 0..banyak {
                let q = r2(i, geser);
                // Titik pada sumber dan iradians tegak lurus yang dibawanya ke `p`.
                let (l, kuat) = match *s {
                    Sumber::Sorot {
                        p: l,
                        ke,
                        kuat,
                        luar,
                        dalam,
                    } => {
                        let c = (p - l)
                            .normalize_or_zero()
                            .dot((ke - l).normalize_or_zero());
                        let kerucut = halus(luar.cos(), dalam.cos(), c);
                        (l, kuat * (kerucut / l.distance_squared(p).max(1e-3)))
                    }
                    Sumber::Titik { p: l, kuat, jari } => {
                        let z = 1. - 2. * q.x;
                        let (s, c) = (q.y * 2. * PI).sin_cos();
                        let t = (1. - z * z).max(0.).sqrt();
                        let l = l + vec3(t * c, z, t * s) * jari;
                        (l, kuat / l.distance_squared(p).max(1e-3))
                    }
                    Sumber::Matahari { dari, kuat, lebar } => {
                        let d = dari.normalize_or(Vec3::Y);
                        let (a, b) = d.any_orthonormal_pair();
                        let (r, (s, c)) = (q.x.sqrt() * lebar, (q.y * 2. * PI).sin_cos());
                        (p + (d + a * (r * c) + b * (r * s)) * 200., kuat)
                    }
                    Sumber::Panel {
                        p: l,
                        ke,
                        ukuran,
                        radians,
                    } => {
                        let arah = (ke - l).normalize_or(Vec3::NEG_Y);
                        let u = arah.cross(Vec3::Y).normalize_or(Vec3::X);
                        let v = u.cross(arah);
                        let l = l + u * (ukuran.x * (q.x - 0.5)) + v * (ukuran.y * (q.y - 0.5));
                        let c = (p - l).normalize_or_zero().dot(arah).max(0.);
                        let sudut = c * ukuran.x * ukuran.y / l.distance_squared(p).max(1e-3);
                        (l, radians * sudut)
                    }
                };
                let c = n.dot((l - p).normalize_or_zero());
                if c > 0. && kuat.max_element() > 0. && self.lihat(p, l) {
                    total += kuat * c;
                }
            }
            out[lebar][*kelompok] += total / banyak as f32;
        }
        out
    }
}

/// Iradians per titik untuk setiap benda.
fn hitung(
    benda: &[Benda],
    gerak: &[Mat4],
    sumber: &[(usize, Sumber)],
    langit: &Environment,
    arah: u32,
) -> Vec<Vec<Sinar>> {
    let s = Tembak::adegan(benda, gerak);
    let j = Tembak::new(benda, &s, langit);
    let titik: Vec<(Vec<Vec3>, Vec<Vec3>)> = (s.nodes())
        .filter_map(|(_, n)| n.as_mesh())
        .map(|m| (m.geometry.positions.clone(), m.geometry.normals.clone()))
        .collect();
    let perlu = |i: usize| benda[i].jenis == Jenis::Biasa || benda[i].jenis == Jenis::Hantu;
    let langsung: Vec<Vec<[Sinar; 2]>> = (0..benda.len())
        .map(|i| {
            let (p, n) = &titik[i];
            if !perlu(i) {
                return vec![[GELAP; 2]; p.len()];
            }
            (0..p.len())
                .into_par_iter()
                .map(|v| j.langsung(p[v] + n[v] * 0.0015, n[v], sumber, v as u32))
                .collect()
        })
        .collect();
    let mut e: Vec<Vec<Sinar>> = (langsung.iter())
        .map(|b| b.iter().map(|[a, l]| jumlah(a, l)).collect())
        .collect();
    for putaran in 0..2 {
        e = (0..benda.len())
            .map(|i| {
                let (p, n) = &titik[i];
                if !perlu(i) {
                    return e[i].clone();
                }
                // Putaran pertama cukup kasar karena hanya menjadi masukan putaran kedua.
                let banyak = if putaran == 0 { arah / 4 } else { arah };
                let hasil: Vec<(Sinar, bool)> = (0..p.len())
                    .into_par_iter()
                    .map(|v| {
                        let (n, p) = (n[v], p[v] + n[v] * 0.0015);
                        let (t, b) = n.any_orthonormal_pair();
                        let geser = vec2(acak(v as u32, 7), acak(v as u32, 8));
                        let (mut total, mut dalam) = (GELAP, 0);
                        for k in 0..banyak {
                            let q = r2(k, geser);
                            let (r, (s, c)) = (q.x.sqrt(), (q.y * 2. * PI).sin_cos());
                            let d = t * (r * c) + b * (r * s) + n * (1. - q.x).sqrt();
                            match j.datang(p, d, &e) {
                                Some(l) => (0..KELOMPOK).for_each(|g| total[g] += l[g]),
                                None => dalam += 1,
                            }
                        }
                        let bagi = PI / banyak as f32;
                        (total.map(|x| x * bagi), dalam * 3 > banyak)
                    })
                    .collect();
                rapikan(&benda[i].g, &titik[i].1, &langsung[i], hasil)
            })
            .collect();
    }
    e
}

/// Haluskan cahaya pantul antartitik, tambahkan cahaya langsung, lalu isi titik di dalam benda
/// dari tetangganya supaya tidak ada noda hitam di garis sentuh.
fn rapikan(
    g: &Geometry,
    n: &[Vec3],
    langsung: &[[Sinar; 2]],
    hasil: Vec<(Sinar, bool)>,
) -> Vec<Sinar> {
    let (mut pantul, mut dalam): (Vec<Sinar>, Vec<bool>) = hasil.into_iter().unzip();
    for (p, [_, lembut]) in pantul.iter_mut().zip(langsung) {
        *p = jumlah(p, lembut);
    }
    let sebar = |x: &[Sinar], sah: &dyn Fn(usize) -> bool| {
        let mut j = vec![(GELAP, 0.0_f32); x.len()];
        for q in g.indices.as_chunks::<3>().0 {
            for k in 0..3 {
                let (a, b) = (q[k] as usize, q[(k + 1) % 3] as usize);
                for (a, b) in [(a, b), (b, a)] {
                    if sah(b) && n[a].dot(n[b]) > 0.8 {
                        (0..KELOMPOK).for_each(|i| j[a].0[i] += x[b][i]);
                        j[a].1 += 1.;
                    }
                }
            }
        }
        j
    };
    for _ in 0..6 {
        let j = sebar(&pantul, &|i| !dalam[i]);
        for (i, (s, w)) in j.iter().enumerate() {
            if *w > 0. && !dalam[i] {
                (0..KELOMPOK).for_each(|k| pantul[i][k] = pantul[i][k] * 0.4 + s[k] / *w * 0.6);
            }
        }
    }
    let mut e: Vec<Sinar> = (pantul.iter().zip(langsung))
        .map(|(a, [b, _])| jumlah(a, b))
        .collect();
    for _ in 0..3 {
        let j = sebar(&e, &|i| !dalam[i]);
        for (i, (s, w)) in j.iter().enumerate() {
            if dalam[i] && *w > 0. {
                e[i] = s.map(|s| s / *w);
                dalam[i] = false;
            }
        }
    }
    e
}

/// Baca hasil dari `jalur`, atau hitung dan simpan jika benda maupun cahayanya berubah.
fn simpanan(
    jalur: &Path,
    kunci: u64,
    benda: &[Benda],
    buat: impl FnOnce() -> Vec<Vec<Sinar>>,
) -> Vec<Vec<Sinar>> {
    let ukuran: usize = benda.iter().map(|b| b.g.positions.len()).sum();
    if let Ok(b) = std::fs::read(jalur)
        && b.len() == 8 + ukuran * KELOMPOK * 12
        && b[..8] == kunci.to_le_bytes()
    {
        let mut f = (b[8..].as_chunks::<4>().0.iter()).map(|x| f32::from_le_bytes(*x));
        let mut ambil = || f.next().unwrap_or_default();
        return benda
            .iter()
            .map(|b| {
                (0..b.g.positions.len())
                    .map(|_| std::array::from_fn(|_| vec3(ambil(), ambil(), ambil())))
                    .collect()
            })
            .collect();
    }
    let e = buat();
    let mut b = kunci.to_le_bytes().to_vec();
    for x in e.iter().flatten().flatten().flat_map(|v| v.to_array()) {
        b.extend(x.to_le_bytes());
    }
    let tulis = std::fs::create_dir_all(jalur.parent().unwrap_or(Path::new(".")))
        .and_then(|()| std::fs::write(jalur, b));
    if let Err(e) = tulis {
        eprintln!("{}: {e}", jalur.display());
    }
    e
}

/// Cahaya berpola lemah yang hanya memunculkan relief dari peta normal. Nilainya dibagi lagi per
/// titik, jadi terang akhirnya tetap dari hasil hitungan.
const POLA: f32 = 0.01;
fn arah_panorama(i: u32, (w, h): (u32, u32)) -> Vec3 {
    // Sama dengan pemetaan panorama di mesin.
    let (u, v) = (
        ((i % w) as f32 + 0.5) / w as f32,
        ((i / w) as f32 + 0.5) / h as f32,
    );
    let ((s, c), (sv, cv)) = (((u - 0.5) * 2. * PI).sin_cos(), (v * PI).sin_cos());
    vec3(c * sv, cv, s * sv)
}
fn pola() -> Environment {
    let l = vec3(-0.5, 0.65, 0.55).normalize();
    let isi = (0..32 * 16)
        .map(|i| arah_panorama(i, (32, 16)).dot(l).max(0.).powi(2))
        .map(|c| Vec3::splat(POLA * (0.25 + 2.4 * c)))
        .collect();
    Environment::map(EnvironmentMap::from_linear(32, 16, isi).into(), 1.)
}

/// Adegan raster. Simpul pertama sebanyak `gerak` ialah sendi bagian yang bergerak.
fn adegan<'a>(
    e: Environment,
    gerak: usize,
    isi: impl Iterator<Item = (&'a Benda, Geometry, Material)>,
) -> Scene {
    let mut s = Scene::new().environment(e);
    let sendi: Vec<_> = (0..gerak).map(|_| s.add(Node::group())).collect();
    for (b, g, m) in isi {
        let n = Node::mesh(g, m).shadows(false, false);
        match b.bagian.checked_sub(1).and_then(|i| sendi.get(i)) {
            Some(i) => s.add_to(*i, n),
            None => s.add(n),
        };
    }
    s
}

fn lapisan(benda: &[Benda], gerak: usize, e: &[Vec<Sinar>], k: usize, pola: &Environment) -> Scene {
    let isi = benda.iter().zip(e).filter(|(b, _)| b.jenis != Jenis::Hantu);
    let isi = isi.map(|(b, e)| {
        let (mut g, mut m) = (b.g.clone(), b.m.clone());
        if b.jenis == Jenis::Biasa {
            g.colors = (g.normals.par_iter().zip(e))
                .map(|(n, e)| {
                    let dasar = pola.irradiance(*n).max(Vec3::splat(POLA * 0.05));
                    (e[k] / PI / dasar).extend(1.)
                })
                .collect();
            m.env_intensity = 1.;
        } else if b.jenis != Jenis::Pijar(k) {
            m = Material::unlit(Rgb::BLACK);
        }
        (b, g, m)
    });
    adegan(pola.clone(), gerak, isi)
}

/// Dasar hitam, sehingga hanya pantulan lingkungan dan kilau lampu yang tersisa.
fn kilap(benda: &[Benda], gerak: usize) -> Scene {
    let isi = benda.iter().filter(|b| b.jenis != Jenis::Hantu).map(|b| {
        if b.jenis != Jenis::Biasa {
            return (b, b.g.clone(), Material::unlit(Rgb::BLACK));
        }
        let mut m = b.m.clone();
        let peta = m.metal_rough_map.as_ref();
        let logam = m.metalness * peta.map_or(1., |t| t.sample_lod(Vec2::splat(0.5), 12.).z);
        if logam < 0.4 {
            m.color = Rgb::BLACK;
            m.map = None;
            m.metalness = 0.;
        }
        // Panorama diambil di dekat benda depan, jadi kurang tepat untuk perabot jauh.
        m.env_intensity = if b.depan { 1. } else { 0.35 };
        (b, b.g.clone(), m)
    });
    adegan(Environment::None, gerak, isi)
}

/// Cara ruangan dihitung. Mengubah isinya memicu hitung ulang.
#[derive(Clone, Debug)]
pub struct Setelan {
    /// Langit di luar ruangan, juga digambar di belakang semua benda.
    pub langit: Environment,
    /// Tempat panorama pantulan diambil, biasanya sedikit di atas benda utama.
    pub pantul_di: Vec3,
    /// Matriks gerak pada setiap keadaan yang dihitung, misalnya tutup dan buka. Satu keadaan
    /// kosong cukup jika tidak ada benda yang bergerak.
    pub keadaan: Vec<Vec<Mat4>>,
    /// Banyak arah pantulan per titik. 32 untuk mencoba, 192 untuk hasil akhir.
    pub arah: u32,
}
impl Default for Setelan {
    fn default() -> Self {
        Self {
            langit: Environment::None,
            pantul_di: vec3(0., 1.2, 0.),
            keadaan: vec![vec![]],
            arah: 192,
        }
    }
}

/// Keadaan ruangan pada satu frame.
#[derive(Clone, Copy, Debug)]
pub struct Saat<'a> {
    /// Matriks gerak pada frame ini.
    pub gerak: &'a [Mat4],
    /// Bobot setiap [`Setelan::keadaan`], berjumlah satu.
    pub keadaan: &'a [f32],
    /// Terang setiap kelompok cahaya. 1 berarti sesuai kekuatan sumbernya.
    pub terang: [f32; KELOMPOK],
    /// Benda yang bergerak bebas di belakang tokoh, serta api, asap, dan air dari [`crate::efek`].
    /// Diterangi cahaya di sekitar [`Setelan::pantul_di`], tetapi tidak membayangi ruangan. Benda
    /// yang menetap atau memberi bayangan dipasang lewat [`Susun`].
    pub isi: &'a [Node],
}
impl Default for Saat<'_> {
    fn default() -> Self {
        Self {
            gerak: &[],
            keadaan: &[1.],
            terang: [1.; KELOMPOK],
            isi: &[],
        }
    }
}

/// Warna film awal. Atur `exposure` per adegan, lalu periksa bidang putih dan bagian tergelap.
pub fn film() -> Film {
    let stop = [
        (-16., 0.),
        (-9., 0.0006),
        (-6., 0.007),
        (-4., 0.040),
        (-2.474, 0.165),
        (-1., 0.455),
        (0., 0.70),
        (1.5, 0.90),
        (3., 0.97),
        (6., 0.998),
        (9., 1.),
    ];
    Film {
        curve: ToneCurve::from_stops(&stop).unwrap_or_default(),
        halation: Some(Halation {
            scatter: Rgb::linear(0.05, 0.042, 0.034),
            spread: 0.64,
        }),
        ..Film::default()
    }
}

const PANORAMA: (u32, u32) = (192, 96);

/// Hitam tetapi tetap menutupi apa pun di belakangnya.
fn hitamkan(n: &mut Node) {
    match &mut n.object {
        Object::Particles(p) if p.blending == Blending::Additive => p.items.clear(),
        Object::Particles(p) => p.items.iter_mut().for_each(|q| q.color = Rgb::BLACK),
        Object::Light(l) => *l.intensity_mut() = 0.,
        _ => {}
    }
    if let Some(m) = n.material_mut() {
        m.shading = Shading::Unlit;
        m.color = Rgb::BLACK;
        m.emissive = Rgb::BLACK;
    }
}

/// Latar siap pakai. Buat sekali di konstruktor video.
pub struct Latar {
    /// Satu baris per keadaan. `None` jika kelompok itu tidak dipakai.
    lapis: Vec<[Option<Scene>; KELOMPOK]>,
    panorama: Vec<Vec<Sinar>>,
    kilap: Scene,
    kilau: Vec<(NodeId, usize, f32)>,
    /// Ruangan hitam untuk menutupi benda bergerak, dan lampu yang menerangi benda itu.
    gelap: Scene,
    lampu: Vec<(Node, usize, f32)>,
    depan: Scene,
    langit: Option<Scene>,
}
impl std::fmt::Debug for Latar {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.debug_struct("Latar")
            .field("keadaan", &self.lapis.len())
            .finish_non_exhaustive()
    }
}

impl Latar {
    /// Hitung cahaya `s`, atau baca dari folder `simpan` jika ruangannya belum berubah.
    pub fn new(s: Susun, atur: &Setelan, simpan: impl AsRef<Path>) -> Self {
        let benda = s.benda;
        let gerak = atur.keadaan.iter().map(Vec::len).max().unwrap_or(0);
        let titik: usize = benda.iter().map(|b| b.g.positions.len()).sum();
        let pola = pola();
        let (mut lapis, mut panorama) = (vec![], vec![]);
        for (i, m) in atur.keadaan.iter().enumerate() {
            let jalur = simpan.as_ref().join(format!("cahaya-{i}.bin"));
            let e = simpanan(&jalur, kunci(&benda, &s.sumber, atur, m), &benda, || {
                eprintln!("Menghitung cahaya keadaan {i} untuk {titik} titik");
                hitung(&benda, m, &s.sumber, &atur.langit, atur.arah.max(8))
            });
            lapis.push(std::array::from_fn(|k| {
                let dipakai = k == TETAP
                    || s.sumber.iter().any(|q| q.0 == k)
                    || benda.iter().any(|b| b.jenis == Jenis::Pijar(k));
                dipakai.then(|| lapisan(&benda, gerak, &e, k, &pola))
            }));
            let mut a = Tembak::adegan(&benda, m);
            // Badan bayangan tidak boleh tampak pada pantulan air atau logam.
            for (i, _) in (benda.iter().enumerate()).filter(|(_, b)| b.jenis == Jenis::Hantu) {
                if let Some(n) = a.get_mut(NodeId(i as u32)) {
                    n.visible = false;
                }
            }
            let j = Tembak::new(&benda, &a, &atur.langit);
            // Piringan matahari di panorama kecil akan pecah menjadi petak. Sumbernya sudah ada di
            // `lampu`, jadi pantulannya cukup dibatasi.
            let langit = |d| atur.langit.radiance(d, 0.05);
            let banyak = (PANORAMA.0 * PANORAMA.1) as f32;
            let semua = (0..PANORAMA.0 * PANORAMA.1).map(|i| langit(arah_panorama(i, PANORAMA)));
            let batas = semua.map(|c| c.min(Vec3::splat(50.))).sum::<Vec3>() * (3. / banyak);
            let lihat = |i| {
                let d = arah_panorama(i, PANORAMA);
                if j.pose.hit(Ray::new(atur.pantul_di, d)).is_none() {
                    // Di bawah cakrawala, cerminkan langit supaya air tidak memantulkan tanah HDRI.
                    let mut l = GELAP;
                    l[TETAP] = langit(vec3(d.x, d.y.abs(), d.z)).min(batas);
                    return l;
                }
                j.datang(atur.pantul_di, d, &e).unwrap_or(GELAP)
            };
            panorama.push(
                (0..PANORAMA.0 * PANORAMA.1)
                    .into_par_iter()
                    .map(lihat)
                    .collect(),
            );
        }
        let awal = atur.keadaan.first().map_or(&[][..], Vec::as_slice);
        let a = Tembak::adegan(&benda, awal);
        let j = Tembak::new(&benda, &a, &atur.langit);
        let lampu = (s.sumber.iter())
            .filter_map(|(k, q)| lampu(q, atur.pantul_di, &j).map(|(n, kuat)| (n, *k, kuat)))
            .collect();
        let gelap = benda.iter().filter(|b| b.jenis != Jenis::Hantu).map(|b| {
            let mut n = Node::mesh(Geometry::default(), b.m.clone());
            hitamkan(&mut n);
            let m = n
                .material_mut()
                .map_or_else(Default::default, |m| m.clone());
            (b, b.g.clone(), m)
        });
        let gelap = adegan(Environment::None, gerak, gelap);
        let mut kilap = kilap(&benda, gerak);
        let kilau = (s.sumber.iter())
            .filter_map(|(k, q)| {
                let (p, kuat) = match *q {
                    Sumber::Titik { p, kuat, .. } => (p, kuat),
                    Sumber::Panel {
                        p, ukuran, radians, ..
                    } if ukuran.x * ukuran.y < 0.05 => (p, radians * (ukuran.x * ukuran.y)),
                    _ => return None,
                };
                let puncak = kuat.max_element().max(1e-6);
                let l = Light::point(Rgb(kuat / puncak), 0., 0.);
                // Kilau tidak terhalang benda, jadi dibuat lebih lemah daripada lampunya.
                Some((
                    kilap.add(Node::light(l).with_position(p)),
                    *k,
                    puncak * 0.35,
                ))
            })
            .collect();
        let topeng = benda.iter().filter(|b| b.depan);
        let topeng = topeng.map(|b| (b, b.g.clone(), Material::unlit(Rgb::WHITE).double_sided()));
        let langit = (!matches!(atur.langit, Environment::None)).then(|| {
            Scene::new()
                .environment(atur.langit.clone())
                .background(Background::Environment { blur: 0. })
        });
        Self {
            lapis,
            panorama,
            kilau,
            kilap,
            gelap,
            lampu,
            depan: adegan(Environment::None, gerak, topeng),
            langit,
        }
    }

    /// Cahaya di sekitar [`Setelan::pantul_di`] pada frame ini.
    fn sekitar(&self, saat: &Saat<'_>) -> Environment {
        let isi = (0..(PANORAMA.0 * PANORAMA.1) as usize)
            .map(|p| {
                let keadaan = self.panorama.iter().zip(saat.keadaan);
                keadaan
                    .flat_map(|(e, w)| (0..KELOMPOK).map(move |k| e[p][k] * (w * saat.terang[k])))
                    .sum()
            })
            .collect();
        let e = EnvironmentMap::from_linear(PANORAMA.0 as usize, PANORAMA.1 as usize, isi);
        Environment::map(e.into(), 1.)
    }
    fn terangi(&self, s: &mut Scene, saat: &Saat<'_>) {
        for (n, k, kuat) in &self.lampu {
            let mut n = n.clone();
            if let Some(l) = n.light_mut() {
                *l.intensity_mut() = kuat * saat.terang[*k];
            }
            s.add(n);
        }
    }

    /// Gambar benda di depan tokoh dengan dasar tembus pandang, misalnya lentera di tangannya.
    /// Gambar lagi lembaran tokoh yang dipotong di sekitar kepalan supaya jarinya menutupi gagang.
    pub fn benda(
        &self,
        (lebar, tinggi): (u32, u32),
        kamera: &Camera,
        saat: &Saat<'_>,
        film: &Film,
        isi: &[Node],
    ) -> ImageData<'static> {
        let mut s = Scene::new().environment(self.sekitar(saat));
        for n in isi {
            s.add(n.clone());
        }
        self.terangi(&mut s, saat);
        let mut cahaya = Renderer::new(lebar, tinggi).render_linear(&s, kamera);
        // Nyala di balik kaca menambah cahaya tanpa menambah alfa, lalu terpotong saat dicetak.
        let gain = film.balance.0 * film.exposure.exp2();
        cahaya.pixels_mut().par_iter_mut().for_each(|p| {
            p.w = p.w.max((p.truncate() * gain).max_element().min(1.));
        });
        let film = Film {
            halation: None,
            ..film.clone()
        };
        film.print(cahaya).into_image()
    }

    /// Gambar latar dan topeng untuk lembaran tokoh, keduanya seukuran `(lebar, tinggi)`.
    ///
    /// Topeng putih di tempat tokoh terlihat dan hitam di tempat benda depan menutupinya.
    /// Pakai sebagai `<mask>` di sekeliling lembaran.
    pub fn gambar(
        &self,
        (lebar, tinggi): (u32, u32),
        kamera: &Camera,
        saat: &Saat<'_>,
        film: &Film,
    ) -> [ImageData<'static>; 2] {
        let pose = |s: &Scene| {
            let mut s = s.clone();
            for (i, m) in saat.gerak.iter().enumerate() {
                if let Some(n) = s.get_mut(NodeId(i as u32)) {
                    (n.scale, n.rotation, n.position) = m.to_scale_rotation_translation();
                }
            }
            s
        };
        let bobot = |i: usize, k: usize| saat.keadaan.get(i).map_or(0., |w| w * saat.terang[k]);
        let hitam: Vec<Node> = (saat.isi.iter().cloned())
            .map(|mut n| {
                hitamkan(&mut n);
                n
            })
            .collect();
        let isi = |mut s: Scene, n: &[Node]| {
            for n in n {
                s.add(n.clone());
            }
            s
        };
        let r = Renderer::new(lebar, tinggi);
        let mut cahaya: Option<LinearFrame> = None;
        let mut tambah = |mut f: LinearFrame, w: f32| match &mut cahaya {
            None => {
                let warna = |p: &mut Vec4| *p = (p.truncate() * w).extend(p.w);
                f.pixels_mut().par_iter_mut().for_each(warna);
                cahaya = Some(f);
            }
            Some(c) => (c.pixels_mut().par_iter_mut().zip(f.pixels()))
                .for_each(|(a, b)| *a += (b.truncate() * w).extend(0.)),
        };
        for (i, baris) in self.lapis.iter().enumerate() {
            for (k, s) in baris.iter().enumerate() {
                if let (Some(s), w) = (s, bobot(i, k))
                    && w > 0.002
                {
                    tambah(r.render_linear(&isi(pose(s), &hitam), kamera), w);
                }
            }
        }
        let e = self.sekitar(saat);
        let mut s = isi(pose(&self.kilap), &hitam).environment(e.clone());
        for (id, k, kuat) in &self.kilau {
            if let Some(l) = s[*id].light_mut() {
                *l.intensity_mut() = kuat * saat.terang[*k];
            }
        }
        tambah(r.render_linear(&s, kamera), 1.);
        if !saat.isi.is_empty() {
            let mut s = isi(pose(&self.gelap), saat.isi).environment(e);
            self.terangi(&mut s, saat);
            tambah(r.render_linear(&s, kamera), 1.);
        }
        let Some(mut cahaya) = cahaya else {
            unreachable!("lapisan kilap selalu digambar")
        };
        if let Some(l) = &self.langit {
            let l = r.render_linear(l, kamera);
            let w = saat.terang[TETAP];
            (cahaya.pixels_mut().par_iter_mut().zip(l.pixels())).for_each(|(a, b)| {
                *a = (a.truncate() + b.truncate() * (w * (1. - a.w).max(0.))).extend(1.);
            });
        }
        let latar = film.print(cahaya).into_image();

        let mut tajam = *kamera;
        tajam.focus = None;
        let depan = Renderer::new(lebar, tinggi).tone_mapping(ToneMapping::Linear);
        let mut depan = depan.render_pixels(&pose(&self.depan), &tajam);
        depan.rgba.par_chunks_mut(4).for_each(|p| {
            let a = 255 - p[3];
            p.copy_from_slice(&[a, a, a, 255]);
        });
        [latar, depan.into_image()]
    }
}

/// Lampu untuk benda bergerak di sekitar `di`, atau `None` jika sumbernya terhalang dari sana.
fn lampu(s: &Sumber, di: Vec3, j: &Tembak<'_>) -> Option<(Node, f32)> {
    let terpisah = |c: Vec3| {
        let puncak = c.max_element().max(1e-6);
        (Rgb(c / puncak), puncak)
    };
    let titik = |p: Vec3, kuat: Vec3| {
        let (w, k) = terpisah(kuat);
        (p, Node::light(Light::point(w, 0., 0.)).with_position(p), k)
    };
    let (p, n, k) = match *s {
        Sumber::Titik { p, kuat, .. } => titik(p, kuat),
        Sumber::Panel {
            p,
            ke,
            ukuran,
            radians,
        } => {
            let c = (ke - p)
                .normalize_or_zero()
                .dot((di - p).normalize_or_zero());
            titik(p, radians * (ukuran.x * ukuran.y * c.max(0.)))
        }
        Sumber::Matahari { dari, kuat, .. } => {
            let (w, k) = terpisah(kuat);
            let d = dari.normalize_or(Vec3::Y);
            (di + d * 200., Node::light(Light::directional(w, 0., d)), k)
        }
        Sumber::Sorot {
            p,
            ke,
            kuat,
            luar,
            dalam,
        } => {
            let (w, k) = terpisah(kuat);
            let l = Light::spot(w, 0., luar, 1. - dalam / luar.max(1e-3)).pointing(ke - p);
            (p, Node::light(l).with_position(p), k)
        }
    };
    (k > 1e-5 && j.lihat(di, p)).then_some((n, k))
}

/// Berubah jika jaring, warna, cahaya, atau cara hitungnya berubah.
fn kunci(benda: &[Benda], sumber: &[(usize, Sumber)], atur: &Setelan, gerak: &[Mat4]) -> u64 {
    let mut h = DefaultHasher::new();
    include_str!("latar.rs").hash(&mut h);
    format!("{sumber:?}{gerak:?}{}", atur.arah).hash(&mut h);
    let mut angka = |v: Vec3| v.to_array().map(f32::to_bits).hash(&mut h);
    for i in 0..128 {
        angka(atur.langit.radiance(arah_panorama(i, (16, 8)), 0.4));
    }
    for b in benda {
        b.g.positions.iter().copied().for_each(&mut angka);
        angka(albedo(&b.m, Vec2::splat(0.5)));
        angka(vec3(b.bagian as f32, b.m.opacity, 0.));
        angka(match b.jenis {
            Jenis::Biasa => Vec3::ZERO,
            Jenis::Hantu => Vec3::X,
            Jenis::Pijar(k) => vec3(2., k as f32, 0.),
        });
    }
    h.finish()
}

#[cfg(test)]
mod tests {
    use super::*;

    fn ruang(halang: bool) -> Susun {
        let mut s = Susun::default();
        let putih = Bahan::new(Material::standard(0xffffff), 1.);
        s.kotak(vec3(2., 0.1, 2.), vec3(0., -0.05, 0.), &putih, 0., false);
        if halang {
            s.kotak(vec3(0.6, 0.02, 0.6), vec3(0., 0.5, 0.), &putih, 0., false);
        }
        let kuat = Vec3::splat(PI);
        s.cahaya(
            1,
            Sumber::Matahari {
                dari: Vec3::Y,
                kuat,
                lebar: 0.,
            },
        );
        s
    }
    fn tengah(s: &Susun) -> Sinar {
        let e = hitung(&s.benda, &[], &s.sumber, &Environment::None, 32);
        let p = &s.benda[0].g;
        let i = (0..p.positions.len())
            .filter(|i| p.normals[*i].y > 0.9)
            .min_by(|a, b| {
                let d = |i: usize| p.positions[i].xz_len();
                d(*a).total_cmp(&d(*b))
            })
            .unwrap();
        e[0][i]
    }
    trait Datar {
        fn xz_len(&self) -> f32;
    }
    impl Datar for Vec3 {
        fn xz_len(&self) -> f32 {
            self.x.hypot(self.z)
        }
    }

    #[test]
    fn belah_membatasi_sisi_dan_menjaga_luas() {
        let luas = |g: &Geometry| -> f32 {
            let q = g.indices.as_chunks::<3>().0;
            q.iter()
                .map(|t| {
                    let [a, b, c] = t.map(|i| g.positions[i as usize]);
                    (b - a).cross(c - a).length() * 0.5
                })
                .sum()
        };
        let g = belah(Geometry::plane(1., 0.3), 0.07);
        assert!((luas(&g) - 0.3).abs() < 1e-4);
        for t in g.indices.as_chunks::<3>().0 {
            let p = t.map(|i| g.positions[i as usize]);
            assert!((0..3).all(|k| p[k].distance(p[(k + 1) % 3]) <= 0.0701));
            assert!((p[1] - p[0]).cross(p[2] - p[0]).z > 0.);
        }
    }

    #[test]
    fn dinding_berlubang_tertutup_dan_luasnya_sesuai() {
        let g = berlubang(vec3(4., 3., 0.2), &[[-1., 1., 0., 2.]]);
        let (mut depan, mut volume) = (0., 0.);
        for t in g.indices.as_chunks::<3>().0 {
            let [a, b, c] = t.map(|i| g.positions[i as usize]);
            let n = (b - a).cross(c - a) * 0.5;
            assert!(n.dot(g.normals[t[0] as usize]) > 0.);
            depan += n.z.max(0.);
            volume += a.dot(b.cross(c)) / 6.;
        }
        assert!((depan - 11.).abs() < 1e-3, "{depan}");
        assert!((volume - 2.2).abs() < 1e-3, "{volume}");
    }

    #[test]
    fn matahari_masuk_kelompoknya_dan_terhalang() {
        let terang = tengah(&ruang(false));
        assert!((terang[1].x - PI).abs() < 0.05, "{terang:?}");
        assert_eq!(terang[TETAP], Vec3::ZERO);
        let teduh = tengah(&ruang(true));
        assert!(teduh[1].x < 0.5 * terang[1].x, "{teduh:?}");
    }

    #[test]
    fn simpanan_dipakai_lagi_hanya_dengan_kunci_sama() {
        let jalur = std::env::temp_dir().join(format!("latar-{}.bin", std::process::id()));
        let s = ruang(false);
        let isi = |x: f32| {
            vec![vec![
                [Vec3::splat(x); KELOMPOK];
                s.benda[0].g.positions.len()
            ]]
        };
        simpanan(&jalur, 1, &s.benda, || isi(2.));
        let sama = simpanan(&jalur, 1, &s.benda, || isi(3.));
        let beda = simpanan(&jalur, 2, &s.benda, || isi(4.));
        std::fs::remove_file(&jalur).unwrap();
        assert_eq!((sama[0][0][0].x, beda[0][0][0].x), (2., 4.));
    }
}
