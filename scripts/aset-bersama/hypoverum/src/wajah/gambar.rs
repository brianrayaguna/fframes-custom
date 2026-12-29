//! Goresan lokal. Jari-jari kepala 100. Bidang tertutup menjaga pangkal
//! goresan berat dan ujung meruncing saat ukuran kepala berubah.
use super::{Kepala, Mimik, Raut, Waktu};
use fframes::{Svgr, svgr};

fn mata_senyum<'a>(girang: bool, detail: f32, tekan: f32) -> Svgr<'a> {
    let kiri = if girang {
        svgr!(<g transform={format!("translate(0 {})",1.6*(1.-tekan))}>
            <path d="M-74 2 C-73 -0.8 -71 -0.3 -68 0 Q-55 2 -45 8 Q-42 11 -47 13 C-55 13 -62 15 -71 18 Q-75 19 -73 15 Q-68 11 -60 9 Q-70 6 -75 4 Q-76 2 -74 2Z"/>
            <path d="M-74 3 Q-71 -2 -47 8 L-43 11 Q-45 6 -54 4 Q-72 -3 -74 3Z M-71 17 Q-55 10 -44 13 Q-55 12 -71 17Z"/>
            <path opacity={detail} d="M-65 22 Q-57 16 -46 16 Q-53 18 -65 22Z M-44 16 Q-52 22 -52 33 Q-50 27 -44 16Z M-75 12 Q-81 13 -85 17 Q-82 11 -75 12Z M-74 14 Q-80 17 -82 21 Q-82 17 -74 14Z"/>
        </g>)
    } else {
        svgr!(<g>
            <path d="M-74 10 C-75 6 -66 3 -56 3 C-46 2 -45 9 -49 12 C-53 16 -74 17 -74 10Z"/>
            <path d="M-66 20 Q-55 17 -47 12 Q-49 19.4 -66 20Z"/>
            <path opacity={detail} d="M-72 18 Q-80 18 -81 20 Q-78 20 -72 18Z M-72 19 Q-81 24 -81 26 Q-79 25 -72 19Z"/>
        </g>)
    };
    svgr!(<g>
        {kiri}
        <path d="M46 8 C46 2 55 1 64 3 Q75 5 72 12 C70 17 45 14 46 8Z"/>
        <path d="M44 13 Q54 17.5 65 18 Q54 23.6 44 13Z"/>
        <path opacity={detail} d="M70 17 Q75 14.4 83 16 Q77 17.3 70 17Z M69 18 Q78 18 83 21 Q76 21 69 18Z"/>
    </g>)
}

// Kedipan menutup kelopak di sekitar garis mata. Jaga alis dan dahi di tempat.
fn kelopak<'a>(isi: Svgr<'a>, kedip: f32) -> Svgr<'a> {
    if kedip >= 0.91 {
        svgr!(<path d="M-69 9 Q-44 14 -29 6 Q-44 19 -69 9Z M30 6 Q53 11 68 7 Q55 16 30 6Z"/>)
    } else {
        svgr!(<g transform={format!("translate(0 {}) scale(1 {})",10.*kedip,1.-kedip)}>{isi}</g>)
    }
}

fn mata_mimbar<'a>(tegas: bool, naik: f32, detail: f32, kedip: f32) -> Svgr<'a> {
    if tegas {
        return kelopak(
            svgr!(<g>
            <path d="M-78 2 Q-52 1 -30 1 C-22 1 -21 -4 -19 -3 Q-16 -2 -20 2 Q-22 5 -30 5 L-78 4 Q-80 3 -78 2Z M-64 17 C-70 12 -54 4 -37 3 Q-27 4 -35 9 C-44 14 -60 21 -64 17Z"/>
            <path d="M19 -2 Q19 -4 22 -2 Q25 1 32 0 L57 -1 Q83 -2 84 2 C84 5 68 2 59 3 Q71 7 67 13 Q62 17 39 8 Q34 6 34 4 Q19 5 19 -2Z"/>
            <path opacity={detail} d="M-51 25 Q-42 17 -31 13 Q-40 21 -51 25Z M36 12 Q47 14 56 18 Q44 17 36 12Z M10 -6 Q15 -1 21 0 Q14 1 10 -6Z"/>
        </g>),
            kedip,
        );
    }
    let angkat = -14.5 * naik;
    svgr!(<g>
        <g transform={format!("translate(0 {angkat})")}>
            <path d="M-64 -15 Q-57 -24 -36 -15 Q-52 -19 -61 -15 Q-65 -13 -64 -15Z M24 -14 Q32 -22 46 -13 Q34 -17 24 -14Z"/>
        </g>
        {kelopak(svgr!(<g>
        <path d="M-68 13 Q-61 10 -31 7 Q-35 10 -37 10 Q-36 15 -60 17 Q-67 17 -65 14Z M31 7 Q43 9 61 10 L59 12 Q67 20 36 12Z"/>
        <path transform={format!("translate(0 {})",2.5*naik)} opacity={detail} d="M-61 25 Q-45 16 -36 14 Q-50 24 -61 25Z M36 15 Q48 18 58 23 Q46 22 36 15Z"/>
        </g>), kedip)}
    </g>)
}

// Uraikan arah dalam sumbu kepala ke ruang lokal setiap mata. Mata kanan
// dicerminkan dan sudut kelopaknya berbeda dari mata kiri.
fn geser_pupil(m: Mimik, sudut: f32, sx: f32, sy: f32) -> (f32, f32) {
    let x = 6. * m.lirik.clamp(-1., 1.);
    let y = 4.5 * m.lirik_y.clamp(-1., 1.);
    let (s, c) = sudut.to_radians().sin_cos();
    ((x * c + y * s) / sx, (y * c - x * s) / sy)
}

/// Tepi yang tidak seragam menyisakan bagian putih tempat arah tatap terbaca.
fn mata_tekan<'a>(m: Mimik, detail: f32) -> Svgr<'a> {
    let marah = m.raut == Raut::Murka;
    let panik = m.raut == Raut::Panik;
    let tekan = m.tekan.clamp(0., 1.);
    let mata = |kanan: bool| {
        let (x, y, rot, sx, sy) = if panik {
            if kanan {
                (47., 8., 13., -0.92, 0.53)
            } else {
                (-49., 13., -11., 1., 0.54)
            }
        } else if marah {
            if kanan {
                (51., 6., 26., -0.87, 1.06)
            } else {
                (-51., 10., -27., 1.08, 1.25)
            }
        } else if kanan {
            (47., 7., 24., -0.92, 0.74)
        } else {
            (-48., 10., -29., 1., 0.79)
        };
        let sy = sy * (1. + 0.10 * (1. - tekan));
        let biji = marah.then(|| {
            let (dx,dy) = geser_pupil(m, rot, sx, sy);
            svgr!(<g transform={format!("translate({dx} {dy})")}>
                <path d="M-3 0 C-4 -4 2 -5 6 -4 C12 -3 10 4 5 4 C0 5 -4 3 -3 0Z"/>
                <path d="M-3 0 Q0 -5 6 -2 L0 0 Q4 -1 7 -1 Q4 1 2 1" stroke="#744b37" stroke-width="0.7" fill="none"/>
                <path d="M6.5 1.2 Q7 1 8 .8 Q7.6 2 6.5 2Z" fill="#fcdeae"/>
            </g>)
        });
        let tepi = if panik {
            svgr!(<g>
                <path d="M-23 2 C-21 -11 -5 -15 11 -11 Q24 -10 22 2 Q20 16 -5 13 Q-22 11 -23 2Z"/>
                <path d="M-16 0 C-15 -7 -4 -8 5 -7 Q18 -6 14 2 C12 8 -18 9 -16 0Z" fill="#fffeff"/>
                <path d="M-23 -11 Q-22 7 -12 10 Q-29 7 -23 -11Z M23 -12 Q18 -6 11 -6 Q20 -6 23 -12Z M-17 14 Q7 17 25 2 Q15 21 -17 14Z"/>
            </g>)
        } else {
            svgr!(<g>
                <path d="M-26 0 C-25 -9 -8 -14 9 -12 C22 -11 28 -3 23 6 C16 17 -25 17 -26 0Z"/>
                <path d="M-22 -.5 C-20 -8 -5 -12 10 -10 C20 -9 24 -2 20 4 C14 13 -24 13 -22 -.5Z" fill="#fffefe"/>
                {biji}
            </g>)
        };
        svgr!(<g transform={format!("translate({x} {y}) rotate({rot}) scale({sx} {sy})")}>
            {tepi}
            <path opacity={detail} d="M-24 7 Q-18 17 -2 17 Q-18 18 -24 7Z M-7 15 Q13 16 23 7 Q17 17 -7 15Z M14 -10 Q24 -7 27 1 Q24 -10 14 -10Z"/>
        </g>)
    };
    let alis = if panik {
        svgr!(<path d="M-55 -19 C-49 -22 -45 -31 -42 -29 Q-39 -25 -55 -19Z M37 -28 Q45 -25 50 -20 Q42 -19 37 -28Z"/>)
    } else if marah {
        svgr!(<g transform="translate(0 -6)">
            <path d="M-69 -23 Q-38 -12 -22 -3 Q-19 0 -25 0 Q-47 -11 -69 -21 Q-71 -23 -69 -23Z M-66 -18 L-23 -1 Q-20 2 -24 2 L-65 -17Z M-67 -15 Q-34 -5 -21 2 L-24 4 L-66 -14Z"/>
            <path d="M20 -5 Q36 -18 54 -27 Q59 -28 55 -24 Q36 -13 21 -2Z M21 -1 Q41 -16 59 -24 Q57 -21 22 1Z M23 2 Q44 -11 55 -15 L54 -13 L25 4Z"/>
        </g>)
    } else {
        svgr!(<g>
            <path d="M-72 -14 Q-59 -13 -31 -6 Q-23 -4 -24 -11 Q-18 -2 -26 -2 Q-49 -8 -72 -14Z M22 -12 Q20 -3 28 -6 Q50 -15 72 -17 Q45 -10 28 -3 Q18 0 22 -12Z"/>
            <path opacity={detail} d="M-20 -14 Q-15 -8 -18 -4 Q-18 -10 -20 -14Z M-16 -11 Q-13 -7 -15 -5Z M18 -14 Q13 -8 16 -4Z M13 -10 Q10 -7 13 -6Z"/>
        </g>)
    };
    let kantung = if panik {
        "M-50 25 Q-28 14 -20 5 Q-28 17 -50 25Z M21 4 Q28 13 44 19 Q29 16 21 4Z M-37 4 Q-29 2 -25 4 Q-30 5 -37 4Z"
    } else {
        "M-42 24 Q-28 11 -22 5 Q-28 16 -42 24Z M24 8 Q30 12 38 15 Q28 14 24 8Z"
    };
    svgr!(<g>{kelopak(svgr!(<g>{mata(false)}{mata(true)}</g>),m.kedip.clamp(0., 1.))}
        <g transform={format!("translate(0 {})",-11.*m.alis.clamp(0.,1.))}>{alis}</g>
        <path d={kantung} opacity={detail}/>
    </g>)
}

fn kumis<'a>(warna: [&'static str; 2], dy: f32, detail: f32, tinta: &'static str) -> Svgr<'a> {
    let [dasar, terang] = warna;
    svgr!(<g transform={format!("translate(0 {dy})")}>
        <path d="M-45 30 Q-44 19 -29 8 L-21 12 Q-18 7 -14 8 Q-8 11 -3 7 Q1 4 7 8 L12 11 Q18 5 23 6 Q41 13 45 26 Q45 35 39 42 Q36 46 34 41 Q34 32 28 32 Q8 32 3 28 Q-1 33 -18 33 L-31 35 Q-34 37 -33 44 C-32 51 -43 46 -45 30Z"
              fill={dasar} stroke={tinta} stroke-width="3.5" stroke-linejoin="round"/>
        <path d="M-44 29 Q-40 37 -37 37 Q-36 30 -26 28 Q-7 26 0 23 Q4 19 3 14 Q5 22 12 23 Q27 24 34 27 Q40 29 40 36 L43 30 Q42 39 37 42 L35 41 Q34 31 27 31 Q8 32 3 27 Q-2 32 -18 32 L-31 34 Q-35 36 -34 44 Q-39 48 -44 29Z" opacity="0.55"/>
        <g fill={terang}>
            <path d="M-42 29 Q-37 15 -29 11 L-23 13 Q-33 14 -42 29Z M-21 17 Q-18 9 -14 10 Q-6 13 0 9 Q-3 14 -12 13 Q-17 12 -21 17Z M13 13 Q18 6 24 9 Q37 14 41 23 Q27 9 13 13Z"/>
            <path d="M-40 33 Q-39 39 -36 42 Q-40 42 -40 33Z M5 9 Q10 10 12 14 Q7 10 5 9Z" opacity={detail}/>
        </g>
        <path opacity={detail} d="M-36 35 Q-38 31 -34 25 Q-36 32 -34 34Z M-30 34 Q-28 28 -25 24 Q-27 28 -28 34Z M-24 34 Q-21 27 -17 24 Q-20 29 -21 33Z M-15 32 L-10 26 L-12 32Z M-8 31 Q-3 27 -2 23 L-4 30Z M4 28 L3 20 L7 29Z M13 31 L10 25 L16 31Z M22 32 Q19 26 16 23 Q22 26 24 31Z M31 33 Q28 26 25 25 Q32 28 33 34Z M36 37 Q36 32 33 29 Q37 30 37 38Z M-26 19 Q-23 13 -20 12 Q-20 15 -26 19Z M9 10 Q17 14 18 21 Q15 15 9 10Z"/>
    </g>)
}

fn ruang_teriak(berkumis: bool) -> (f32, f32) {
    if berkumis { (27., 58.) } else { (16., 71.) }
}

fn mulut<'a>(m: Mimik, id: u32, berbulu: bool, tinta: &'static str, malam: bool) -> Svgr<'a> {
    let buka = m.buka.clamp(0., 1.);
    let turun = if berbulu { 11. } else { 0. };
    match m.raut {
        Raut::Panik => {
            return svgr!(<g transform={format!("translate({} {})",1.3*m.tekan, turun*2.4)}>
            <path d="M-28 23 Q-21 13 -19 13 Q-16 13 -14 16 Q-8 10 -5 10 Q-2 10 1 14 Q10 8 13 8 Q16 8 22 18 Q23 21 19 20 L13 13 Q3 20 1 19 Q-1 19 -5 15 Q-14 23 -16 20 L-19 18 L-27 27 Q-30 28 -28 23Z"/>
            <path d="M-7 34 Q-4 24 4 21 Q6 23 -7 34Z M-1 40 Q2 27 14 21 Q15 23 -1 40Z"/>
        </g>);
        }
        Raut::Senyum | Raut::Girang if buka < 0.035 => {
            return svgr!(<g transform={format!("translate(0 {})",turun*1.75)}>
            <path d="M-38 23 C-28 33 15 33 36 20 Q34 15 37 15 Q42 21 37 23 C15 38.1 -29 37.1 -39 25.5 Q-40 22 -38 23Z M-43 26 Q-41 27 -41 34 Q-49 25 -43 26Z M43 19 Q47 18 43 28 Q41 20 43 19Z"/>
        </g>);
        }
        Raut::Murka | Raut::Tegas | Raut::Reda | Raut::Bicara if buka < 0.035 => {
            return if berbulu {
                Svgr::empty()
            } else {
                svgr!(<path d="M-25 30 Q-7 22 22 27 Q25 30 21 30 Q-12 28 -25 30Z M-25 28 Q-24 34 -29 35Z"/>)
            };
        }
        _ => {}
    }

    let (bentuk, isi) = match m.raut {
        Raut::Teriak => {
            let (y, tinggi) = ruang_teriak(berbulu);
            let h = y + tinggi * buka;
            let bentuk = format!(
                "M-31 {h} C-35 {} -23 {} -13 {y} Q-8 {} -4 {} Q1 {} 5 {} Q11 {} 16 {y} Q24 {} 32 {h} Q2 {} -31 {h}Z",
                h - 18.,
                y + 4.,
                y - 3.,
                y + 4.,
                y - 1.,
                y + 3.,
                y - 1.,
                y + 14.,
                h - 7.
            );
            let dx = m.lidah.clamp(-1., 1.) * 6.9;
            let isi = svgr!(<g transform={format!("translate(0 {y}) scale(1 {})",tinggi*buka/72.)}>
                <path d="M-35 66 Q-16 23 -10 14 L-5 19 Q8 9 20 17 L17 -4 L-23 -6Z" fill="#836965"/>
                <g transform={format!("translate(1 73) skewX({}) translate(-1 -73)",-dx*1.33)}>
                    <path d="M-10 80 Q-16 71 -9 61 Q-5 57 -13 52 Q-21 48 -13 39 Q-6 31 1 24 C10 17 20 23 14 28 Q5 34 6 41 Q14 51 6 58 Q0 65 5 77Z" fill="#cf7561" stroke={tinta} stroke-width="4.2" stroke-linejoin="round"/>
                    <path d="M-9 76 Q-10 68 -6 64 Q0 58 -11 50 Q-16 45 -5 39 Q-9 48 1 53 Q4 57 -1 65 L1 78Z" fill="#974b3d"/>
                    <path d="M1 66 Q9 51 1 44 Q-6 37 9 25 Q18 22 10 30 Q2 38 6 44 Q13 52 1 66Z" fill="#ffe78f"/>
                </g>
            </g>);
            (bentuk, isi)
        }
        Raut::Girang => {
            let h = 26. + 44. * buka + turun * 0.55;
            let y = 18. + turun;
            let bentuk = format!(
                "M-34 {y} Q-9 {} 34 {} C38 {} 31 {h} 1 {h} C-22 {h} -28 {} -34 {y}Z",
                y + 11.,
                y - 2.,
                y + 13.,
                y + 19.
            );
            let isi = svgr!(<g transform={format!("translate(0 {y})")}>
                <path d="M-42 -6 L-13 -4 Q-17 23 -21 42Z" fill="#f3d9cc"/>
                <path d="M-24 49 Q-29 5 -6 0 L48 -2 L47 61 L-17 62Z" fill="#cf7966" stroke={tinta} stroke-width="2.1"/>
                <path d="M-4 62 Q-11 38 11 -9 L51 -9 L57 70Z" fill="#92493f"/>
                <path d="M-23 42 Q-25 15 -13 4 L-8 3 Q-22 16 -23 42Z" fill="#ffe297"/>
            </g>);
            (bentuk, isi)
        }
        _ => {
            let kecil = m.raut == Raut::Bicara;
            let lebar = if kecil { 18. } else { 29. };
            let atas = if berbulu { 18. - 10. * buka } else { 14. };
            let tengah = if berbulu { atas + 7. } else { atas + 2. };
            let h = tengah + buka * if kecil { 32. } else { 58. };
            let sisi = h - 12. * buka;
            let bentuk = format!(
                "M-{lebar} {atas} Q-2 {} {lebar} {atas} L{lebar} {sisi} C{lebar} {} -{lebar} {} -{lebar} {sisi}Z",
                atas + 3.,
                h + 4. * buka,
                h + 4. * buka
            );
            let isi = svgr!(<g transform={format!("translate(0 {})", h-if kecil {16.} else {29.*buka})}>
                <path d="M-36 28 Q-24 -13 13 -4 Q31 1 36 21 L39 51 L-37 48Z" fill="#89433e"/>
                <path d="M-39 7 Q4 -16 29 16 L32 35 L-39 38Z" fill="#d17b68"/>
                <path d="M-32 16 Q-24 -6 -5 -5 Q16 -6 34 12 Q12 -4 -7 -3 Q-26 -1 -32 16Z"/>
            </g>);
            (bentuk, isi)
        }
    };
    let lipatan = (m.raut==Raut::Girang).then(|| svgr!(<path d="M-39 13 Q-46 17 -44 28 Q-42 21 -39 13Z M32 8 Q41 13 42 23 Q36 14 32 8Z"/>));
    let tag = format!("hypo-bibir-{id}");
    let url = format!("url(#{tag})");
    let rongga = if malam { "#a38b99" } else { "#c3a7a2" };
    svgr!(<g>
        <defs><clipPath id={tag}><path d={bentuk.clone()} /></clipPath></defs>
        <path d={bentuk.clone()} fill={rongga}/>
        <g clip-path={url}>{isi}</g>
        <path d={bentuk} fill="none" stroke={tinta} stroke-width="3.1" stroke-linejoin="round"/>
        {lipatan}
    </g>)
}

fn keringat<'a>(t: f32) -> Svgr<'a> {
    if t <= 0. {
        return Svgr::empty();
    }
    let tetes = |x: f32, y: f32, d: f32, k: f32, b: f32| {
        let a = ((t - d) / (1. - d)).clamp(0., 1.);
        let skala = k * (a * 6.1).min(1.);
        let turun = a * a * (3. - 2. * a) * b;
        svgr!(<g transform={format!("translate({} {}) rotate({}) scale({skala})",x-x.signum()*0.15*turun,y+turun,x*0.063)}>
            <path d="M-5 -1 Q-7 6 0 12 Q5 13 6 4 Q6 -2 2 -8Z"/>
            <path d="M0 -13 Q-5 -4 -5 1 C-5 9 5 11 5 1 Q5 -4 0 -13Z" fill="#19daec"/>
            <path d="M-3 -2 Q-1 -7 0 -5 Q1 1 -2 3 Q-4 2 -3 -2Z" fill="#faffff"/>
        </g>)
    };
    svgr!(<g>{tetes(-76.,-24.,0.,1.,39.)}{tetes(76.,-3.,0.17,0.86,26.)}{tetes(-71.,28.,0.42,0.75,13.)}</g>)
}

pub(super) fn wajah<'a>(kepala: Kepala, m: Mimik, lebar: f32, id: u32) -> Svgr<'a> {
    let tinta = match kepala.waktu {
        Waktu::Siang | Waktu::Senja | Waktu::Api => "#211311",
        Waktu::Malam | Waktu::Sorot => "#120e19",
        Waktu::Netral => "#180e0e",
    };
    let detail = ((lebar - 70.) / 83.).clamp(0., 1.);
    let senyum = matches!(m.raut, Raut::Senyum | Raut::Girang);
    let tekan = m.tekan.clamp(0., 1.);
    let kedip = m.kedip.clamp(0., 1.);
    let dahi = senyum.then(|| svgr!(<path transform={format!("translate(0 {})", -4.5 * m.alis.clamp(0.,1.)-1.5*tekan)}
        opacity={detail} d="M-18 -28 Q-7 -31.4 11 -28 Q-8 -28 -18 -28Z M-28 -21 Q-13 -26.5 10 -24 Q-13 -22.4 -28 -21Z"/>));
    let mata = match m.raut {
        Raut::Senyum | Raut::Girang => {
            kelopak(mata_senyum(m.raut == Raut::Girang, detail, tekan), kedip)
        }
        Raut::Tegas | Raut::Reda | Raut::Bicara => {
            mata_mimbar(m.raut == Raut::Tegas, m.alis.clamp(0., 1.), detail, kedip)
        }
        _ => mata_tekan(m, detail),
    };
    let kumis = kepala.kumis.map(|warna| {
        let dy = match m.raut {
            Raut::Tawa => -3. - 10. * m.buka.clamp(0., 1.),
            Raut::Bicara => -3. - 9. * m.buka.clamp(0., 1.),
            Raut::Teriak => -6.,
            Raut::Panik => -7.,
            Raut::Murka => 7.,
            Raut::Tegas | Raut::Reda => 4.,
            _ => 0.,
        };
        kumis(warna, dy, detail, tinta)
    });
    svgr!(<g fill={tinta}>
        {dahi}{mata}
        {mulut(m, id, kepala.kumis.is_some(), tinta, matches!(kepala.waktu, Waktu::Malam | Waktu::Sorot))}
        {kumis}
        {keringat(m.keringat)}
    </g>)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn teriakan_menyisakan_tepi_dagu_untuk_kedua_jenis_wajah() {
        for kumis in [false, true] {
            let (y, tinggi) = ruang_teriak(kumis);
            // Lebar setengah mulut 32 dan tinta 1.55 di tiap tepi.
            assert!((32_f32.hypot(y + tinggi) + 1.55) < 96.);
            assert!(tinggi > 50.);
        }
    }
}

#[cfg(test)]
mod arah_tatap {
    use super::*;

    #[test]
    fn dua_mata_melihat_ke_titik_yang_sama_meski_satu_dicerminkan() {
        let m = Mimik {
            lirik: 0.6,
            lirik_y: -1.,
            ..Raut::Murka.pada(0)
        };
        for (sudut, sx, sy) in [(-27., 1.08, 1.25), (26., -0.87, 1.06)] {
            let (x, y) = geser_pupil(m, sudut, sx, sy);
            let (s, c) = sudut.to_radians().sin_cos();
            assert!((c * x * sx - s * y * sy - 3.6).abs() < 0.001);
            assert!((s * x * sx + c * y * sy + 4.5).abs() < 0.001);
        }
    }
}
