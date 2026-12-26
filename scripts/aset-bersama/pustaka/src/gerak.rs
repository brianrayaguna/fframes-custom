//! Kurva gerak, kamera berkunci, dan teks di atas gambar.
use crate::bentuk::dir;
use fframes::{Svgr, svgr, three_d::*};

pub const W: f32 = 1080.;
pub const H: f32 = 1920.;

pub fn ease(f: f32, a: f32, b: f32) -> f32 {
    let t = ((f - a) / (b - a)).clamp(0., 1.);
    t * t * (3. - 2. * t)
}
pub fn lerp(a: f32, b: f32, t: f32) -> f32 {
    a + (b - a) * t
}
/// Pegas teredam dari 0 ke 1, `f` dalam frame sejak mulai.
pub fn spring(f: f32) -> f32 {
    if f <= 0. {
        return 0.;
    }
    let t = f / 30.;
    1. - (-9. * t).exp() * ((20. * t).cos() + 0.45 * (20. * t).sin())
}
/// Kurva mulus lewat kunci (Hermite monoton), jadi kamera tidak berhenti di tiap kunci.
pub fn path<const N: usize>(keys: &[(f32, [f32; N])], f: f32) -> [f32; N] {
    let n = keys.len();
    if f <= keys[0].0 {
        return keys[0].1;
    }
    if f >= keys[n - 1].0 {
        return keys[n - 1].1;
    }
    let i = keys.windows(2).position(|p| f < p[1].0).unwrap_or(n - 2);
    let (a, b) = (&keys[i], &keys[i + 1]);
    let dt = b.0 - a.0;
    let u = (f - a.0) / dt;
    std::array::from_fn(|k| {
        let slope = |j: usize| -> f32 {
            if j == 0 || j == n - 1 {
                return 0.;
            }
            let l = (keys[j].1[k] - keys[j - 1].1[k]) / (keys[j].0 - keys[j - 1].0);
            let r = (keys[j + 1].1[k] - keys[j].1[k]) / (keys[j + 1].0 - keys[j].0);
            if l * r <= 0. {
                0.
            } else {
                2. * l * r / (l + r)
            }
        };
        let (m0, m1) = (slope(i) * dt, slope(i + 1) * dt);
        let (u2, u3) = (u * u, u * u * u);
        (2. * u3 - 3. * u2 + 1.) * a.1[k]
            + (u3 - 2. * u2 + u) * m0
            + (3. * u2 - 2. * u3) * b.1[k]
            + (u3 - u2) * m1
    })
}
/// Kamera di atas bola: bujur, lintang, tinggi sasaran dari pusat, jarak, kemiringan (0 = tegak lurus), arah pandang, putar.
pub fn sky_cam(k: [f32; 7], fov: f32) -> Camera {
    let [lon, lat, h, dist, tilt, head, roll] = k;
    let up = dir(lon, lat);
    let east = vec3(lon.to_radians().cos(), 0., -lon.to_radians().sin());
    let north = up.cross(east);
    let (s, c) = head.to_radians().sin_cos();
    let ahead = north * c + east * s;
    let (ts, tc) = tilt.to_radians().sin_cos();
    let target = up * h;
    let mut cam = Camera::perspective(fov)
        .position(target + (up * tc - ahead * ts) * dist)
        .look_at(target)
        .clip(0.05, 400.);
    cam.up = ahead * tc + up * ts;
    cam.roll(roll.to_radians())
}
/// Dorongan jarak di sekitar potongan: gambar lama dan baru bergerak ke arah yang sama.
pub fn push(f: f32, start: f32, end: f32, inn: f32, out: f32) -> f32 {
    let a = (1. - (f - start) / 11.).clamp(0., 1.);
    let b = (1. - (end - f) / 9.).clamp(0., 1.);
    (inn * a * a * a - out * b * b * b).exp()
}

/// Titik layar dari titik dunia 3D.
pub fn on_screen(cam: &Camera, p: Vec3) -> Option<(f32, f32)> {
    cam.project(p, W, H).map(|q| (q.x, q.y))
}
/// Teks Montserrat dengan bayangan. `x`, `y` adalah titik garis dasar.
pub fn text(
    x: f32,
    y: f32,
    size: f32,
    weight: u32,
    fill: &str,
    s: &str,
    anchor: &str,
) -> Svgr<'static> {
    let (fill, s, s2, a, a2) = (
        fill.to_owned(),
        s.to_owned(),
        s.to_owned(),
        anchor.to_owned(),
        anchor.to_owned(),
    );
    svgr!(<g font-family="Montserrat" font-weight={weight} font-size={size}>
        <text x={x} y={y + size * 0.05} text-anchor={a2} fill="#00131a" fill-opacity="0.45" stroke="#00131a" stroke-opacity="0.45" stroke-width={size * 0.2} stroke-linejoin="round">{s2}</text>
        <text x={x} y={y} text-anchor={a} fill={fill}>{s}</text>
    </g>)
}
/// Label dengan garis penunjuk dari titik di dunia 3D.
pub struct Tag<'a> {
    pub at: Vec3,
    pub d: (f32, f32),
    pub size: f32,
    pub color: &'a str,
    pub main: &'a str,
    pub sub: &'a str,
    pub show: f32,
}
pub fn tag(cam: &Camera, t: Tag) -> Option<Svgr<'static>> {
    if t.show < 0.01 {
        return None;
    }
    let (x, y) = on_screen(cam, t.at)?;
    let p = t.show.min(1.);
    // Jaga label tetap di dalam bingkai.
    let half =
        (t.main.chars().count() as f32 * t.size * 0.34).max(t.sub.chars().count() as f32 * 13.);
    let tx = (x + t.d.0).clamp(half + 40., W - half - 40.);
    let ty = (y + t.d.1).clamp(210., 1230.);
    let line_y = if t.d.1 < 0. {
        ty + 22. + if t.sub.is_empty() { 0. } else { 44. }
    } else {
        ty - t.size * 0.9
    };
    let color = t.color.to_owned();
    let sub = (!t.sub.is_empty()).then(|| text(tx, ty + 46., 34., 600, "#ffffff", t.sub, "middle"));
    let scale = Transform2::pop(tx, ty, 0.6 + 0.4 * spring(p * 12.));
    Some(svgr!(<g opacity={(p * 1.6).min(1.)}>
        <line x1={x} y1={y} x2={lerp(x, tx, p)} y2={lerp(y, line_y, p)} stroke="#ffffff" stroke-width="3" stroke-opacity="0.9" />
        <circle cx={x} cy={y} r="8" fill={color} stroke="#ffffff" stroke-width="3" />
        <g transform={scale}>{text(tx, ty, t.size, 900, t.color, t.main, "middle")}{sub}</g>
    </g>))
}
/// Pengubah skala untuk atribut `transform`.
pub struct Transform2;
impl Transform2 {
    /// Skala terhadap titik (x, y).
    pub fn pop(x: f32, y: f32, s: f32) -> String {
        format!("translate({x},{y}) scale({s}) translate({},{})", -x, -y)
    }
}
