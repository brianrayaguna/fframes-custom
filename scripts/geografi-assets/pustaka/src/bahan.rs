//! Bahan bertekstur. Buat berkasnya dengan `alat/tekstur.py`.
use fframes::three_d::*;
use std::sync::Arc;

/// Tekstur warna dari isi JPG atau PNG.
pub fn color(bytes: &[u8]) -> Arc<Texture> {
    Arc::new(Texture::decode(bytes).expect("tekstur warna"))
}
/// Tekstur data, misalnya peta normal.
pub fn data(bytes: &[u8]) -> Arc<Texture> {
    Arc::new(Texture::decode_linear(bytes).expect("tekstur data"))
}
/// Permukaan laut dari `air.jpg` dan `riak.png`.
pub fn water(map: Arc<Texture>, ripple: Arc<Texture>) -> Material {
    Material::standard(0xffffff)
        .map(map)
        .roughness(0.20)
        .clearcoat(0.5)
        .env_intensity(0.9)
        .normal_map(ripple)
        .normal_scale(0.4)
        .double_sided()
}
/// Materi panas dari `lava.jpg`, `lava-nyala.jpg`, dan `lava-normal.png`.
pub fn lava(map: Arc<Texture>, glow: Arc<Texture>, normal: Arc<Texture>) -> Material {
    let mut m = Material::standard(0xff9a5a)
        .map(map)
        .normal_map(normal)
        .normal_scale(1.3)
        .roughness(0.55)
        .env_intensity(0.35)
        .emissive(0xff6a26, 0.62);
    m.emissive_map = Some(glow);
    m
}
/// Batuan padat dari `batu.jpg` dan `batu-normal.png`.
pub fn rock(map: Arc<Texture>, normal: Arc<Texture>) -> Material {
    Material::standard(0xffffff)
        .map(map)
        .normal_map(normal)
        .normal_scale(1.5)
        .roughness(0.38)
        .metalness(0.35)
        .env_intensity(2.2)
}
