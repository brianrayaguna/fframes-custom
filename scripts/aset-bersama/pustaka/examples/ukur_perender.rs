//! Ukur satu frame RGBA, termasuk persiapan geometri sinar dan pembacaan GPU.
//! Jalankan dalam mode rilis dengan pilihan cpu atau gpu, lebar, dan jumlah pasangan frame.
use std::{error::Error, time::Instant};

use fframes::three_d::*;

fn main() -> Result<(), Box<dyn Error>> {
    let mut args = std::env::args().skip(1);
    let gpu = match args.next().as_deref() {
        Some("cpu") => false,
        Some("gpu") => true,
        _ => return Err("Pilih cpu atau gpu".into()),
    };
    let width: u32 = args.next().as_deref().unwrap_or("640").parse()?;
    let count: u32 = args.next().as_deref().unwrap_or("9").parse()?;
    if width == 0 || !width.is_multiple_of(16) || count == 0 {
        return Err("Lebar harus kelipatan 16 dan jumlah pasangan minimal satu".into());
    }
    let height = width / 16 * 9;
    let mut raster = Renderer::new(width, height);
    if !gpu {
        raster = raster.cpu();
    }
    let tracer = raster.clone().ray_traced().samples(8).bounces(4);
    let device = tracer.device()?;
    if gpu && (!raster.uses_gpu() || device.software) {
        return Err("GPU fisik tidak tersedia".into());
    }
    eprintln!("{device:?}");
    let mut scene = Scene::new().environment(Environment::studio());
    scene.add(
        Node::mesh(Geometry::floor(12., 12.), Material::standard(0xece8dc)).shadows(false, true),
    );
    scene.add(
        Node::mesh(Geometry::cuboid(6., 3., 0.2), Material::standard(0xbc3424)).at(0., 1.5, -1.8),
    );
    scene.add(
        Node::mesh(
            Geometry::sphere(0.65, 32, 20),
            Material::metal(0xdbdfea, 0.18),
        )
        .at(-0.85, 0.65, 0.),
    );
    let body = scene.add(
        Node::mesh(
            Geometry::rounded_box(1., 1.6, 1., 0.08, 3),
            Material::standard(0x316b89),
        )
        .at(0.8, 0.8, 0.),
    );
    scene.add(Node::light(Light::sun(Rgb::WHITE, 1.5, vec3(-3., 4., 2.))));
    scene.add(Node::light(Light::point(Rgb::WHITE, 8., 6.)).at(2., 2., 1.));
    let camera = Camera::perspective(40.).orbit(vec3(0., 0.7, 0.), 5., 12., 16.);
    println!("api,lebar,tinggi,frame,urutan,perender,ms,jumlah_rgb");
    let mut previous = [None; 2];
    for frame in 0..=count {
        scene[body].rotation = euler(0., frame as f32 * 0.11, 0.);
        for order in 0..2 {
            let index = ((frame + order) % 2) as usize;
            let start = Instant::now();
            let pixels = if index == 0 {
                raster.render_pixels(&scene, &camera)
            } else {
                tracer
                    .try_render_prepared(&RayScene::new(&scene), &camera)?
                    .develop(&raster)
            };
            let ms = start.elapsed().as_secs_f64() * 1000.;
            assert_eq!(pixels.rgba.len(), width as usize * height as usize * 4);
            let sum: u64 = pixels
                .rgba
                .as_chunks::<4>()
                .0
                .iter()
                .map(|p| u64::from(p[0]) + u64::from(p[1]) + u64::from(p[2]))
                .sum();
            assert!(sum > 0 && sum < u64::from(width) * u64::from(height) * 765);
            assert_ne!(previous[index].replace(sum), Some(sum));
            if frame > 0 {
                let name = ["raster", "path"][index];
                println!(
                    "{},{width},{height},{frame},{order},{name},{ms:.3},{sum}",
                    device.api
                );
            }
        }
    }
    Ok(())
}
