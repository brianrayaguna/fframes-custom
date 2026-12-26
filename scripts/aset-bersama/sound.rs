// Deterministic synthesis. No samples or voice recordings.
use std::{
    f64::consts::TAU,
    fs::File,
    io::{BufWriter, Write},
};
const SR: f64 = 48000.;
fn bell(t: f64, start: f64, f: f64, d: f64) -> f64 {
    let t = t - start;
    if t < 0. {
        return 0.;
    }
    ((t * f * TAU).sin() + 0.25 * (t * f * TAU * 2.02).sin()) * (-t / d).exp() * (t * 1500.).min(1.)
}
fn env(x: f64, c: f64, w: f64) -> f64 {
    (-((x - c) / w).powi(2)).exp()
}
fn main() -> std::io::Result<()> {
    let mut seed = 983756348u32;
    for (name, dur) in [
        ("whoosh-short", 0.38),
        ("whoosh-long", 1.1),
        ("zoom-in", 0.62),
        ("zoom-out", 0.71),
        ("pop", 0.18),
        ("bubble", 0.32),
        ("paper-flip", 0.48),
        ("pencil", 1.22),
        ("stamp", 0.43),
        ("sword-clash", 1.5),
        ("punch", 0.29),
        ("cash-register", 1.12),
        ("splash", 0.91),
        ("thunder", 4.5),
        ("flyby", 2.6),
        ("ship", 14.),
        ("sea", 16.),
        ("storm", 16.),
        ("record-scratch", 0.52),
        ("egg-splat", 0.43),
        ("impact", 2.25),
        ("tick", 0.12),
        ("chime", 1.42),
    ] {
        let mut v = vec![];
        let (mut low, mut mid, mut smooth, mut bass, mut phase) = (0., 0., 0., 0., 0.);
        let ambience = dur >= 10.;
        let mut peak = 0.00001f64;
        for i in 0..(dur * SR) as usize {
            let t = i as f64 / SR;
            let x = t / dur;
            seed = seed.wrapping_mul(1664525).wrapping_add(1013904223);
            let n = seed as f64 / 2147483648. - 1.;
            mid += 0.25 * (n - mid);
            low += 0.06 * (n - low);
            smooth += 0.012 * (low - smooth);
            bass += 0.009 * (smooth - bass);
            let noise = mid - low;
            let air = low - smooth;
            let rumble = smooth - bass;
            let osc = |f: f64| (TAU * f * t).sin();
            let sweep = |start: f64, end: f64| (TAU * t * (start + (end - start) * x * 0.5)).sin();
            let wave = low * (0.4 + 0.22 * osc(0.18) + 0.16 * osc(0.29))
                + smooth * 1.9
                + noise * 0.24 * (0.5 + 0.49 * osc(0.22));
            let y = match name {
                "whoosh-short" | "whoosh-long" => {
                    air * env(x, 0.53, 0.235)
                        + noise * 0.23 * env(x, 0.58, 0.135)
                        + rumble * env(x, 0.64, 0.24)
                }
                "zoom-in" => (0.12 * sweep(120., 720.) + air + 0.3 * noise) * env(x, 0.67, 0.21),
                "zoom-out" => (0.08 * sweep(520., 76.) + air + rumble) * env(x, 0.32, 0.25),
                "pop" => sweep(319., 1210.) * (-x * 7.).exp() + noise * env(x, 0.04, 0.02),
                "bubble" => {
                    sweep(450., 1900.) * env(x, 0.13, 0.065)
                        + sweep(230., 900.) * env(x, 0.47, 0.12)
                }
                "paper-flip" => {
                    (noise + 0.18 * n)
                        * (env(x, 0.18, 0.065)
                            + 0.7 * env(x, 0.46, 0.17)
                            + 0.9 * env(x, 0.72, 0.04))
                        * (0.8 + 0.2 * osc(78.))
                }
                "pencil" => {
                    (n - mid + 0.7 * noise)
                        * (0.5 + 0.45 * osc(6.2))
                        * (0.6 + 0.29 * osc(13.1) + 0.11 * osc(55.))
                }
                "stamp" => {
                    0.9 * noise * env(t, 0.018, 0.014)
                        + air * env(t, 0.083, 0.023)
                        + bell(t, 0.008, 113., 0.038) * 0.54
                        + 0.16 * bell(t, 0.084, 340., 0.023)
                }
                "sword-clash" => {
                    noise * env(t, 0.014, 0.017)
                        + [1140., 1720., 2512., 3480., 4612.]
                            .iter()
                            .enumerate()
                            .map(|(j, f)| 0.2 * bell(t, 0.008, *f, 0.34 / (1. + 0.4 * j as f64)))
                            .sum::<f64>()
                }
                "punch" => {
                    0.65 * noise * env(t, 0.021, 0.015)
                        + sweep(178., -410.) * env(t, 0.04, 0.038)
                        + air * env(t, 0.057, 0.06)
                }
                "cash-register" => {
                    noise * (env(t, 0.025, 0.014) + env(t, 0.18, 0.028) + env(t, 0.26, 0.012))
                        + 0.38 * bell(t, 0.29, 1350., 0.21)
                        + 0.22 * bell(t, 0.31, 1778., 0.19)
                }
                "splash" | "egg-splat" => {
                    let drops = (0..11)
                        .map(|j| {
                            let s = j as f64;
                            let dt = x - 0.08 - s * 0.057;
                            0.065
                                * env(dt, 0.026, 0.019)
                                * (TAU
                                    * dt
                                    * dur
                                    * (340. + (s * 539.).rem_euclid(610.) + dt * 3600.))
                                    .sin()
                        })
                        .sum::<f64>();
                    drops
                        + (air + 0.38 * noise) * env(x, 0.16, 0.14)
                        + if name == "egg-splat" {
                            0.32 * bell(t, 0.009, 140., 0.028)
                        } else {
                            noise * 0.36 * env(x, 0.4, 0.28)
                        }
                }
                "thunder" => {
                    (bass * 5. + rumble + 0.18 * air)
                        * (env(t, 0.15, 0.1)
                            + 0.75 * env(t, 0.45, 0.3)
                            + 0.47 * env(t, 1.31, 0.56)
                            + 0.3 * env(t, 2.7, 1.1))
                        + noise * 0.33 * env(t, 0.074, 0.026)
                }
                "flyby" => {
                    phase += TAU * (170. - 50. * ((x - 0.49) * 8.).tanh()) / SR;
                    (smooth * 1.8
                        + air
                        + noise * 0.15
                        + phase.sin() * 0.034
                        + (phase * 4.1).sin() * 0.017)
                        * env(x, 0.49, 0.225)
                }
                "sea" => wave,
                "ship" => {
                    wave + 0.07 * osc(55.)
                        + 0.03 * osc(113.)
                        + 0.12 * (osc(164.) + 0.5 * osc(247.)) * env(t, 4.2, 0.82)
                }
                "storm" => {
                    0.58 * noise
                        + 0.23 * n
                        + air
                        + smooth * (1.1 + 0.84 * osc(0.237))
                        + 6. * bass * (env(t, 2.6, 0.7) + env(t, 10.1, 1.74))
                }
                "record-scratch" => {
                    phase += TAU * (380. + 315. * osc(3.8) + 54. * osc(14.)) / SR;
                    (phase.sin() + 0.6 * (3. * phase).sin() + noise) * env(x, 0.42, 0.33)
                }
                "impact" => {
                    bell(t, 0.012, 48., 0.45)
                        + 0.6 * bell(t, 0.012, 73., 0.32)
                        + noise * env(t, 0.023, 0.024)
                        + smooth * 3. * (-2. * t).exp()
                }
                "tick" => bell(t, 0.004, 1137., 0.008) + noise * env(t, 0.008, 0.006),
                _ => bell(t, 0.01, 784., 0.24) + bell(t, 0.14, 1174.66, 0.31) * 0.86,
            };
            let fade = if ambience { 0.55 } else { 0.003 };
            let y = y * (t / fade).min(1.) * ((dur - t) / fade.max(0.02)).min(1.);
            peak = peak.max(y.abs());
            v.push(y);
        }
        let folder = if ambience { "ambience" } else { "sfx" };
        let mut out = BufWriter::new(File::create(format!("audio/{folder}/{name}.wav"))?);
        let len = 3 * v.len() as u32;
        out.write_all(b"RIFF")?;
        out.write_all(&(36 + len).to_le_bytes())?;
        out.write_all(b"WAVEfmt ")?;
        for n in [16u32, 65537, 48000, 144000, 24 * 65536 + 3] {
            out.write_all(&n.to_le_bytes())?;
        }
        out.write_all(b"data")?;
        out.write_all(&len.to_le_bytes())?;
        for y in v {
            out.write_all(&((y / peak * 5950000.) as i32).to_le_bytes()[..3])?;
        }
        out.flush()?;
    }
    Ok(())
}
