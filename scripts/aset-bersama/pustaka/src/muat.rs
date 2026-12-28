//! Pemuat berkas model, tekstur, dan langit, serta pembantu penempatan.
//! Semua fungsi membaca berkas dari disk, jadi panggil di konstruktor, bukan di `render_frame`.
use crate::bentuk::Part;
use fframes::three_d::*;
use std::{
    collections::HashMap,
    path::{Path, PathBuf},
    sync::{Arc, LazyLock, Mutex, PoisonError},
};

/// Folder koleksi lokal dari folder proyek di `projects/<nama>`.
pub const KOLEKSI: &str = "../aset-bersama";

pub fn berkas(p: impl AsRef<Path>) -> Vec<u8> {
    let p = p.as_ref();
    std::fs::read(p).unwrap_or_else(|e| panic!("{}: {e}", p.display()))
}
/// Larik `f32` little endian, misalnya elevasi dari `alat/medan.py`.
pub fn angka(p: impl AsRef<Path>) -> Vec<f32> {
    berkas(p)
        .as_chunks::<4>()
        .0
        .iter()
        .map(|b| f32::from_le_bytes(*b))
        .collect()
}
/// Tekstur yang berulang `n` kali. `linear` untuk peta normal dan data.
pub fn ulang(p: impl AsRef<Path>, n: f32, linear: bool) -> Arc<Texture> {
    let b = berkas(p);
    let t = if linear {
        Texture::decode_linear(&b)
    } else {
        Texture::decode(&b)
    };
    Arc::new(t.expect("tekstur").repeat(n, n))
}
/// Bahan dari `<dir>/<nama>-warna.jpg` dan `<dir>/<nama>-normal.jpg`, diulang `n` kali per satuan UV.
/// Jika ada `<nama>-arm.jpg`, bayangan celah dan kekasarannya ikut dipakai. `roughness` di bawah 1
/// lalu membuat permukaannya lebih basah, dan `metalness` 1 membuatnya logam.
pub fn kulit(dir: impl AsRef<Path>, nama: &str, n: f32) -> Material {
    let d = dir.as_ref();
    let mut m = Material::standard(0xffffff)
        .map(ulang(d.join(format!("{nama}-warna.jpg")), n, false))
        .normal_map(ulang(d.join(format!("{nama}-normal.jpg")), n, true))
        .roughness(0.85);
    let arm = d.join(format!("{nama}-arm.jpg"));
    if arm.exists() {
        let arm = ulang(arm, n, true);
        m.metal_rough_map = Some(arm.clone());
        m = m.ao_map(arm).roughness(1.);
    }
    m
}
/// Cahaya lingkungan dari berkas HDR. Setiap berkas diurai sekali dan `Arc`-nya dipakai bersama,
/// jadi GPU juga menyiapkannya sekali walaupun fungsi ini dipanggil di setiap frame.
pub fn langit(p: impl AsRef<Path>, kuat: f32) -> Environment {
    static PETA: LazyLock<Mutex<HashMap<PathBuf, Arc<EnvironmentMap>>>> =
        LazyLock::new(Mutex::default);
    let p = p.as_ref();
    let mut peta = PETA.lock().unwrap_or_else(PoisonError::into_inner);
    let e = peta
        .entry(p.to_owned())
        .or_insert_with(|| Arc::new(EnvironmentMap::decode(&berkas(p)).expect("hdri")));
    Environment::map(e.clone(), kuat)
}
pub fn glb(p: impl AsRef<Path>) -> Model {
    let p = p.as_ref();
    Model::from_gltf(&berkas(p)).unwrap_or_else(|e| panic!("{}: {e}", p.display()))
}
/// glTF dengan berkas pendamping di folder yang sama.
pub fn gltf(p: impl AsRef<Path>) -> Model {
    let p = p.as_ref();
    Model::from_gltf_with(&berkas(p), |uri| std::fs::read(p.with_file_name(uri)).ok())
        .unwrap_or_else(|e| panic!("{}: {e}", p.display()))
}
/// Hanya node bernama `node` dari model, dipindah ke titik asal.
pub fn bagian(m: &Model, node: &str) -> Vec<(Arc<Geometry>, Material, Mat4)> {
    let s = &m.scene;
    let Some(root) = s.find(node) else {
        panic!("node {node}")
    };
    let inv = Mat4::from_translation(-s.world_position(root));
    let mut out = vec![];
    for id in std::iter::once(root).chain(s.descendants(root)) {
        if let Some(mesh) = s[id].as_mesh() {
            out.push((
                mesh.geometry.clone(),
                mesh.material.clone(),
                inv * s.world_matrix(id),
            ));
        }
    }
    out
}
/// Isi model sebagai satu geometri per bahan, sudah di koordinat dunia model.
pub fn isi(m: &Model) -> Vec<(Geometry, Material)> {
    let s = &m.scene;
    s.nodes()
        .filter_map(|(id, n)| {
            n.as_mesh().map(|q| {
                (
                    (*q.geometry).clone().transform(s.world_matrix(id)),
                    q.material.clone(),
                )
            })
        })
        .collect()
}
/// Pasang bagian-bagian model sebagai satu kelompok.
pub fn pasang(s: &mut Scene, parts: &[Part], p: Vec3, yaw: f32, k: f32) -> NodeId {
    let g = s.add(
        Node::group()
            .with_position(p)
            .with_rotation(Quat::from_rotation_y(yaw))
            .scaled(k),
    );
    for (a, m) in parts {
        s.add_to(g, Node::mesh(a.clone(), m.clone()));
    }
    g
}
/// Pasang model di `p`, diputar `yaw`, diskalakan `k`.
pub fn benda(s: &mut Scene, m: &Model, p: Vec3, yaw: f32, k: f32) -> NodeId {
    let i = m.add_to(s, None);
    s[i.root].position = p;
    s[i.root].rotation = Quat::from_rotation_y(yaw);
    s[i.root].scale = Vec3::splat(k);
    i.root
}
/// Matriks dari letak, putaran, dan skala.
pub fn trs(p: Vec3, yaw: f32, s: f32) -> Mat4 {
    Mat4::from_scale_rotation_translation(Vec3::splat(s), Quat::from_rotation_y(yaw), p)
}
/// Bidang tegak `w` x `h` yang teksturnya berulang tiap `ubin` meter.
pub fn bidang(w: f32, h: f32, ubin: f32) -> Geometry {
    skala_uv(Geometry::plane(w, h), w / ubin, h / ubin)
}
/// Lantai yang teksturnya berulang tiap `ubin` meter.
pub fn lantai(w: f32, h: f32, ubin: f32) -> Geometry {
    skala_uv(Geometry::floor(w, h), 1. / ubin, 1. / ubin)
}
/// Kalikan UV, untuk mengatur kerapatan tekstur.
pub fn skala_uv(mut g: Geometry, x: f32, y: f32) -> Geometry {
    for q in &mut g.uvs {
        q.x *= x;
        q.y *= y;
    }
    g
}
/// Potongan persegi dari tekstur, tegak menghadap +Z. `u`, `v` rentang 0..1 (v = 0 di atas).
pub fn layar(w: f32, h: f32, u: (f32, f32), v: (f32, f32)) -> Geometry {
    let p = |a: f32, b: f32| vec3((a - 0.5) * w, (0.5 - b) * h, 0.);
    Geometry::new(
        vec![p(u.0, v.0), p(u.1, v.0), p(u.1, v.1), p(u.0, v.1)],
        vec![Vec3::Z; 4],
        vec![
            vec2(u.0, v.0),
            vec2(u.1, v.0),
            vec2(u.1, v.1),
            vec2(u.0, v.1),
        ],
        vec![0, 3, 2, 0, 2, 1],
    )
}
