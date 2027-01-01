//! Tokoh Hypoverum dalam ruang 3D. Badan berasal dari satu rumus permukaan, jadi bahu dan
//! pinggul menyatu. Kiri = indeks 0 = sumbu -X. Tokoh menghadap +Z. Tinggi sekitar 1,7 m.
use crate::tinta::*;
use crate::wajah::{Kepala, Mimik, Raut, Waktu};
use fframes::three_d::*;
use fframes::{FFramesContext, Svgr, svgr};
use std::collections::HashMap;
use std::f32::consts::PI;
use std::sync::{Arc, Mutex};

const BATAS_CACHE: usize = 64;

fn q_f32(v: f32) -> i32 {
    (v * 10_000.).round() as i32
}

fn kunci_jas(insinyur: bool, p: &Pose) -> [i32; 19] {
    [
        i32::from(insinyur),
        q_f32(p.pinggul.x),
        q_f32(p.pinggul.y),
        q_f32(p.pinggul.z),
        q_f32(p.dada.x),
        q_f32(p.dada.y),
        q_f32(p.dada.z),
        q_f32(p.tangan[0].x),
        q_f32(p.tangan[0].y),
        q_f32(p.tangan[0].z),
        q_f32(p.tangan[1].x),
        q_f32(p.tangan[1].y),
        q_f32(p.tangan[1].z),
        q_f32(p.siku[0].x),
        q_f32(p.siku[0].y),
        q_f32(p.siku[0].z),
        q_f32(p.siku[1].x),
        q_f32(p.siku[1].y),
        q_f32(p.siku[1].z),
    ]
}

fn kunci_celana(p: &Pose) -> [i32; 12] {
    [
        q_f32(p.pinggul.x),
        q_f32(p.pinggul.y),
        q_f32(p.pinggul.z),
        q_f32(p.kaki[0].x),
        q_f32(p.kaki[0].y),
        q_f32(p.kaki[0].z),
        q_f32(p.kaki[1].x),
        q_f32(p.kaki[1].y),
        q_f32(p.kaki[1].z),
        q_f32(p.lutut.x),
        q_f32(p.lutut.y),
        q_f32(p.lutut.z),
    ]
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Jari {
    Buka,
    Kepal,
    Tunjuk,
}

#[derive(Clone, Debug)]
pub struct Pose {
    pub akar: Vec3,
    pub putar: Quat,
    pub besar: f32,
    pub pinggul: Vec3,
    /// Condong depan, puntir, miring dada (radian).
    pub dada: Vec3,
    /// Angguk, toleh, miring kepala (radian).
    pub kepala: Vec3,
    pub tangan: [Vec3; 2],
    pub siku: [Vec3; 2],
    pub jari: [Jari; 2],
    pub kaki: [Vec3; 2],
    pub tapak: [f32; 2],
    pub lutut: Vec3,
    pub mimik: Mimik,
    pub helm: bool,
}
impl Default for Pose {
    fn default() -> Self {
        Self {
            akar: Vec3::ZERO,
            putar: Quat::IDENTITY,
            besar: 1.,
            pinggul: vec3(0., 0.50, 0.),
            dada: Vec3::ZERO,
            kepala: Vec3::ZERO,
            tangan: [vec3(-0.42, 0.52, 0.08), vec3(0.42, 0.52, 0.08)],
            siku: [vec3(-1., -0.2, -0.6), vec3(1., -0.2, -0.6)],
            jari: [Jari::Buka; 2],
            kaki: [vec3(-0.15, 0., 0.), vec3(0.15, 0., 0.02)],
            tapak: [0.; 2],
            lutut: Vec3::Z,
            mimik: Raut::Senyum.pada(0),
            helm: false,
        }
    }
}
impl Pose {
    pub fn di(mut self, p: Vec3, yaw: f32) -> Self {
        self.akar = p;
        self.putar = Quat::from_rotation_y(yaw);
        self
    }
    pub fn raut(mut self, r: Raut, t: f32) -> Self {
        self.mimik = r.pada((t.max(0.) * 60.) as usize);
        self
    }
    /// Lari: `f` putaran langkah, `k` panjang langkah 0..1.
    pub fn lari(f: f32, k: f32) -> Self {
        let mut p = Self::default();
        let kaki = |f: f32| {
            let a = f * PUTAR;
            let maju = a.cos() * 0.30 * k;
            let angkat = (a.sin().max(0.) * 0.26 + 0.02) * k;
            (
                vec3(0., angkat, maju - 0.02),
                if a.sin() > 0. {
                    0.9 * a.sin() * k
                } else {
                    -0.25 * a.cos() * k
                },
            )
        };
        let (a, b) = (kaki(f), kaki(f + 0.5));
        p.kaki = [a.0 + vec3(-0.11, 0., 0.), b.0 + vec3(0.11, 0., 0.)];
        p.tapak = [a.1, b.1];
        let naik = (f * 2. * PUTAR).sin().abs() * 0.07 * k;
        p.pinggul = vec3(0., 0.50 + naik, 0.);
        let ay = (f * PUTAR).cos();
        p.dada = vec3(0.26 * k, -0.28 * ay * k, 0.04 * (f * PUTAR).sin());
        p.kepala = vec3(-0.16 * k, 0.16 * ay * k, 0.05 * (f * PUTAR + 0.6).sin());
        let t = |s: f32, m: f32| {
            vec3(
                s * (0.34 - 0.06 * m.abs()),
                0.86 + 0.20 * m.max(-0.4) + naik,
                0.10 + 0.36 * m * k,
            )
        };
        p.tangan = [t(-1., -ay), t(1., ay)];
        p.siku = [vec3(-0.6, -0.8, -0.8), vec3(0.6, -0.8, -0.8)];
        p.jari = [Jari::Kepal; 2];
        p
    }
    /// Campur dua pose. Raut mengikuti pose tujuan setelah separuh jalan.
    pub fn campur(&self, b: &Self, u: f32) -> Self {
        let l = |x: Vec3, y: Vec3| x.lerp(y, u);
        Self {
            akar: l(self.akar, b.akar),
            putar: self.putar.slerp(b.putar, u),
            besar: self.besar + (b.besar - self.besar) * u,
            pinggul: l(self.pinggul, b.pinggul),
            dada: l(self.dada, b.dada),
            kepala: l(self.kepala, b.kepala),
            tangan: [
                l(self.tangan[0], b.tangan[0]),
                l(self.tangan[1], b.tangan[1]),
            ],
            siku: [l(self.siku[0], b.siku[0]), l(self.siku[1], b.siku[1])],
            jari: if u < 0.5 { self.jari } else { b.jari },
            kaki: [l(self.kaki[0], b.kaki[0]), l(self.kaki[1], b.kaki[1])],
            tapak: [
                self.tapak[0] + (b.tapak[0] - self.tapak[0]) * u,
                self.tapak[1] + (b.tapak[1] - self.tapak[1]) * u,
            ],
            lutut: l(self.lutut, b.lutut),
            mimik: if u < 0.5 { self.mimik } else { b.mimik },
            helm: self.helm,
        }
    }
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Siapa {
    Utama,
    Insinyur,
    Kawan,
}

pub struct Tokoh {
    kepala: Arc<Geometry>,
    rambut: [Arc<Geometry>; 3],
    pub tangan: [[Arc<Geometry>; 2]; 3],
    pub sepatu: Arc<Geometry>,
    pub manset: Arc<Geometry>,
    kacamata: Arc<Geometry>,
    pub helm: Arc<Geometry>,
    pub baju: std::sync::OnceLock<[Arc<Texture>; 3]>,
    kuas: Arc<Texture>,
    jas_cache: Mutex<HashMap<[i32; 19], Arc<Geometry>>>,
    celana_cache: Mutex<HashMap<[i32; 12], Arc<Geometry>>>,
}
impl std::fmt::Debug for Tokoh {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.write_str("Tokoh")
    }
}

const R: f32 = 0.235;
const KULIT: u32 = 0xf1ede6;

fn sdf_kepala(p: Vec3) -> f32 {
    let q = p / R;
    let mut s = q;
    if q.y < 0. {
        let t = -q.y;
        let pipi = 16. * t * t * (1. - t).max(0.).powi(2);
        let dagu = t.powi(3);
        let l = 1. + (0.045 - 0.018 * q.x) * pipi - 0.04 * dagu;
        s = vec3(
            (q.x + 0.038 * dagu) / l,
            q.y - 0.02 * dagu,
            (q.z - 0.057 * dagu) / (1. - 0.08 * dagu),
        );
    }
    (s.length() - 1.) * R * 0.95
}

/// Helm proyek: tempurung, rusuk tengah dan lidah depan.
fn helm() -> Geometry {
    jaring(
        vec3(-0.36, 0.0, -0.38),
        vec3(0.36, 0.40, 0.46),
        0.0125,
        |p| {
            let q = p - vec3(0., 0.095, 0.);
            let luar = elips(q, vec3(0.268, 0.245, 0.285));
            let rusuk = elips(q, vec3(0.050, 0.268, 0.300)).max(-q.y);
            let tempurung = smin(luar, rusuk, 0.012).max(-q.y);
            let lidah =
                (vec3(q.x, 0., (q.z - 0.05) * 0.86).length() - 0.315).max(q.y.abs() - 0.014);
            smin(tempurung, lidah, 0.018)
                .max(-elips(q + vec3(0., 0.03, 0.), vec3(0.24, 0.235, 0.255)))
        },
        |p| vec2(p.x * 2., p.y * 2.),
    )
}

fn ik(a: Vec3, b: Vec3, l1: f32, l2: f32, arah: Vec3) -> (Vec3, Vec3) {
    let d = b - a;
    let n = d.length().clamp(0.06, (l1 + l2) * 0.995);
    let u = d.normalize_or(Vec3::NEG_Y);
    let x = (l1 * l1 - l2 * l2 + n * n) / (2. * n);
    let h = (l1 * l1 - x * x).max(0.).sqrt();
    let t = (arah - u * arah.dot(u)).normalize_or(Vec3::Z);
    (a + u * x + t * h, a + u * n)
}

fn baju<'a>(siapa: Siapa) -> Svgr<'a> {
    let (kain, gelap, dasi, kemeja) = match siapa {
        Siapa::Utama => ("#d9692b", "#a8451a", "#22566b", "#f4efe2"),
        Siapa::Insinyur => ("#e6dcc4", "#b7a988", "#a03a2c", "#cfe0e2"),
        Siapa::Kawan => ("#3f7f78", "#275650", "#f0b93a", "#f6ead8"),
    };
    svgr!(<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 500" width="1024" height="512">
        <rect x="0" y="0" width="1000" height="500" fill={kain}/>
        <path d="M190 -10 L310 -10 L262 250 L250 262 L238 250Z" fill={kemeja}/>
        <path d="M238 30 L262 30 L258 62 L272 200 L250 236 L228 200 L242 62Z" fill={dasi}/>
        <path d="M238 34 L262 34 L258 62 L242 62Z M231 110 L268 84 L269 98 L230 126Z M229 160 L271 134 L272 148 L228 176Z" fill="#00000030"/>
        <path d="M186 -10 L150 90 L176 108 L160 122 L240 262 L250 268 L206 70Z" fill={gelap} stroke="#241613" stroke-width="5" stroke-linejoin="round"/>
        <path d="M314 -10 L350 90 L324 108 L340 122 L260 262 L250 268 L294 70Z" fill={gelap} stroke="#241613" stroke-width="5" stroke-linejoin="round"/>
        <path d="M250 262 Q254 380 248 510" fill="none" stroke="#241613" stroke-width="5"/>
        <circle cx="262" cy="292" r="8" fill="#2c1c18"/><circle cx="262" cy="350" r="8" fill="#2c1c18"/>
        <path d="M304 168 L346 160 L348 172 L306 180Z" fill={gelap} stroke="#241613" stroke-width="4"/>
        <path d="M308 166 L314 144 L324 160 L334 142 L340 160Z" fill={dasi} stroke="#241613" stroke-width="3"/>
        <path d="M150 330 L212 340 L210 352 L150 342Z M350 330 L288 340 L290 352 L350 342Z" fill={gelap} stroke="#241613" stroke-width="4"/>
        <path d="M140 200 Q176 230 214 226 Q176 240 140 200Z M360 210 Q330 240 292 238 Q330 250 360 210Z M150 400 Q190 420 226 404 Q190 432 150 400Z" fill="#24161399"/>
        <path d="M750 0 L750 500" stroke="#24161388" stroke-width="5"/>
        <path d="M660 120 Q720 160 740 260 Q706 170 660 120Z M840 130 Q790 170 762 280 Q800 180 840 130Z" fill="#24161388"/>
    </svg>)
}

impl Tokoh {
    pub fn new(kuas: Arc<Texture>) -> Self {
        let kepala = jaring(
            Vec3::splat(-0.27),
            Vec3::splat(0.27),
            0.0125,
            sdf_kepala,
            |p| {
                if p.z > 0. {
                    vec2(0.5 + p.x / R / 2.3, 0.5 - p.y / R / 2.3)
                } else {
                    vec2(0.5 + p.x / R / 2.3, 0.02)
                }
            },
        );
        let uv = |p: Vec3| vec2(p.x * 2., p.y * 2.);
        let rambut = |jenis: usize| {
            // Kulit rambut menipis di garis dahi. Helai membentuk alur dan ujung bergerigi.
            jaring(
                vec3(-0.33, -0.22, -0.40),
                vec3(0.33, 0.44, 0.36),
                0.0105,
                |p| {
                    let q = p / R;
                    let arah = match jenis {
                        0 => q.x * 1.0 + q.z * 0.35,
                        1 => q.x * 0.8 - q.z * 0.6,
                        _ => q.z * 0.5 + q.x * 0.2,
                    };
                    let helai = |f: f32| 1. - (arah * f).sin().abs();
                    let samping = q.x.abs();
                    let gerigi = 0.10 * ((q.x * 11. + q.z * 6.).sin()).abs();
                    let garis = match jenis {
                        1 => 0.42 + 0.30 * q.z - gerigi * 0.6,
                        0 => 0.30 + 0.42 * q.z - 0.16 * q.x - gerigi,
                        _ => 0.26 + 0.42 * q.z + 0.10 * (q.x * 2.).cos() - gerigi * 0.5,
                    } - 0.55 * (samping - 0.80).max(0.) * 2.2;
                    let naik = (q.y - garis).max(0.);
                    let tebal =
                        0.985 + 0.17 * (naik * 2.4).min(1.) - 0.055 * helai(9.) - 0.02 * helai(23.);
                    let topi =
                        ((q * vec3(1., 0.97, 1.)).length() - tebal).max((garis - q.y) * 0.75);
                    let d = match jenis {
                        0 => {
                            // Jambul: tiga helai tebal menyapu ke samping.
                            let mut d = topi;
                            for (a, b, r1, r2) in [
                                (vec3(-0.42, 0.88, 0.50), vec3(0.62, 1.12, 0.62), 0.20, 0.05),
                                (vec3(-0.30, 1.00, 0.25), vec3(0.74, 1.24, 0.30), 0.22, 0.05),
                                (
                                    vec3(-0.20, 0.98, -0.10),
                                    vec3(0.72, 1.10, -0.12),
                                    0.22,
                                    0.06,
                                ),
                            ] {
                                let m = (a + b) * 0.5 + vec3(0., 0.20, 0.06);
                                let rm = (r1 + r2) * 0.62;
                                d = smin(
                                    d,
                                    smin(batang(q, a, m, r1, rm), batang(q, m, b, rm, r2), 0.14),
                                    0.05,
                                );
                            }
                            d
                        }
                        1 => topi.max(q.y - 0.80 - 0.35 * samping),
                        _ => {
                            let c = q - vec3(0., 1.22, -0.30);
                            let pilin = 0.03 * ((c.y * 5. + c.x.atan2(c.z) * 2.) * 2.).sin();
                            smin(topi, c.length() - 0.36 - pilin, 0.05)
                        }
                    };
                    d * R * 0.75
                },
                uv,
            )
        };
        let tangan = |j: Jari, cermin: f32| {
            // Telapak menghadap ke tubuh, jari ke -Y, ibu jari ke +Z.
            jaring(
                vec3(-0.12, -0.24, -0.13),
                vec3(0.12, 0.07, 0.16),
                0.0085,
                |p| {
                    let p = vec3(p.x * cermin, p.y, p.z);
                    let mut d = elips(p - vec3(0., -0.055, 0.), vec3(0.036, 0.062, 0.058));
                    for i in 0..4 {
                        let z = 0.042 - 0.028 * i as f32;
                        let pj = [0.062, 0.072, 0.066, 0.050][i];
                        let a = vec3(0., -0.095, z);
                        let lurus = j == Jari::Buka || (j == Jari::Tunjuk && i == 0);
                        let f = if lurus {
                            let b = a + vec3(
                                -0.012,
                                -pj,
                                (z * 0.5) * if j == Jari::Buka { 1. } else { 0.2 },
                            );
                            batang(p, a, b, 0.0185, 0.0150)
                        } else {
                            let b = a + vec3(-0.034, -0.020, 0.);
                            batang(p, a, b, 0.021, 0.020).min(batang(
                                p,
                                b,
                                b + vec3(-0.012, 0.045, 0.),
                                0.020,
                                0.018,
                            ))
                        };
                        d = smin(d, f, 0.008);
                    }
                    let (a, b) = if j == Jari::Buka {
                        (vec3(0., -0.035, 0.045), vec3(-0.018, -0.085, 0.105))
                    } else {
                        (vec3(-0.01, -0.04, 0.045), vec3(-0.052, -0.095, 0.030))
                    };
                    smin(d, batang(p, a, b, 0.022, 0.017), 0.012)
                },
                uv,
            )
        };
        let sepatu = jaring(
            vec3(-0.12, -0.08, -0.14),
            vec3(0.12, 0.13, 0.25),
            0.012,
            |p| {
                let d = smin(
                    elips(p - vec3(0., 0.0, 0.07), vec3(0.085, 0.075, 0.145)),
                    elips(p - vec3(0., 0.02, -0.03), vec3(0.078, 0.095, 0.095)),
                    0.04,
                );
                d.max(-(p.y + 0.055))
            },
            uv,
        );
        let kaca = Geometry::merge([
            Geometry::torus(0.062, 0.0085, 8, 28).translate(-0.108, 0., 0.),
            Geometry::torus(0.062, 0.0085, 8, 28).translate(0.108, 0., 0.),
            Geometry::cylinder(0.006, 0.006, 0.095, 8).rotate_z(PI / 2.),
        ]);
        let dua = |j| [Arc::new(tangan(j, 1.)), Arc::new(tangan(j, -1.))];
        Self {
            kepala: Arc::new(kepala),
            rambut: [0, 1, 2].map(|i| Arc::new(rambut(i))),
            tangan: [dua(Jari::Buka), dua(Jari::Kepal), dua(Jari::Tunjuk)],
            sepatu: Arc::new(sepatu),
            manset: Arc::new(Geometry::cylinder(0.070, 0.074, 0.055, 20)),
            kacamata: Arc::new(kaca),
            helm: Arc::new(helm()),
            baju: std::sync::OnceLock::new(),
            kuas,
            jas_cache: Mutex::new(HashMap::new()),
            celana_cache: Mutex::new(HashMap::new()),
        }
    }

    /// Tekstur muka untuk mimik ini.
    pub fn muka(
        &self,
        ctx: &FFramesContext<'_, '_>,
        m: Mimik,
        siapa: Siapa,
        id: u32,
        px: u32,
    ) -> Option<Arc<Texture>> {
        let k = Kepala {
            pusat: [0., 0.],
            r: 100.,
            miring: 0.,
            kumis: (siapa == Siapa::Insinyur).then_some(["#8d8078", "#c9bdb2"]),
            waktu: Waktu::Netral,
        };
        let isi = k.gambar(m, 420., id);
        let g = svgr!(<svg xmlns="http://www.w3.org/2000/svg" viewBox="-115 -115 230 230" width="768" height="768">
            <rect x="-115" y="-115" width="230" height="230" fill="#f1ede6"/>
            <path d="M-96 26 Q-88 40 -70 38 Q-60 34 -66 28 Q-82 24 -96 26Z M96 26 Q88 40 70 38 Q60 34 66 28 Q82 24 96 26Z" fill="#f0b9a2" opacity="0.55"/>
            {isi}
        </svg>);
        ctx.render_svgr(g, px, px)
            .map(|i| Arc::new(Texture::from_image(&i)))
    }

    /// Raut tanpa latar, untuk ditempel pada benda. Bidangnya persegi.
    pub fn raut_lepas(
        &self,
        ctx: &FFramesContext<'_, '_>,
        m: Mimik,
        id: u32,
        px: u32,
    ) -> Option<Arc<Texture>> {
        let k = Kepala {
            pusat: [0., 0.],
            r: 100.,
            miring: 0.,
            kumis: None,
            waktu: Waktu::Netral,
        };
        let isi = k.gambar(m, 420., id);
        let g = svgr!(<svg xmlns="http://www.w3.org/2000/svg" viewBox="-115 -115 230 230" width="768" height="768">{isi}</svg>);
        ctx.render_svgr(g, px, px)
            .map(|i| Arc::new(Texture::from_image(&i)))
    }
    /// Tangan lepas. `arah` menuju ujung jari, `telapak` arah hadap telapak.
    #[allow(clippy::too_many_arguments)]
    pub fn tangan_di(
        &self,
        s: &mut Scene,
        induk: Option<NodeId>,
        p: Vec3,
        arah: Vec3,
        telapak: Vec3,
        k: f32,
        j: Jari,
        kanan: bool,
    ) {
        let yy = -arah.normalize_or(Vec3::Y);
        let sisi = if kanan { -telapak } else { telapak };
        let zz = sisi.cross(yy).normalize_or(Vec3::Z);
        let xx = yy.cross(zz);
        let rot = Quat::from_mat3(&Mat3::from_cols(xx, yy, zz));
        let j = match j {
            Jari::Buka => 0,
            Jari::Kepal => 1,
            Jari::Tunjuk => 2,
        };
        let n = Node::mesh(self.tangan[j][usize::from(!kanan)].clone(), polos(KULIT))
            .with_position(p)
            .with_rotation(rot)
            .scaled(k);
        match induk {
            Some(i) => s.add_to(i, n),
            None => s.add(n),
        };
    }
    /// Lengan sudut pandang orang pertama: lengan jas hijau dari siku ke ujung jari.
    #[allow(clippy::too_many_arguments)]
    pub fn lengan_pov(
        &self,
        s: &mut Scene,
        siku: Vec3,
        ujung: Vec3,
        telapak: Vec3,
        j: Jari,
        kanan: bool,
    ) {
        let d = (ujung - siku).normalize_or(Vec3::Z);
        let w = ujung - d * 0.20;
        s.add(
            Node::mesh(
                Geometry::cylinder(0.062, 0.095, (w - siku).length(), 28),
                cat(0xd9692b, &self.kuas),
            )
            .with_position((w + siku) * 0.5)
            .with_rotation(Quat::from_rotation_arc(Vec3::Y, d)),
        );
        s.add(
            Node::mesh(self.manset.clone(), polos(0xfaf6ea))
                .with_position(w + d * 0.012)
                .with_rotation(Quat::from_rotation_arc(Vec3::Y, d)),
        );
        self.tangan_di(s, None, w + d * 0.03, d, telapak, 1.12, j, kanan);
    }

    /// Pasang tokoh. Mengembalikan titik kepala dan kedua tangan di ruang dunia.
    pub fn taruh(
        &self,
        ctx: &FFramesContext<'_, '_>,
        s: &mut Scene,
        p: &Pose,
        siapa: Siapa,
        id: u32,
    ) -> (Vec3, [Vec3; 2]) {
        self.taruh_px(ctx, s, p, siapa, id, 640)
    }
    pub fn taruh_px(
        &self,
        ctx: &FFramesContext<'_, '_>,
        s: &mut Scene,
        p: &Pose,
        siapa: Siapa,
        id: u32,
        px: u32,
    ) -> (Vec3, [Vec3; 2]) {
        let kain = self.baju.get_or_init(|| {
            [Siapa::Utama, Siapa::Insinyur, Siapa::Kawan].map(|w| {
                Arc::new(ctx.render_svgr(baju(w), 1024, 512).map_or_else(
                    || Texture::from_fn(2, 2, |_, _| Rgb::hex(0x5d8a4a)),
                    |i| Texture::from_image(&i),
                ))
            })
        });
        let (ic, celana, rambut, sepatu) = match siapa {
            Siapa::Utama => (0, 0x34506a, 0x3b241c, 0x4a2c1c),
            Siapa::Insinyur => (1, 0x55606e, 0xb9b1a6, 0x3a2c28),
            Siapa::Kawan => (2, 0x263a66, 0x4a2a22, 0x31242a),
        };
        let g = s.add(
            Node::group()
                .with_position(p.akar)
                .with_rotation(p.putar)
                .scaled(p.besar),
        );
        let h = p.pinggul;
        let q = Quat::from_rotation_y(p.dada.y)
            * Quat::from_rotation_x(p.dada.x)
            * Quat::from_rotation_z(p.dada.z);
        let panjang = if siapa == Siapa::Insinyur { 0.24 } else { 0.13 };
        let bahu = [-1., 1.].map(|k: f32| h + q * vec3(k * 0.185, 0.545, 0.));
        let lengan: [(Vec3, Vec3); 2] =
            std::array::from_fn(|i| ik(bahu[i], p.tangan[i], 0.30, 0.30, q * p.siku[i]));
        let k_jas = kunci_jas(siapa == Siapa::Insinyur, p);
        let geo = self
            .jas_cache
            .lock()
            .ok()
            .and_then(|c| c.get(&k_jas).cloned())
            .unwrap_or_else(|| {
                let (h1, h2) = (h + vec3(0., -0.02, 0.), h + q * vec3(0., 0.36, 0.01));
                let dq = q.inverse();
                let badan = |x: Vec3| {
                    let y = vec3(x.x, x.y, x.z * 1.12);
                    let mut d = batang(
                        y,
                        vec3(h1.x, h1.y, h1.z * 1.12),
                        vec3(h2.x, h2.y, h2.z * 1.12),
                        0.262,
                        0.185,
                    );
                    d = smin(d, batang(x, bahu[0], bahu[1], 0.098, 0.098), 0.12);
                    (d * 0.93).max(h.y - panjang - x.y)
                };
                let tang = |x: Vec3, i: usize| {
                    let (e, w) = lengan[i];
                    smin(
                        batang(x, bahu[i], e, 0.094, 0.076),
                        batang(x, e, w, 0.076, 0.066),
                        0.025,
                    )
                };
                let jas = |x: Vec3| {
                    let mut d = badan(x);
                    for (i, b) in bahu.iter().enumerate() {
                        let k = 0.075 * (1. - (x - *b).length() / 0.26).max(0.) + 0.004;
                        d = smin(d, tang(x, i), k);
                    }
                    d
                };
                let mut lo = h - vec3(0.36, panjang + 0.05, 0.36);
                let mut hi = h + vec3(0.36, 0.72, 0.36);
                for (e, w) in lengan {
                    for v in [e, w] {
                        lo = lo.min(v - Vec3::splat(0.13));
                        hi = hi.max(v + Vec3::splat(0.13));
                    }
                }
                let baru = Arc::new(jaring(lo, hi, 0.0225, jas, |x| {
                    if tang(x, 0).min(tang(x, 1)) < badan(x) {
                        return vec2(
                            if x.x < h.x { 0.055 } else { 0.445 } + 0.01 * (x.y * 9.).sin(),
                            0.24 + 0.05 * (x.y * 5.).sin(),
                        );
                    }
                    let l = dq * (x - h);
                    let v = (0.66 - l.y) / 0.86;
                    if l.z > 0. {
                        vec2((0.5 + l.x / 1.0) * 0.5, v)
                    } else {
                        vec2(0.5 + (0.5 - l.x / 1.0) * 0.5, v)
                    }
                }));
                if let Ok(mut c) = self.jas_cache.lock() {
                    if c.len() >= BATAS_CACHE {
                        c.clear();
                    }
                    c.insert(k_jas, baru.clone());
                }
                baru
            });
        s.add_to(g, Node::mesh(geo, cat(0xffffff, &kain[ic])));
        // Celana dan sepatu.
        let paha = [-1., 1.].map(|k: f32| h + vec3(k * 0.115, -0.05, 0.));
        let kaki: [(Vec3, Vec3); 2] = std::array::from_fn(|i| {
            ik(
                paha[i],
                p.kaki[i] + vec3(0., 0.085, 0.),
                0.235,
                0.235,
                p.lutut + vec3(if i == 0 { -0.15 } else { 0.15 }, 0., 0.),
            )
        });
        let k_cel = kunci_celana(p);
        let geo_cel = self
            .celana_cache
            .lock()
            .ok()
            .and_then(|c| c.get(&k_cel).cloned())
            .unwrap_or_else(|| {
                let cel = |x: Vec3| {
                    let mut d = elips(x - h - vec3(0., -0.02, 0.), vec3(0.235, 0.15, 0.20));
                    for i in 0..2 {
                        let (k, a) = kaki[i];
                        let l = smin(
                            batang(x, paha[i], k, 0.122, 0.100),
                            batang(x, k, a, 0.100, 0.090),
                            0.03,
                        );
                        d = smin(d, l, 0.02);
                    }
                    d
                };
                let mut lo = h - Vec3::splat(0.27);
                let mut hi = h + vec3(0.27, 0.16, 0.27);
                for (e, w) in kaki {
                    for v in [e, w] {
                        lo = lo.min(v - Vec3::splat(0.14));
                        hi = hi.max(v + Vec3::splat(0.14));
                    }
                }
                let baru = Arc::new(jaring(lo, hi, 0.0245, cel, |x| vec2(x.x * 2., x.y * 2.)));
                if let Ok(mut c) = self.celana_cache.lock() {
                    if c.len() >= BATAS_CACHE {
                        c.clear();
                    }
                    c.insert(k_cel, baru.clone());
                }
                baru
            });
        s.add_to(g, Node::mesh(geo_cel, cat(celana, &self.kuas)));
        for (i, k) in kaki.iter().enumerate() {
            s.add_to(
                g,
                Node::mesh(self.sepatu.clone(), polos(sepatu))
                    .with_position(k.1 - vec3(0., 0.032, 0.))
                    .with_rotation(
                        Quat::from_rotation_y(if i == 0 { -0.22 } else { 0.22 })
                            * Quat::from_rotation_x(p.tapak[i]),
                    ),
            );
        }
        // Tangan mengikuti arah lengan bawah.
        let mut ujung = [Vec3::ZERO; 2];
        for i in 0..2 {
            let (e, w) = lengan[i];
            let bawah = (w - e).normalize_or(Vec3::NEG_Y);
            let dalam = if i == 0 { Vec3::NEG_X } else { Vec3::X };
            let zz = (q * Vec3::Z + Vec3::Y * 0.35).normalize();
            let yy = -bawah;
            let mut xx = yy.cross(zz).normalize_or(dalam);
            let zz = xx.cross(yy).normalize_or(Vec3::Z);
            xx = yy.cross(zz);
            let rot = Quat::from_mat3(&Mat3::from_cols(xx, yy, zz));
            let j = match p.jari[i] {
                Jari::Buka => 0,
                Jari::Kepal => 1,
                Jari::Tunjuk => 2,
            };
            s.add_to(
                g,
                Node::mesh(self.tangan[j][1 - i].clone(), polos(KULIT))
                    .with_position(w + bawah * 0.045)
                    .with_rotation(rot)
                    .scaled(1.16),
            );
            s.add_to(
                g,
                Node::mesh(self.manset.clone(), polos(0xfaf6ea))
                    .with_position(w + bawah * 0.022)
                    .with_rotation(rot),
            );
            ujung[i] = p.akar + p.putar * ((w + bawah * 0.13) * p.besar);
        }
        // Kepala.
        let kq = q
            * Quat::from_rotation_y(p.kepala.y)
            * Quat::from_rotation_x(p.kepala.x)
            * Quat::from_rotation_z(p.kepala.z);
        let kp = h + q * vec3(0., 0.645, 0.01) + kq * vec3(0., 0.225, 0.02);
        let kn = s.add_to(g, Node::group().with_position(kp).with_rotation(kq));
        let bahan = self
            .muka(ctx, p.mimik, siapa, id, px)
            .map_or_else(|| polos(KULIT), |t| cat(0xffffff, &t));
        s.add_to(kn, Node::mesh(self.kepala.clone(), bahan));
        if p.helm {
            // Rambut pendek di bawah helm, lalu tempurung kuning.
            s.add_to(
                kn,
                Node::mesh(self.rambut[1].clone(), polos(rambut)).scaled(0.97),
            );
            s.add_to(
                kn,
                Node::mesh(self.helm.clone(), polos(0xffc62e)).rotate_x(-0.10),
            );
        } else {
            s.add_to(kn, Node::mesh(self.rambut[ic].clone(), polos(rambut)));
        }
        if siapa == Siapa::Insinyur {
            s.add_to(
                kn,
                Node::mesh(self.kacamata.clone(), polos(0x2b2020)).at(0., -0.02, 0.236),
            );
        }
        // Kerah.
        s.add_to(
            g,
            Node::mesh(
                Geometry::torus(0.112, 0.027, 10, 28).rotate_x(PI / 2.),
                polos(0xfaf6ea),
            )
            .with_position(h + q * vec3(0., 0.625, 0.01))
            .with_rotation(q),
        );
        (p.akar + p.putar * (kp * p.besar), ujung)
    }
}

#[cfg(test)]
mod uji {
    use super::*;

    #[test]
    fn kunci_pose_membedakan_perubahan_dan_menyamakan_pose_identik() {
        let a = Pose::default();
        let mut b = Pose::default();
        assert_eq!(kunci_jas(false, &a), kunci_jas(false, &b));
        assert_ne!(kunci_jas(false, &a), kunci_jas(true, &b));
        assert_eq!(kunci_celana(&a), kunci_celana(&b));
        b.tangan[0].x += 0.05;
        assert_ne!(kunci_jas(false, &a), kunci_jas(false, &b));
        b.kaki[1].z += 0.05;
        assert_ne!(kunci_celana(&a), kunci_celana(&b));
    }
}
