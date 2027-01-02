//! Semua shader pustaka harus lolos kompilasi SkSL.
#[test]
fn shader_terkompilasi() {
    let (k, l) = (inverium::Kuas::new(), inverium::Lentur::new());
    for s in k.shader().into_iter().chain([l.shader()]) {
        fframes_skia_renderer::render::compile_shader(s).expect("shader");
    }
}
