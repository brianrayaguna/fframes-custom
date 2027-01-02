//! Panggung: kamera, lembaran berdiri, dan lantai berperspektif.
//!
//! Satuan ruang adalah tinggi tokoh (T): x ke kanan, y menjauh dari kamera, z ke atas.
//! Satuan layar adalah satuan `viewBox` pada [`Kanvas`].
use crate::gerak::{acak, langkah};
use fframes::{FFramesContext, Frame, Shader, ShaderUniforms, Svgr, svgr};
use std::sync::OnceLock;

/// Gambar yang berdiri di panggung. `ax`, `ay` titik pijaknya, `ppt` piksel per tinggi tokoh.
#[derive(Clone, Copy, Debug)]
pub struct Lembar {
    pub berkas: &'static str,
    pub w: f32,
    pub h: f32,
    pub ax: f32,
    pub ay: f32,
    pub ppt: f32,
}

impl Lembar {
    /// Gunakan patokan gambar yang sudah dipangkas, misalnya `LANGKAH_TUMIT_KIRI`.
    /// Tahan posisi dunia patokan itu saat mengganti pose kaki penopang.
    #[must_use]
    pub fn dari_titik(mut self, titik: (f32, f32)) -> Self {
        (self.ax, self.ay) = titik;
        self
    }
}

/// Ukuran `viewBox`.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Kanvas {
    pub lebar: f32,
    pub tinggi: f32,
}

impl Kanvas {
    /// 9:16, untuk video pendek.
    pub const TEGAK: Self = Self {
        lebar: 1080.0,
        tinggi: 1920.0,
    };
    /// 16:9, untuk video panjang.
    pub const DATAR: Self = Self {
        lebar: 1920.0,
        tinggi: 1080.0,
    };

    fn tengah(self) -> (f32, f32) {
        (self.lebar / 2.0, self.tinggi / 2.0)
    }
}

/// Gambar di luar layar yang ikut digambar, supaya kabur dan kamera miring tidak
/// memperlihatkan tepinya.
const LEBIH: (f32, f32) = (300.0, 240.0);
const JARAK_MIN_LEMBAR: f32 = 0.08;

#[derive(Clone, Copy, Debug)]
pub struct Kam {
    pub x: f32,
    pub y: f32,
    pub z: f32,
    /// Mendongak positif, dalam derajat.
    pub dongak: f32,
    /// Menoleh ke kanan positif, dalam derajat.
    pub toleh: f32,
    pub miring: f32,
    /// Panjang fokus dalam satuan kanvas. Lensa lebar 0,6 dan lensa sedang 1,0
    /// kali sisi panjang kanvas.
    pub f: f32,
    pub kanvas: Kanvas,
}

impl Kam {
    /// Kamera latar 3D dengan proyeksi yang sama seperti [`Self::layar`].
    /// Gunakan [`titik_3d`] untuk semua patokan. Terapkan [`bingkai`] sekali pada
    /// gabungan latar dan lembaran, termasuk saat kamera miring.
    #[cfg(feature = "judul")]
    pub fn kamera_3d(&self, meter_per_t: f32) -> fframes::three_d::Camera {
        use fframes::three_d::{Camera, vec3};

        let mata = titik_3d([self.x, self.y, self.z], meter_per_t);
        let (sp, cp) = self.dongak.to_radians().sin_cos();
        let (st, ct) = self.toleh.to_radians().sin_cos();
        let fov = 2.0 * (self.kanvas.tinggi * 0.5 / self.f).atan().to_degrees();
        let mut kamera = Camera::perspective(fov)
            .position(mata)
            .look_at(mata + vec3(st * cp, sp, -ct * cp));
        // Pertahankan arah kanan juga pada bidikan tegak lurus ke bawah.
        kamera.up = vec3(-st * sp, cp, ct * sp);
        kamera
    }

    pub fn campur(self, b: Self, u: f32) -> Self {
        let m = |a: f32, b: f32| a + (b - a) * u;
        Self {
            x: m(self.x, b.x),
            y: m(self.y, b.y),
            z: m(self.z, b.z),
            dongak: m(self.dongak, b.dongak),
            toleh: m(self.toleh, b.toleh),
            miring: m(self.miring, b.miring),
            f: m(self.f, b.f),
            kanvas: self.kanvas,
        }
    }

    /// Titik ruang menjadi (x, y, jarak) pada kanvas.
    pub fn layar(&self, p: [f32; 3]) -> (f32, f32, f32) {
        let (sp, cp) = self.dongak.to_radians().sin_cos();
        let (st, ct) = self.toleh.to_radians().sin_cos();
        let (dx, dy, dz) = (p[0] - self.x, p[1] - self.y, p[2] - self.z);
        let (kanan, maju) = (dx * ct - dy * st, dx * st + dy * ct);
        let d = maju * cp + dz * sp;
        let atas = dz * cp - maju * sp;
        let (cx, cy) = self.kanvas.tengah();
        (cx + self.f * kanan / d, cy - self.f * atas / d, d)
    }

    /// Geser kamera agar `titik` jatuh di `posisi` dengan skala `piksel_per_t`.
    /// Pertahankan lensa dan sudut. Seperti [`Kam::layar`], gunakan koordinat
    /// kanvas sebelum [`bingkai`] memutar dan memperbesar gambar.
    ///
    /// Kembalikan `None` jika skala tidak positif, sasaran terlalu dekat
    /// untuk [`taruh`], atau koordinat hasil tidak berhingga.
    pub fn bidik(self, titik: [f32; 3], posisi: (f32, f32), piksel_per_t: f32) -> Option<Self> {
        let d = self.f / piksel_per_t;
        if piksel_per_t <= 0.0 || !d.is_finite() || d < JARAK_MIN_LEMBAR {
            return None;
        }

        // Balik proyeksi layar, lalu batalkan dongak dan toleh secara berurutan.
        let (cx, cy) = self.kanvas.tengah();
        let kanan = (posisi.0 - cx) / piksel_per_t;
        let atas = (cy - posisi.1) / piksel_per_t;
        let (sp, cp) = self.dongak.to_radians().sin_cos();
        let (st, ct) = self.toleh.to_radians().sin_cos();
        let maju = d * cp - atas * sp;
        let x = titik[0] - (kanan * ct + maju * st);
        let y = titik[1] - (maju * ct - kanan * st);
        let z = titik[2] - (d * sp + atas * cp);
        [x, y, z]
            .into_iter()
            .all(f32::is_finite)
            .then_some(Self { x, y, z, ..self })
    }

    /// Tinggi garis cakrawala pada kanvas.
    pub fn cakrawala(&self) -> f32 {
        self.kanvas.tengah().1 + self.f * self.dongak.to_radians().tan()
    }
}

/// Ubah satuan tinggi tokoh di panggung menjadi meter di ruang 3D dengan Y ke atas.
#[cfg(feature = "judul")]
pub fn titik_3d([x, y, z]: [f32; 3], meter_per_t: f32) -> fframes::three_d::Vec3 {
    fframes::three_d::vec3(x, z, -y) * meter_per_t
}

/// Cara menaruh lembaran.
#[derive(Clone, Copy, Debug)]
pub struct Taruh {
    /// Tinggi saat gepeng. Lebarnya ikut melebar sedikit.
    pub gepeng: f32,
    pub skala: f32,
    pub putar: f32,
    pub cermin: bool,
    pub kabur: f32,
    pub pekat: f32,
}

impl Default for Taruh {
    fn default() -> Self {
        Self {
            gepeng: 1.0,
            skala: 1.0,
            putar: 0.0,
            cermin: false,
            kabur: 0.0,
            pekat: 1.0,
        }
    }
}

/// Kaburkan `isi` sebesar `px` satuan kanvas. Perlu [`penyaring`] di dalam `defs`.
pub fn kabur(isi: Svgr<'_>, px: f32) -> Svgr<'_> {
    let n = (px * 2.0).round() as i32;
    if n < 1 {
        return isi;
    }
    let url = format!("url(#k{})", n.min(48));
    svgr!(<g filter={url}>{isi}</g>)
}

/// Penyaring kabur 0,5 sampai 24 px yang dipakai bersama.
pub fn penyaring<'a>(v: Kanvas) -> Svgr<'a> {
    let (w, h) = (v.lebar + 2.0 * LEBIH.0, v.tinggi + 2.0 * LEBIH.1);
    let isi = (1..=48)
        .map(|n| {
            svgr!(
                <filter id={format!("k{n}")} filterUnits="userSpaceOnUse" x={-LEBIH.0} y={-LEBIH.1} width={w} height={h}>
                    <feGaussianBlur stdDeviation={n as f32 * 0.5} />
                </filter>
            )
        })
        .collect::<Vec<_>>();
    svgr!(<g>{isi}</g>)
}

/// Dirikan lembaran di titik `p`.
pub fn taruh<'a>(
    ctx: &FFramesContext<'a, '_>,
    kam: &Kam,
    l: Lembar,
    p: [f32; 3],
    o: Taruh,
) -> Svgr<'a> {
    taruh_dengan(ctx, kam, l, p, o, |_| Svgr::empty())
}

// Lapisan tambahan berada dalam koordinat lembar relatif terhadap titik pijak.
// Satu transformasi untuk cermin, putaran, tekanan tubuh, dan kabur.
pub(crate) fn taruh_dengan<'a>(
    ctx: &FFramesContext<'a, '_>,
    kam: &Kam,
    l: Lembar,
    p: [f32; 3],
    o: Taruh,
    tambahan: impl FnOnce(f32) -> Svgr<'a>,
) -> Svgr<'a> {
    let Some(g) = ctx.get_image(l.berkas) else {
        return Svgr::empty();
    };
    let (x, y, d) = kam.layar(p);
    if d < JARAK_MIN_LEMBAR || o.pekat <= 0.0 || o.skala <= 0.0 {
        return Svgr::empty();
    }
    let s = kam.f / d / l.ppt * o.skala;
    // Lembaran di luar layar tidak perlu digambar.
    let r = l.w.max(l.h) * s * 1.5;
    if x + r < -200.0 || x - r > kam.kanvas.lebar + 200.0 {
        return Svgr::empty();
    }
    let lebar = s * (1.0 + (1.0 - o.gepeng) * 0.35) * if o.cermin { -1.0 } else { 1.0 };
    let t = format!(
        "translate({x} {y}) rotate({}) scale({lebar} {})",
        o.putar,
        s * o.gepeng
    );
    let isi = svgr!(
        <g transform={t} opacity={o.pekat}>
            <image href={g.href()} x={-l.ax} y={-l.ay} width={l.w} height={l.h} />
            {tambahan(lebar.abs())}
        </g>
    );
    kabur(isi, o.kabur)
}

/// Bayangan kontak pada tanah tepat di bawah titik pijak. Buat bayangan jatuh
/// yang mengikuti arah lampu secara terpisah pada permukaan penerima.
pub fn bayangan<'a>(kam: &Kam, p: [f32; 3], r: f32, pekat: f32) -> Svgr<'a> {
    let (x, y, d) = kam.layar([p[0], p[1], 0.0]);
    if d < 0.1 || r <= 0.0 {
        return Svgr::empty();
    }
    let rx = r * kam.f / d;
    let ry = (0.5 * rx * (kam.z / d).abs()).clamp(1.0, 400.0);
    svgr!(<ellipse cx={x} cy={y} rx={rx} ry={ry} fill="#0c0a24" opacity={pekat} />)
}

/// Langit di jarak tak hingga: hanya berubah oleh arah pandang dan lensa.
/// Gambarnya 4600 x 2700 px dengan cakrawala di y = 1890, seperti buatan `alam.py`.
pub fn langit<'a>(
    ctx: &FFramesContext<'a, '_>,
    kam: &Kam,
    berkas: &str,
    geser: f32,
    pekat: f32,
) -> Svgr<'a> {
    let Some(g) = ctx.get_image(berkas) else {
        return Svgr::empty();
    };
    if pekat <= 0.0 {
        return Svgr::empty();
    }
    let k = kam.f / 1650.0;
    let x = kam.kanvas.tengah().0 - kam.f * kam.toleh.to_radians().tan() - 2300.0 * k + geser;
    let y = kam.cakrawala() - 1890.0 * k;
    svgr!(<image href={g.href()} x={x} y={y} width={4600.0 * k} height={2700.0 * k} opacity={pekat} />)
}

/// Lapisan bukit di cakrawala. Bergeser sedikit terhadap langit.
/// Gambarnya 5200 x 640 px dengan garis tanah di y = 566, seperti buatan `benda.py`.
pub fn bukit<'a>(ctx: &FFramesContext<'a, '_>, kam: &Kam, berkas: &str, pekat: f32) -> Svgr<'a> {
    let Some(g) = ctx.get_image(berkas) else {
        return Svgr::empty();
    };
    if pekat <= 0.0 {
        return Svgr::empty();
    }
    let k = kam.f / 1500.0 * 0.62;
    let x = kam.kanvas.tengah().0
        - kam.f * kam.toleh.to_radians().tan()
        - kam.x * kam.f / 40.0
        - 2600.0 * k;
    let y = kam.cakrawala() + kam.z * kam.f / 40.0 - 566.0 * k;
    svgr!(<image href={g.href()} x={x} y={y} width={5200.0 * k} height={640.0 * k} opacity={pekat} />)
}

/// Gambar persegi yang dilihat dari atas dan direbahkan di z = 0.
#[derive(Clone, Copy, Debug)]
pub struct Lantai {
    pub besar: &'static str,
    /// Salinan seperdelapan ukuran, untuk bagian yang jauh.
    pub kecil: &'static str,
    /// Panjang sisi gambar dalam piksel, dan piksel per T.
    pub sisi: f32,
    pub ppt: f32,
    /// Ulangi gambar ke segala arah. Tanpa ini, di luar gambar terlihat papan meja.
    pub ulang: bool,
    /// Warna kabut dan kepekatannya, lalu jarak awal dan akhirnya dalam T.
    pub kabut: [f32; 4],
    pub jarak: (f32, f32),
}

pub fn penggambar_lantai() -> &'static Shader {
    static S: OnceLock<Shader> = OnceLock::new();
    S.get_or_init(|| Shader::sksl(include_str!("tanah.sksl")))
}

pub fn lantai<'a>(
    ctx: &FFramesContext<'a, '_>,
    frame: &Frame,
    kam: &Kam,
    l: Lantai,
    pekat: f32,
) -> Svgr<'a> {
    let (Some(besar), Some(kecil)) = (ctx.get_image(l.besar), ctx.get_image(l.kecil)) else {
        return Svgr::empty();
    };
    if pekat <= 0.0 {
        return Svgr::empty();
    }
    let (cx, cy) = kam.kanvas.tengah();
    let (w, bawah) = (
        kam.kanvas.lebar + 2.0 * LEBIH.0,
        kam.kanvas.tinggi + LEBIH.1,
    );
    let atas = (kam.cakrawala() - 4.0).clamp(-LEBIH.1, bawah).floor();
    let (sp, cp) = kam.dongak.to_radians().sin_cos();
    let (st, ct) = kam.toleh.to_radians().sin_cos();
    let g = penggambar_lantai().draw(
        frame,
        ShaderUniforms::new()
            .float3("uMata", kam.x, kam.y, kam.z)
            .float4("uLensa", kam.f, cx, cy, l.ppt)
            .float4("uSudut", cp, sp, ct, st)
            .float2("uGeser", -LEBIH.0, atas)
            .float4("uKabut", l.kabut[0], l.kabut[1], l.kabut[2], l.kabut[3])
            .float4(
                "uJarak",
                l.jarak.0,
                l.jarak.1,
                l.sisi,
                if l.ulang { 1.0 } else { 0.0 },
            )
            .image("uBesar", besar)
            .image("uKecil", kecil),
    );
    svgr!(<image href={g.href()} x={-LEBIH.0} y={atas} width={w} height={bawah - atas} opacity={pekat} />)
}

/// Langit-langit setinggi `tinggi` T dari gambar lantai yang sama. Kamera dicerminkan, jadi
/// garisnya menuju titik hilang ruangan. Gambar sebelum [`dinding`].
pub fn langit_langit<'a>(
    ctx: &FFramesContext<'a, '_>,
    frame: &Frame,
    kam: &Kam,
    l: Lantai,
    tinggi: f32,
    pekat: f32,
) -> Svgr<'a> {
    let cermin = Kam {
        z: tinggi - kam.z,
        dongak: -kam.dongak,
        ..*kam
    };
    if cermin.z <= 0.0 {
        return Svgr::empty();
    }
    let t = format!("translate(0 {}) scale(1 -1)", kam.kanvas.tinggi);
    svgr!(<g transform={t}>{lantai(ctx, frame, &cermin, l, pekat)}</g>)
}

/// Dinding tegak di `x`, memanjang menjauhi kamera dari `y.0` sampai `y.1`. Garisnya
/// menuju titik hilang yang sama dengan [`lantai`].
#[derive(Clone, Copy, Debug)]
pub struct Dinding {
    pub besar: &'static str,
    /// Salinan seperdelapan ukuran, untuk bagian yang jauh.
    pub kecil: &'static str,
    /// Ukuran gambar dalam piksel, dan piksel per T. Gambar berulang sepanjang `y`.
    pub w: f32,
    pub h: f32,
    pub ppt: f32,
    /// Warna kabut dan kepekatannya, lalu jarak awal dan akhirnya dalam T.
    pub kabut: [f32; 4],
    pub jarak: (f32, f32),
}

pub fn penggambar_dinding() -> &'static Shader {
    static S: OnceLock<Shader> = OnceLock::new();
    S.get_or_init(|| Shader::sksl(include_str!("dinding.sksl")))
}

pub fn dinding<'a>(
    ctx: &FFramesContext<'a, '_>,
    frame: &Frame,
    kam: &Kam,
    l: Dinding,
    x: f32,
    y: (f32, f32),
) -> Svgr<'a> {
    let (Some(besar), Some(kecil)) = (ctx.get_image(l.besar), ctx.get_image(l.kecil)) else {
        return Svgr::empty();
    };
    let (cx, cy) = kam.kanvas.tengah();
    let (sp, cp) = kam.dongak.to_radians().sin_cos();
    let (st, ct) = kam.toleh.to_radians().sin_cos();
    let g = penggambar_dinding().draw(
        frame,
        ShaderUniforms::new()
            .float3("uMata", kam.x, kam.y, kam.z)
            .float4("uLensa", kam.f, cx, cy, l.ppt)
            .float4("uSudut", cp, sp, ct, st)
            .float2("uGeser", -LEBIH.0, -LEBIH.1)
            .float4("uBidang", x, y.0, y.1, l.h / l.ppt)
            .float2("uUkuran", l.w, l.h)
            .float4("uKabut", l.kabut[0], l.kabut[1], l.kabut[2], l.kabut[3])
            .float2("uJarak", l.jarak.0, l.jarak.1)
            .image("uBesar", besar)
            .image("uKecil", kecil),
    );
    let (w, h) = (
        kam.kanvas.lebar + 2.0 * LEBIH.0,
        kam.kanvas.tinggi + 2.0 * LEBIH.1,
    );
    svgr!(<image href={g.href()} x={-LEBIH.0} y={-LEBIH.1} width={w} height={h} />)
}

/// Gelapkan seluruh layar kecuali lingkaran di sekitar `p` berjari-jari `r` T, seperti lampu
/// sorot. `kuat` 0..1. Berikan `id` berbeda untuk setiap sorot dalam satu frame.
pub fn sorot<'a>(kam: &Kam, p: [f32; 3], r: f32, kuat: f32, id: u32) -> Svgr<'a> {
    let (x, y, d) = kam.layar(p);
    if d < 0.1 || kuat <= 0.0 {
        return Svgr::empty();
    }
    let (nama, url) = (format!("sorot{id}"), format!("url(#sorot{id})"));
    let (w, h) = (
        kam.kanvas.lebar + 2.0 * LEBIH.0,
        kam.kanvas.tinggi + 2.0 * LEBIH.1,
    );
    svgr!(<g opacity={kuat} style="mix-blend-mode:multiply">
        <defs><radialGradient id={nama} gradientUnits="userSpaceOnUse" cx={x} cy={y} r={r * kam.f / d}>
            <stop offset="0" stop-color="#ffffff" /><stop offset="0.62" stop-color="#e9e2df" />
            <stop offset="0.86" stop-color="#6f6884" /><stop offset="1" stop-color="#2a2540" />
        </radialGradient></defs>
        <rect x={-LEBIH.0} y={-LEBIH.1} width={w} height={h} fill={url} />
    </g>)
}

/// Bidang cahaya jendela yang jatuh di lantai: empat sudut `(x, y)` dalam T, dibagi empat kaca.
pub fn cahaya_lantai<'a>(
    kam: &Kam,
    sudut: [(f32, f32); 4],
    warna: &'static str,
    pekat: f32,
) -> Svgr<'a> {
    let titik = |u: f32, v: f32| {
        let m = |f: fn((f32, f32)) -> f32| {
            let [a, b, c, d] = sudut.map(f);
            (a + (b - a) * u) * (1.0 - v) + (d + (c - d) * u) * v
        };
        kam.layar([m(|p| p.0), m(|p| p.1), 0.0])
    };
    let kaca = [(0.0, 0.0), (0.54, 0.0), (0.0, 0.54), (0.54, 0.54)]
        .into_iter()
        .filter_map(|(u, v)| {
            let q = [(u, v), (u + 0.46, v), (u + 0.46, v + 0.46), (u, v + 0.46)]
                .map(|(u, v)| titik(u, v));
            q.iter().all(|q| q.2 > 0.05).then(|| {
                let d = format!(
                    "M{} {} L{} {} L{} {} L{} {} Z",
                    q[0].0, q[0].1, q[1].0, q[1].1, q[2].0, q[2].1, q[3].0, q[3].1
                );
                svgr!(<path d={d} />)
            })
        })
        .collect::<Vec<_>>();
    svgr!(<g fill={warna} opacity={pekat} style="mix-blend-mode:screen">{kaca}</g>)
}

/// Miringkan seluruh adegan menurut kamera. Diperbesar 4% agar sudutnya tidak kosong.
pub fn bingkai<'a>(kam: &Kam, isi: Svgr<'a>) -> Svgr<'a> {
    let (x, y) = kam.kanvas.tengah();
    let t = format!(
        "rotate({} {x} {y}) translate({x} {y}) scale(1.04) translate({} {})",
        kam.miring, -x, -y
    );
    svgr!(<g transform={t}>{isi}</g>)
}

/// Dua gambar yang bergantian tiap 7 frame pada 60 fps, untuk bicara, tertawa, atau gemetar.
pub fn dua(t: f32, a: Lembar, b: Lembar) -> Lembar {
    if langkah(t) % 2 == 0 { a } else { b }
}

/// Berkas cahaya dari kanan atas yang bergerak pelan.
pub fn berkas<'a>(v: Kanvas, t: f32, warna: &'static str, pekat: f32) -> Svgr<'a> {
    let k = v.lebar.max(v.tinggi) / 2560.0;
    let g = 40.0 * (t * 0.7).sin();
    let t = format!(
        "translate({} 0) scale({k}) translate({g} 0)",
        v.lebar - 2560.0 * k
    );
    svgr!(<g style="mix-blend-mode:screen" opacity={pekat} transform={t} fill={warna}>
        <path d="M1750 -300 L2050 -300 L900 1700 L300 1700 Z" opacity="0.55" />
        <path d="M2160 -300 L2620 -300 L1720 1700 L1080 1700 Z" opacity="0.8" />
        <path d="M2760 -300 L2900 -300 L2280 1700 L2060 1700 Z" opacity="0.5" />
    </g>)
}

/// `n` butiran di udara pada jarak berbeda, misalnya salju atau serbuk bunga.
/// `jatuh` adalah laju turun dalam T per detik.
pub fn butiran<'a>(kam: &Kam, t: f32, n: i32, warna: &'static str, jatuh: f32) -> Svgr<'a> {
    let k = kam.kanvas.lebar.max(kam.kanvas.tinggi) / 2560.0;
    let isi = (0..n)
        .filter_map(|i| {
            let (a, b, c) = (acak(i), acak(i + 311), acak(i + 733));
            let z = (b * 2.4 - t * jatuh * (0.6 + c)).rem_euclid(2.4);
            let x = kam.x + (a - 0.5) * 5.0 + 0.08 * (t * 1.7 + c * 9.0).sin();
            let (x, y, d) = kam.layar([x, kam.y + 0.5 + c * 4.0, z]);
            (d > 0.2 && y < kam.kanvas.tinggi + 60.0).then(|| {
                let r = (9.0 / d).clamp(2.0, 13.0) * k;
                let pekat = (1.1 - d * 0.18).clamp(0.15, 0.85);
                svgr!(<circle cx={x} cy={y} r={r} fill={warna} opacity={pekat} />)
            })
        })
        .collect::<Vec<_>>();
    svgr!(<g>{isi}</g>)
}

#[cfg(test)]
mod uji {
    use super::*;

    const K: Kam = Kam {
        x: 0.2,
        y: -2.0,
        z: 0.8,
        dongak: -20.0,
        toleh: 12.0,
        miring: 0.0,
        f: 1500.0,
        kanvas: Kanvas::DATAR,
    };

    #[cfg(feature = "judul")]
    #[test]
    fn patokan_latar_dan_lembaran_berimpit() {
        for kanvas in [Kanvas::TEGAK, Kanvas::DATAR] {
            for (f, dongak, toleh) in [(1152., 8., -23.), (1920., -20., 30.), (2400., -90., 42.)] {
                let kam = Kam {
                    kanvas,
                    f,
                    dongak,
                    toleh,
                    ..K
                }
                .bidik([0., 1., 0.], (410., 720.), 830.)
                .unwrap();
                let kamera = kam.kamera_3d(1.7);
                for p in [[0., 1., 0.], [-0.2, 0.7, 0.3], [0.5, 1.2, 0.6]] {
                    let (x, y, d) = kam.layar(p);
                    let q = kamera
                        .project(titik_3d(p, 1.7), kanvas.lebar, kanvas.tinggi)
                        .unwrap();
                    assert!((q.x - x).abs() < 0.002 && (q.y - y).abs() < 0.002);
                    assert!((q.z - d * 1.7).abs() < 0.00001);
                }
            }
        }
    }

    #[test]
    fn bidik_menjaga_posisi_dan_skala_saat_sasaran_bergerak() {
        for kanvas in [Kanvas::TEGAK, Kanvas::DATAR] {
            let awal = Kam { kanvas, ..K };
            for i in 0..=60 {
                let t = i as f32 / 60.0;
                let titik = [t, 1.0 + t, 0.7];
                let skala = 800.0 + 800.0 * t;
                let kamera = awal.bidik(titik, (360.0, 760.0), skala).unwrap();
                let (x, y, d) = kamera.layar(titik);
                assert!((x - 360.0).abs() < 0.001 && (y - 760.0).abs() < 0.001);
                assert!((kamera.f / d - skala).abs() < 0.001);
                assert_eq!(
                    (kamera.f, kamera.toleh, kamera.dongak),
                    (1500.0, 12.0, -20.0)
                );
            }
        }
    }

    #[test]
    fn bidik_menolak_skala_dan_jarak_yang_tidak_bisa_digambar() {
        for skala in [0.0, -100.0, f32::NAN, 20_000.0] {
            assert!(K.bidik([0.0; 3], (360.0, 760.0), skala).is_none());
        }
        assert!(K.bidik([f32::NAN; 3], (360.0, 760.0), 800.0).is_none());
    }

    #[test]
    fn titik_lantai_kembali_ke_tempatnya() {
        // Hitungan yang sama dengan tanah.sksl harus membalik proyeksi kamera.
        let p = [0.7, 1.3, 0.0];
        let (x, y, d) = K.layar(p);
        let (sp, cp) = K.dongak.to_radians().sin_cos();
        let (st, ct) = K.toleh.to_radians().sin_cos();
        let (cx, cy) = K.kanvas.tengah();
        let (u, v) = ((x - cx) / K.f, (cy - y) / K.f);
        let s = -K.z / (sp + v * cp);
        let dy = cp - v * sp;
        let q = (K.x + s * (u * ct + dy * st), K.y + s * (dy * ct - u * st));
        assert!((q.0 - p[0]).abs() < 1e-3 && (q.1 - p[1]).abs() < 1e-3 && (s - d).abs() < 1e-3);
    }

    #[test]
    fn langit_langit_adalah_cermin_lantai() {
        let atas = K.layar([0.7, 1.3, 2.2]);
        let cermin = Kam {
            z: 2.2 - K.z,
            dongak: -K.dongak,
            ..K
        };
        let bawah = cermin.layar([0.7, 1.3, 0.0]);
        assert!((atas.0 - bawah.0).abs() < 1e-2);
        assert!((atas.1 - (K.kanvas.tinggi - bawah.1)).abs() < 1e-2);
    }

    #[test]
    fn makin_jauh_makin_dekat_cakrawala() {
        let y = |j: f32| K.layar([0.0, j, 0.0]).1;
        assert!(y(1.0) > y(5.0) && y(5.0) > y(500.0));
        assert!((y(1e5) - K.cakrawala()).abs() < 1.0);
    }

    #[test]
    fn titik_di_poros_pandang_jatuh_di_tengah_kanvas() {
        for kanvas in [Kanvas::TEGAK, Kanvas::DATAR] {
            let k = Kam {
                x: 0.0,
                y: 0.0,
                z: 0.5,
                dongak: 0.0,
                toleh: 0.0,
                kanvas,
                ..K
            };
            let (x, y, d) = k.layar([0.0, 2.0, 0.5]);
            assert_eq!((x, y, d), (kanvas.lebar / 2.0, kanvas.tinggi / 2.0, 2.0));
        }
    }

    #[test]
    fn penggambar_lantai_bisa_dikompilasi() {
        fframes_skia_renderer::render::compile_shader(penggambar_lantai()).expect("tanah.sksl");
        fframes_skia_renderer::render::compile_shader(penggambar_dinding()).expect("dinding.sksl");
    }

    #[test]
    fn titik_dinding_kembali_ke_tempatnya() {
        // Hitungan yang sama dengan dinding.sksl harus membalik proyeksi kamera.
        let p = [1.4, 1.9, 1.1];
        let (x, y, _) = K.layar(p);
        let (sp, cp) = K.dongak.to_radians().sin_cos();
        let (st, ct) = K.toleh.to_radians().sin_cos();
        let (cx, cy) = K.kanvas.tengah();
        let (u, v) = ((x - cx) / K.f, (cy - y) / K.f);
        let (dy, dz) = (cp - v * sp, sp + v * cp);
        let s = (p[0] - K.x) / (u * ct + dy * st);
        let (qy, qz) = (K.y + s * (dy * ct - u * st), K.z + s * dz);
        assert!((qy - p[1]).abs() < 1e-3 && (qz - p[2]).abs() < 1e-3);
    }
}
