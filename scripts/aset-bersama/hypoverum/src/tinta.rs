//! Tiga lapisan 3D (warna, cahaya + jarak, arah permukaan) digabung menjadi gambar bertinta.
use fframes::three_d::*;
use fframes::{Frame, Shader, ShaderUniforms, Svgr, svgr};
use std::f32::consts::PI;
use std::sync::Arc;

/// Suasana satu bidikan. Warna dalam sRGB 0..1.
#[derive(Clone, Debug)]
pub struct Rupa {
    pub gelap: [f32; 3],
    pub terang: [f32; 3],
    /// Warna kabut dan kekuatannya di jarak terjauh.
    pub kabut: [f32; 4],
    pub lampu: [f32; 3],
    pub garis: f32,
    /// Jarak saat kabut penuh, meter.
    pub jauh: f32,
    pub matahari: Vec3,
    pub kuat: f32,
    /// Pusat dan setengah sisi kotak bayangan.
    pub bayang: (Vec3, f32),
    pub rim: [f32; 3],
    /// Jarak fokus dalam meter dan radius kabur maksimum dalam piksel kanvas.
    pub fokus: Option<(f32, f32)>,
    pub pijar: f32,
    pub vinyet: f32,
    pub gerak: [f32; 3],
    pub jenuh: f32,
    pub nada_gelap: [f32; 3],
    pub kontras: f32,
    pub nada_terang: [f32; 3],
    pub cerah: f32,
}
impl Default for Rupa {
    fn default() -> Self {
        Self {
            gelap: [0.42, 0.50, 0.62],
            terang: [1.0, 0.98, 0.93],
            kabut: [0.62, 0.72, 0.76, 0.8],
            lampu: [1.0, 0.72, 0.38],
            garis: 2.1,
            jauh: 120.,
            matahari: vec3(-4., 6., 5.),
            kuat: 3.1,
            bayang: (Vec3::ZERO, 12.),
            rim: [-5., -5., 0.5],
            fokus: None,
            pijar: 0.5,
            vinyet: 0.42,
            gerak: [0.; 3],
            jenuh: 1.10,
            nada_gelap: [0.42, 0.52, 0.62],
            kontras: 0.9,
            nada_terang: [1.0, 1.0, 0.97],
            cerah: 1.04,
        }
    }
}
impl Rupa {
    /// Warnai satu kelompok lembaran netral dengan cahaya utama latar 3D.
    /// Sertakan mimik dalam kelompok. Gunakan ID berbeda untuk tiap kelompok.
    /// Gambar bayangan berarah pada pose sebelum menerapkan warna ini.
    pub fn cahaya_lembar<'a>(&self, isi: Svgr<'a>, id: u32) -> Svgr<'a> {
        let [r, g, b] = self.terang;
        let matriks = format!("{r} 0 0 0 0 0 {g} 0 0 0 0 0 {b} 0 0 0 0 0 1 0");
        svgr!(<g>
            <defs>
                <filter id={format!("cahaya-{id}")} color-interpolation-filters="sRGB">
                    <feColorMatrix type="matrix" values={matriks} />
                </filter>
            </defs>
            <g filter={format!("url(#cahaya-{id})")}>{isi}</g>
        </g>)
    }

    /// Langit badai kehijauan, laut menutup cahaya.
    pub fn badai() -> Self {
        Self {
            gelap: [0.34, 0.44, 0.54],
            terang: [1.0, 0.95, 0.85],
            kabut: [0.60, 0.70, 0.71, 0.85],
            matahari: vec3(-5., 6., 4.),
            ..Self::default()
        }
    }
    /// Malam di luar ruang. Sisakan cahaya hangat untuk lampu setempat.
    pub fn malam() -> Self {
        Self {
            gelap: [0.18, 0.24, 0.42],
            terang: [0.70, 0.80, 1.0],
            kabut: [0.11, 0.17, 0.30, 0.8],
            lampu: [1.0, 0.67, 0.32],
            nada_gelap: [0.27, 0.36, 0.57],
            pijar: 0.22,
            jenuh: 0.93,
            ..Self::default()
        }
    }
    pub fn siang() -> Self {
        Self {
            gelap: [0.46, 0.55, 0.72],
            terang: [1.0, 0.98, 0.91],
            kabut: [0.66, 0.80, 0.90, 0.75],
            kuat: 3.45,
            pijar: 0.25,
            ..Self::default()
        }
    }
    pub fn senja() -> Self {
        Self {
            gelap: [0.40, 0.38, 0.56],
            terang: [1.04, 0.88, 0.70],
            kabut: [0.93, 0.70, 0.52, 0.75],
            matahari: vec3(-6., 3., -2.),
            rim: [-6., -4., 0.9],
            nada_terang: [1.07, 0.99, 0.90],
            ..Self::default()
        }
    }
    /// Ruang tertutup yang diterangi lampu.
    pub fn dalam() -> Self {
        Self {
            gelap: [0.30, 0.32, 0.44],
            terang: [0.98, 0.93, 0.84],
            kabut: [0.10, 0.12, 0.17, 0.5],
            jauh: 30.,
            matahari: vec3(1.5, 5., 3.),
            nada_gelap: [0.36, 0.42, 0.60],
            vinyet: 0.6,
            ..Self::default()
        }
    }
    pub fn laut_dalam() -> Self {
        Self {
            gelap: [0.20, 0.38, 0.50],
            terang: [0.55, 0.86, 0.90],
            kabut: [0.03, 0.15, 0.22, 1.0],
            jauh: 26.,
            matahari: vec3(-1., 8., 2.),
            nada_gelap: [0.25, 0.50, 0.62],
            nada_terang: [0.95, 1.03, 1.03],
            vinyet: 0.75,
            pijar: 0.9,
            ..Self::default()
        }
    }
}

#[derive(Debug)]
pub struct Lukis {
    warna: Renderer,
    data: Renderer,
    tinta: Shader,
    akhir: Shader,
    skala: f32,
    kanvas_w: u32,
    kanvas_h: u32,
}

/// Bahan tanpa cahaya dan tanpa garis tepi, untuk stiker, kaca dan langit.
pub fn tempel(warna: u32) -> Material {
    Material::unlit(warna).no_fog()
}
/// Permukaan yang menyala di bidang gelap.
pub fn nyala(warna: u32) -> Material {
    Material::standard(warna).emissive(0xffffff, 1.)
}
pub fn cat(warna: u32, t: &Arc<Texture>) -> Material {
    Material::standard(warna).map(t.clone())
}
/// Buih: hanya siluet yang bertinta, tanpa garis di lipatan.
pub fn busa_air(warna: u32) -> Material {
    Material {
        env_intensity: 0.,
        ..Material::standard(warna)
    }
}
pub fn polos(warna: u32) -> Material {
    Material::standard(warna)
}

impl Lukis {
    pub fn new(lebar: u32, tinggi: u32) -> Self {
        let (kanvas_w, kanvas_h) = if lebar >= tinggi {
            (1920, 1080)
        } else {
            (1080, 1920)
        };
        let r = Renderer::new(lebar, tinggi).tone_mapping(ToneMapping::Linear);
        Self {
            warna: r.clone(),
            data: r,
            tinta: Shader::sksl(include_str!("tinta.sksl")),
            akhir: Shader::sksl(include_str!("akhir.sksl")),
            skala: lebar as f32 / kanvas_w as f32,
            kanvas_w,
            kanvas_h,
        }
    }
    pub fn shader(&self) -> [&Shader; 2] {
        [&self.tinta, &self.akhir]
    }

    pub fn gambar<'a>(&self, frame: &Frame, s: &Scene, cam: &Camera, r: &Rupa) -> Svgr<'a> {
        let cam = (*cam).clip(0.04, 900.);
        let mut a = s.clone();
        let mut b = s.clone();
        let mut n = s.clone();
        for i in 0..s.len() as u32 {
            let id = NodeId(i);
            let Some(m) = s[id].as_mesh() else { continue };
            let asal = m.material.clone();
            let tanpa = asal.shading == Shading::Unlit;
            let terang = asal.emissive_intensity > 0. && asal.emissive.r() > 0.;
            if let Some(x) = a[id].material_mut() {
                x.shading = Shading::Unlit;
                x.emissive = Rgb::BLACK;
                x.fog = false;
            }
            if tanpa {
                b[id].visible = false;
                n[id].visible = false;
                continue;
            }
            for x in [&mut b, &mut n] {
                if let Some(mm) = x[id].mesh_mut()
                    && let Some(ins) = mm.instances.clone()
                    && !ins.colors.is_empty()
                {
                    mm.instances = Some(Arc::new(Instances::new(ins.transforms.iter().copied())));
                }
            }
            if let Some(x) = b[id].material_mut() {
                *x = Material::standard(if terang { 0x000000 } else { 0xffffff })
                    .roughness(1.)
                    .side(asal.side);
                if terang {
                    *x = x.clone().emissive(Rgb::srgb(1., 0., 0.), 1.);
                }
            }
            if let Some(x) = n[id].material_mut() {
                *x = if asal.env_intensity == 0. {
                    Material::unlit(Rgb::srgb(0.5, 0.75, 0.9))
                        .side(asal.side)
                        .no_fog()
                } else {
                    Material::normals().side(asal.side).no_fog()
                };
            }
        }
        b.environment = Environment::None;
        b.fog = Some(Fog::Linear {
            color: Rgb::srgb(0., 0., 1.),
            near: 0.,
            far: r.jauh,
        });
        let (c, h) = r.bayang;
        let mut sun = Light::sun(Rgb::srgb(1., 0., 0.), r.kuat, r.matahari);
        if let Light::Directional(ref mut l) = sun {
            l.shadow = Some(Shadow {
                map_size: 2048,
                softness: 1.2,
                bounds: Some(Aabb {
                    min: c - Vec3::splat(h),
                    max: c + Vec3::splat(h),
                }),
                ..Default::default()
            });
        }
        b.add(Node::light(sun));
        a.fog = None;
        n.fog = None;
        let (ia, ib, inn) = (
            self.warna.render(&a, &cam),
            self.data.render(&b, &cam),
            self.data.render(&n, &cam),
        );
        let k = &r.kabut;
        let satu = self.tinta.draw(
            frame,
            ShaderUniforms::new()
                .image("iA", &ia)
                .image("iB", &ib)
                .image("iN", &inn)
                .float("S", self.skala)
                .float("uGaris", r.garis)
                .float4("uGelap", r.gelap[0], r.gelap[1], r.gelap[2], 1.)
                .float4("uTerang", r.terang[0], r.terang[1], r.terang[2], 1.)
                .float4("uKabut", k[0], k[1], k[2], k[3])
                .float4("uLampu", r.lampu[0], r.lampu[1], r.lampu[2], 1.)
                .float4("uRim", r.rim[0], r.rim[1], r.rim[2], 0.),
        );
        let (fz, fk) = r.fokus.unwrap_or((1., 0.));
        let dua = self.akhir.draw(
            frame,
            ShaderUniforms::new()
                .image("iB", &ib)
                .float("S", self.skala)
                .float4("uFokus", (fz / r.jauh).min(1.), fk, r.pijar, r.vinyet)
                .float4("uGerak", r.gerak[0], r.gerak[1], r.gerak[2], r.jenuh)
                .float4(
                    "uNada",
                    r.nada_gelap[0],
                    r.nada_gelap[1],
                    r.nada_gelap[2],
                    r.kontras,
                )
                .float4(
                    "uHangat",
                    r.nada_terang[0],
                    r.nada_terang[1],
                    r.nada_terang[2],
                    r.cerah,
                ),
        );
        let (cw, ch) = (self.kanvas_w, self.kanvas_h);
        svgr!(<g>
            <image href={satu.href()} x="0" y="0" width={cw} height={ch} />
            <image href={dua.href()} x="0" y="0" width={cw} height={ch} />
        </g>)
    }
}

// ---------------------------------------------------------------- jaring permukaan dari rumus

pub fn smin(a: f32, b: f32, k: f32) -> f32 {
    let h = (0.5 + 0.5 * (b - a) / k.max(1e-4)).clamp(0., 1.);
    b + (a - b) * h - k * h * (1. - h)
}
/// Kapsul yang meruncing dari `r1` ke `r2`.
pub fn batang(p: Vec3, a: Vec3, b: Vec3, r1: f32, r2: f32) -> f32 {
    let (pa, ba) = (p - a, b - a);
    let h = (pa.dot(ba) / ba.length_squared().max(1e-6)).clamp(0., 1.);
    (pa - ba * h).length() - (r1 + (r2 - r1) * h)
}
pub fn elips(p: Vec3, r: Vec3) -> f32 {
    let k0 = (p / r).length();
    let k1 = (p / (r * r)).length();
    if k1 < 1e-5 {
        -r.min_element()
    } else {
        k0 * (k0 - 1.) / k1
    }
}

/// Permukaan nol dari `f` di dalam kotak, dengan normal dari gradiennya.
pub fn jaring(
    min: Vec3,
    max: Vec3,
    sel: f32,
    f: impl Fn(Vec3) -> f32,
    uv: impl Fn(Vec3) -> Vec2,
) -> Geometry {
    let uk = ((max - min) / sel).ceil();
    let (nx, ny, nz) = (uk.x as usize + 1, uk.y as usize + 1, uk.z as usize + 1);
    let di = |x: usize, y: usize, z: usize| x + nx * (y + ny * z);
    let mut v = vec![0_f32; nx * ny * nz];
    for z in 0..nz {
        for y in 0..ny {
            let mut x = 0;
            while x < nx {
                let d = f(min + vec3(x as f32, y as f32, z as f32) * sel);
                v[di(x, y, z)] = d;
                // Jauh dari permukaan: isi beberapa titik berikutnya tanpa menghitung ulang.
                let lompat = ((d.abs() / sel) * 0.6) as usize;
                for j in 1..lompat.min(nx - x) {
                    v[di(x + j, y, z)] = d - d.signum() * sel * j as f32;
                }
                x += lompat.max(1);
            }
        }
    }
    let mut idx = vec![u32::MAX; nx * ny * nz];
    let (mut ps, mut ns, mut us, mut tri) = (vec![], vec![], vec![], vec![]);
    let e = sel * 0.35;
    for z in 0..nz - 1 {
        for y in 0..ny - 1 {
            for x in 0..nx - 1 {
                let mut c = [0_f32; 8];
                let mut tanda = 0;
                for (i, q) in c.iter_mut().enumerate() {
                    *q = v[di(x + (i & 1), y + ((i >> 1) & 1), z + (i >> 2))];
                    tanda += usize::from(*q < 0.);
                }
                if tanda == 0 || tanda == 8 {
                    continue;
                }
                let (mut jum, mut byk) = (Vec3::ZERO, 0.);
                for i in 0..8_usize {
                    for b in [1_usize, 2, 4] {
                        if i & b != 0 {
                            continue;
                        }
                        let j = i | b;
                        if (c[i] < 0.) != (c[j] < 0.) {
                            let t = c[i] / (c[i] - c[j]);
                            let q = |k: usize| {
                                vec3((k & 1) as f32, ((k >> 1) & 1) as f32, (k >> 2) as f32)
                            };
                            jum += q(i).lerp(q(j), t);
                            byk += 1.;
                        }
                    }
                }
                let p = min + (vec3(x as f32, y as f32, z as f32) + jum / byk) * sel;
                let g = vec3(
                    f(p + Vec3::X * e) - f(p - Vec3::X * e),
                    f(p + Vec3::Y * e) - f(p - Vec3::Y * e),
                    f(p + Vec3::Z * e) - f(p - Vec3::Z * e),
                );
                idx[di(x, y, z)] = ps.len() as u32;
                ps.push(p);
                ns.push(g.normalize_or(Vec3::Y));
                us.push(uv(p));
            }
        }
    }
    let mut kotak = |a: u32, b: u32, c: u32, d: u32, balik: bool| {
        if [a, b, c, d].contains(&u32::MAX) {
            return;
        }
        if balik {
            tri.extend([a, c, b, a, d, c]);
        } else {
            tri.extend([a, b, c, a, c, d]);
        }
    };
    for z in 1..nz - 1 {
        for y in 1..ny - 1 {
            for x in 1..nx - 1 {
                let o = v[di(x, y, z)] < 0.;
                if o != (v[di(x + 1, y, z)] < 0.) {
                    kotak(
                        idx[di(x, y - 1, z - 1)],
                        idx[di(x, y, z - 1)],
                        idx[di(x, y, z)],
                        idx[di(x, y - 1, z)],
                        !o,
                    );
                }
                if o != (v[di(x, y + 1, z)] < 0.) {
                    kotak(
                        idx[di(x - 1, y, z - 1)],
                        idx[di(x - 1, y, z)],
                        idx[di(x, y, z)],
                        idx[di(x, y, z - 1)],
                        !o,
                    );
                }
                if o != (v[di(x, y, z + 1)] < 0.) {
                    kotak(
                        idx[di(x - 1, y - 1, z)],
                        idx[di(x, y - 1, z)],
                        idx[di(x, y, z)],
                        idx[di(x - 1, y, z)],
                        !o,
                    );
                }
            }
        }
    }
    Geometry::new(ps, ns, us, tri)
}

/// Derau halus -1..1.
pub fn derau3(p: Vec3) -> f32 {
    let i = p.floor();
    let f = p - i;
    let f = f * f * (Vec3::splat(3.) - 2. * f);
    let h = |a: f32, b: f32, c: f32| {
        let q = (i + vec3(a, b, c)).dot(vec3(127.1, 311.7, 74.7));
        let x = (q.sin() * 43758.547).fract();
        x.abs()
    };
    let l = |a: f32, b: f32, t: f32| a + (b - a) * t;
    let z0 = l(
        l(h(0., 0., 0.), h(1., 0., 0.), f.x),
        l(h(0., 1., 0.), h(1., 1., 0.), f.x),
        f.y,
    );
    let z1 = l(
        l(h(0., 0., 1.), h(1., 0., 1.), f.x),
        l(h(0., 1., 1.), h(1., 1., 1.), f.x),
        f.y,
    );
    l(z0, z1, f.z) * 2. - 1.
}
pub fn fbm(p: Vec3) -> f32 {
    derau3(p) * 0.55 + derau3(p * 2.1 + 5.) * 0.28 + derau3(p * 4.3 + 9.) * 0.17
}
pub const PUTAR: f32 = PI * 2.;

#[cfg(test)]
mod uji {
    use super::*;

    #[test]
    fn cahaya_malam_hanya_mengenai_lembaran() {
        use fframes::{AudioMap, Color, Duration, FFramesContext, Previewer, RenderOptions, Video};
        use fframes_skia_renderer::{SkiaCpuCtx, SkiaFrameRenderer};

        #[derive(Debug)]
        struct Sampel;
        impl Video for Sampel {
            const FPS: usize = 60;
            const WIDTH: usize = 64;
            const HEIGHT: usize = 32;
            const BACKGROUND_COLOR: Color = Color::BLACK;
            fn duration(&self) -> Duration<'_> {
                Duration::Frames(1)
            }
            fn audio(&self) -> AudioMap<'_> {
                AudioMap::none()
            }
            fn render_frame<'a>(&'a self, _: Frame, _: &FFramesContext<'a, '_>) -> Svgr<'a> {
                let lembar = svgr!(<rect width="32" height="32" fill="#ffffff" />);
                svgr!(<svg xmlns="http://www.w3.org/2000/svg" width="64" height="32">
                    {Rupa::malam().cahaya_lembar(lembar, 1)}
                    <rect x="32" width="32" height="32" fill="#ffffff" />
                </svg>)
            }
        }

        let mut video = Previewer::new(&Sampel, &RenderOptions::default()).unwrap();
        let ctx = SkiaCpuCtx::new(64, 32);
        let hasil = video.render(0, &mut SkiaFrameRenderer::new(&ctx)).unwrap();
        let kiri = (16 * 64 + 16) * 4;
        let kanan = kiri + 32 * 4;
        let warna = &hasil.pixels[kiri..kiri + 4];
        assert!(warna[0] < warna[1] && warna[1] < warna[2]);
        assert_eq!(warna[3], 255);
        assert_eq!(hasil.pixels[kanan..kanan + 4], [255; 4]);
    }

    #[test]
    fn shader_tinta_dan_akhir_bisa_dikompilasi() {
        let tegak = Lukis::new(1440, 2560);
        assert_eq!((tegak.kanvas_w, tegak.kanvas_h), (1080, 1920));
        assert!((tegak.skala - 1440. / 1080.).abs() < 1e-6);
        let datar = Lukis::new(2560, 1440);
        assert_eq!((datar.kanvas_w, datar.kanvas_h), (1920, 1080));
        assert!((datar.skala - 2560. / 1920.).abs() < 1e-6);
        for s in tegak.shader() {
            fframes_skia_renderer::render::compile_shader(s).expect("shader tinta");
        }
    }
}
