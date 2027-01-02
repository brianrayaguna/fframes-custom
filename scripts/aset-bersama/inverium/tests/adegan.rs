use fframes::{AudioTimestamp, media::CaptionTrack};
use inverium::{Aksen, Arahan, Kamera, Label, Nada, Rangkaian, Saat, Sambung};

const MEJA: Kamera = Kamera {
    x: 960.,
    y: 540.,
    zum: 1.,
};
const TANGAN: Kamera = Kamera {
    x: 950.,
    y: 830.,
    zum: 1.2,
};

fn rekaman(waktu: f64) -> CaptionTrack {
    CaptionTrack::from_json(&format!(
        r#"{{"cues":[
        {{"start":0,"end":0.8,"words":[
            {{"text":"Peti","start":0,"end":0.4}},
            {{"text":"itu","start":0.4,"end":0.8}}]}},
        {{"start":{waktu},"end":4,"words":[
            {{"text":"KOSONG!","start":{waktu},"end":2.4}},
            {{"text":"Peti","start":3,"end":3.4}},
            {{"text":"kedua","start":3.4,"end":4}}]}}
    ]}}"#
    ))
    .unwrap()
}

fn pembuka() -> Arahan<'static> {
    let mut a = Arahan::baru(Saat::Awal, "tertutup", Sambung::Potong(MEJA), Nada::SIANG);
    a.tujuan = Some(TANGAN);
    a
}

fn bukti() -> Arahan<'static> {
    let mut b = Arahan::baru(
        Saat::Kata("itu kosong"),
        "terbuka",
        Sambung::Padan,
        Nada::MENDUNG,
    );
    b.aksen = Some(Aksen {
        berkas: "tutup.wav",
        puncak: 0.08,
        antisipasi: false,
        gain_db: -7.,
    });
    b.label = Some(Label {
        berkas: "nol.png",
        kiri_atas: (340., 420.),
        baca: 24,
    });
    b
}

#[test]
fn rekaman_baru_menggeser_bukti_tanpa_membocorkan_bunyi_atau_teks() {
    for (waktu, mulai) in [(1.01, 37), (1.51, 49), (2., 60)] {
        let r = Rangkaian::susun(&rekaman(waktu), 12, 120, &[pembuka(), bukti()]).unwrap();
        assert!(matches!(
            r.narasi("suara.wav").range.start,
            AudioTimestamp::Frame(12)
        ));
        let sebelum = r.pada(mulai - 1);
        let sesudah = r.pada(mulai);
        assert_eq!((sebelum.isi, sesudah.isi), ("tertutup", "terbuka"));
        assert_eq!(sebelum.panggung.kamera, TANGAN);
        assert_eq!(sesudah.panggung.kamera, TANGAN);
        assert_eq!(sebelum.nada.kuat, Nada::SIANG.kuat);
        assert_eq!(sesudah.nada.kuat, Nada::MENDUNG.kuat);
        assert!(sebelum.label.is_none());
        assert_eq!(sesudah.label.unwrap().berkas, "nol.png");
        let s = r.aksen().next().unwrap();
        assert!((s.mix.offset - 0.075).abs() < 1e-6);
        assert_eq!(s.mix.gain_db, -7.);
        assert!(matches!(s.range.start,AudioTimestamp::Frame(i) if i == mulai));
    }
}

#[test]
fn rembes_menahan_pose_dan_kamera_sebelum_menyusuri_ruang() {
    let mut b = bukti();
    b.sambung = Sambung::Rembes {
        pusat: (930., 810.),
        lama: 24,
    };
    b.tujuan = Some(MEJA);
    b.aksen.as_mut().unwrap().antisipasi = true;
    let r = Rangkaian::susun(&rekaman(2.), 0, 96, &[pembuka(), b]).unwrap();
    let s = r.aksen().next().unwrap();
    let AudioTimestamp::Second(t) = s.range.start else {
        panic!()
    };
    assert!((t + 0.08 - 2.).abs() < 0.0001);
    for i in 48..72 {
        let a = r.pada(i);
        assert_eq!(a.bawah, Some(("tertutup", 47)));
        assert_eq!(a.panggung.kamera, TANGAN);
        assert!(a.label.is_none());
        assert!(a.maju > 0. && a.maju <= 1.);
    }
    assert!(r.pada(72).label.is_some());
    assert!(r.pada(72).bawah.is_none());
    assert_eq!(r.pada(95).panggung.kamera, MEJA);
    assert_eq!(
        r.pada(59).nada.kuat,
        Nada::SIANG.campur(Nada::MENDUNG, 0.5).kuat
    );
    b.label.as_mut().unwrap().baca = 25;
    assert!(
        Rangkaian::susun(&rekaman(2.), 0, 96, &[pembuka(), b])
            .unwrap_err()
            .contains("waktu baca")
    );
}

#[test]
fn judul_boleh_masuk_di_jeda_sebelum_narator() {
    let judul = Arahan::baru(Saat::Jeda("kosong"), "bab", Sambung::Padan, Nada::SIANG);
    let r = Rangkaian::susun(&rekaman(2.), 0, 96, &[pembuka(), judul, bukti()]).unwrap();
    assert_eq!(
        r.batas().collect::<Vec<_>>(),
        [(0, "tertutup"), (20, "bab"), (48, "terbuka")]
    );
    assert!(r.pada(47).label.is_none());
}

#[test]
fn menolak_pemicu_rancu_benturan_dan_gerak_yang_tidak_muat() {
    let kata = rekaman(2.);
    for (s, pesan) in [
        (Saat::Kata("peti"), "berulang"),
        (Saat::Kata("hilang"), "tidak ditemukan"),
        (Saat::Jeda("kedua"), "Tidak ada jeda"),
        (Saat::Awal, "urutan"),
    ] {
        let mut b = bukti();
        b.saat = s;
        assert!(
            Rangkaian::susun(&kata, 0, 96, &[pembuka(), b])
                .unwrap_err()
                .contains(pesan)
        );
    }
    let mut b = bukti();
    b.sambung = Sambung::Rembes {
        pusat: (930., 810.),
        lama: 49,
    };
    assert!(Rangkaian::susun(&kata, 0, 96, &[pembuka(), b]).is_err());
    assert!(Rangkaian::susun(&kata, 1, 96, &[pembuka()]).is_err());
    assert!(Rangkaian::susun(&kata, 0, 96, &[]).is_err());
}

#[test]
fn puncak_bunyi_tetap_terdengar_dalam_frame_bukti_setelah_mixing() {
    use fframes::{
        AudioData, AudioMap, AudioMixer, DynamicMediaProvider, TimeBase, media::PreloadedAudioData,
    };

    let mut media = DynamicMediaProvider::default();
    let mut sampel = vec![0.; 4800];
    sampel[3840] = 0.5; // Puncak pada 80 ms.
    media.audio.insert(
        "tutup.wav".into(),
        AudioData::Preloaded(PreloadedAudioData {
            samples: sampel.into(),
            sample_rate: 48000,
            right: None,
        }),
    );
    let waktu = TimeBase {
        fps: 24,
        sample_rate: 48000,
    };
    for boleh in [false, true] {
        let mut b = bukti();
        b.aksen.as_mut().unwrap().antisipasi = boleh;
        let r = Rangkaian::susun(&rekaman(2.), 0, 96, &[pembuka(), b]).unwrap();
        let map: AudioMap = r.aksen().collect();
        let trek = map
            .resolve_with_scenes(None, &waktu, |_| Ok(0.1))
            .unwrap()
            .unwrap();
        let mut mixer = AudioMixer::new(
            Some(&trek),
            Some(&media),
            48000,
            0..192000,
            192000,
            Default::default(),
        );
        let (kiri, _) = mixer.render_all();
        let (i, puncak) = kiri
            .iter()
            .enumerate()
            .max_by(|a, b| a.1.total_cmp(b.1))
            .unwrap();
        assert!(*puncak > 0.2, "Puncak hilang: {puncak}");
        assert_eq!(i / 2000, 48);
        if boleh {
            assert_eq!(i, 96000);
        } else {
            assert!(kiri[..96000].iter().all(|s| *s == 0.));
        }
    }
}

#[test]
fn periksa_label_dan_bunyi_sebelum_render() {
    use fframes::{DynamicMediaProvider, rendered_image};
    let mut media = DynamicMediaProvider::default();
    let mut b = bukti();
    let susun = |b| Rangkaian::susun(&rekaman(2.), 0, 96, &[pembuka(), b]).unwrap();
    assert!(
        susun(b)
            .periksa_media(&media)
            .unwrap_err()
            .contains("derau.png")
    );
    media
        .images
        .insert("derau.png".into(), rendered_image(1, 1, vec![255; 4]));
    assert!(
        susun(b)
            .periksa_media(&media)
            .unwrap_err()
            .contains("nol.png")
    );
    media.images.insert(
        "nol.png".into(),
        rendered_image(80, 40, vec![255; 80 * 40 * 4]),
    );
    assert!(
        susun(b)
            .periksa_media(&media)
            .unwrap_err()
            .contains("tutup.wav")
    );
    b.aksen = None;
    susun(b).periksa_media(&media).unwrap();
    b.label.as_mut().unwrap().kiri_atas = (1870., 200.);
    assert!(
        susun(b)
            .periksa_media(&media)
            .unwrap_err()
            .contains("keluar kanvas")
    );
}

#[test]
fn mata_tetap_di_sepertiga_layar_sampai_kamera_berhenti() {
    let mut a = pembuka();
    a.tujuan = Some(Kamera::bidik((640., 360.), (640., 360.), 2.));
    a.tahan = 8;
    let r = Rangkaian::susun(&rekaman(2.), 0, 96, &[a]).unwrap();
    for i in 0..96 {
        let panggung = r.pada(i).panggung;
        let (x, y, _) = panggung.titik(640., 360., 1.);
        assert!((x - 640.).abs() < 0.001 && (y - 360.).abs() < 0.001);
        assert_eq!(panggung.kamera == a.tujuan.unwrap(), i >= 87);
        for dalam in [0., 0.5, 1., 1.4] {
            let ((l, t), (r, b)) = panggung.bidang_terlihat(dalam);
            let (x, y, _) = panggung.titik(l, t, dalam);
            let (w, h, _) = panggung.titik(r, b, dalam);
            assert!(x.abs() < 0.001 && y.abs() < 0.001);
            assert!((w - 1920.).abs() < 0.001 && (h - 1080.).abs() < 0.001);
        }
    }
    a.tahan = usize::MAX;
    assert!(Rangkaian::susun(&rekaman(2.), 0, 96, &[a]).is_err());
}
