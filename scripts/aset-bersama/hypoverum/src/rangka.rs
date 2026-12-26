//! The skeleton: bone names and motion clips of Microsoft Rocketbox, with short legs and arms.
//! Units are meters. The figure stands on y 0 and faces +Z; its left side is +X.
use fframes::three_d::*;
use pustaka_bersama::{muat, tokoh::Orang};
use std::collections::HashMap;

/// Any Rocketbox figure: only its bones are used.
const SUMBER: &str = "models/tokoh/tani.glb";

pub struct Rangka {
    pub orang: Orang,
    /// Model node of a bone, by its name without the prefix `Bip01 `.
    pub tulang: HashMap<String, NodeId>,
    /// Joints in the order that skins use, with their matrices in the bind pose.
    pub sendi: Vec<NodeId>,
    pub ikat: Vec<Mat4>,
}
/// How much of the length of a grown-up bone stays.
fn ukuran(n: &str) -> Vec3 {
    let akhir = n.rsplit(' ').next().unwrap_or(n);
    match akhir {
        "Bip01" => Vec3::splat(0.415),
        "Spine" | "Spine1" | "Spine2" | "Neck" => Vec3::splat(0.55),
        "Head" => Vec3::splat(0.5),
        "Thigh" => vec3(0.55, 0.5, 0.92),
        "Calf" | "Foot" => Vec3::splat(0.415),
        "Toe0" => Vec3::splat(0.55),
        "Clavicle" => Vec3::splat(0.55),
        "UpperArm" => Vec3::splat(0.68),
        "Forearm" => Vec3::splat(0.66),
        "Hand" => Vec3::splat(0.66),
        // Few thick fingers stand further apart.
        "Finger1" | "Finger2" | "Finger3" => vec3(1.05, 1., 2.1),
        _ if akhir.starts_with("Finger") => Vec3::splat(1.05),
        _ => Vec3::ONE,
    }
}
impl Rangka {
    pub fn muat(koleksi: &str) -> Self {
        let mut m = muat::glb(format!("{koleksi}/{SUMBER}"));
        m.animations.clear();
        let mut tulang = HashMap::new();
        let id: Vec<NodeId> = m.scene.nodes().map(|(i, _)| i).collect();
        for i in &id {
            let n = &mut m.scene[*i];
            n.object = Object::Group;
            let Some(nama) = n.name.as_deref().map(str::to_owned) else {
                continue;
            };
            n.position *= ukuran(&nama);
            tulang.insert(nama.strip_prefix("Bip01 ").unwrap_or(&nama).to_owned(), *i);
        }
        let orang = Orang { m };
        let mut r = Self {
            orang,
            tulang,
            sendi: vec![],
            ikat: vec![],
        };
        // Bind pose: straight arms, away from the body, so that nothing melts into it.
        for (sisi, x) in [("L", 1.), ("R", -1.)] {
            let d = vec3(x * 0.80, -0.60, 0.);
            for (a, b) in [
                ("UpperArm", "Forearm"),
                ("Forearm", "Hand"),
                ("Hand", "Finger2"),
            ] {
                let (a, b) = (r.id(&format!("{sisi} {a}")), r.id(&format!("{sisi} {b}")));
                arahkan(&mut r.orang.m.scene, a, b, d);
            }
        }
        // Spread fingers, so that each gets its own skin.
        for s in ["L", "R"] {
            for (n, a) in [("Finger1", 1.), ("Finger3", -1.)] {
                let id = r.id(&format!("{s} {n}"));
                r.orang.m.scene[id].rotation *= Quat::from_rotation_y(a * 0.22);
            }
        }
        r.sendi = id;
        r.ikat = r
            .sendi
            .iter()
            .map(|i| r.orang.m.scene.world_matrix(*i))
            .collect();
        r
    }
    pub fn id(&self, n: &str) -> NodeId {
        *self.tulang.get(n).unwrap_or_else(|| panic!("tulang {n}"))
    }
    /// Index of a bone in the skin.
    pub fn nomor(&self, n: &str) -> usize {
        self.id(n).index()
    }
    /// Place of a joint in the bind pose.
    pub fn titik(&self, n: &str) -> Vec3 {
        self.orang.m.scene.world_position(self.id(n))
    }
    pub fn kulit(&self) -> Skin {
        Skin {
            joints: self.sendi.clone(),
            inverse_bind_matrices: std::sync::Arc::new(
                self.ikat.iter().map(Mat4::inverse).collect(),
            ),
        }
    }
}
pub fn putar_dunia(s: &Scene, i: NodeId) -> Quat {
    s.world_matrix(i).to_scale_rotation_translation().1
}
pub fn setel_dunia(s: &mut Scene, i: NodeId, q: Quat) {
    let induk = s[i].parent().map_or(Quat::IDENTITY, |p| putar_dunia(s, p));
    s[i].rotation = (induk.inverse() * q).normalize();
}
/// Turns bone `a` so that its child `b` lies in the direction `d`.
pub fn arahkan(s: &mut Scene, a: NodeId, b: NodeId, d: Vec3) {
    let kini = (s.world_position(b) - s.world_position(a)).normalize_or(Vec3::Y);
    let q = Quat::from_rotation_arc(kini, d.normalize_or(Vec3::Y)) * putar_dunia(s, a);
    setel_dunia(s, a, q);
}
/// Two bones reach for `tuju`; the middle joint bends towards `siku`.
pub fn raih(s: &mut Scene, [a, b, c]: [NodeId; 3], tuju: Vec3, siku: Vec3) {
    let (pa, pb, pc) = (
        s.world_position(a),
        s.world_position(b),
        s.world_position(c),
    );
    let (l1, l2) = ((pb - pa).length(), (pc - pb).length());
    let v = tuju - pa;
    let d = v.length().clamp((l1 - l2).abs() + 1e-3, (l1 + l2) * 0.998);
    let u = v.normalize_or(-Vec3::Y);
    let m = (d * d + l1 * l1 - l2 * l2) / (2. * d);
    let h = (l1 * l1 - m * m).max(0.).sqrt();
    let n = (siku - u * siku.dot(u)).normalize_or(u.any_orthonormal_vector());
    arahkan(s, a, b, u * m + n * h);
    let pb = s.world_position(b);
    arahkan(s, b, c, pa + u * d - pb);
}
