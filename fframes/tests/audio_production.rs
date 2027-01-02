//! Exercise the same module included by production videos without their local media.
#[path = "../../scripts/aset-bersama/audio/produksi.rs"]
mod produksi;
use fframes::{AudioTimestamp::*, AudioTrack, Effect, SpeechActivity, Stem};
use produksi::Profil::*;

#[test]
fn studio_profiles_keep_music_audible_and_do_not_key_the_entire_take() {
    for profile in [Geoverum, Flofarana, Hypoverum, Inverium] {
        let track = || AudioTrack::new("x", Second(0.)..Eof);
        let voice = profile.narasi(track(), None);
        assert!(matches!(voice.mix.activity, SpeechActivity::Detect(_)));
        let music = profile.musik(track());
        assert_eq!(music.mix.stem(), Stem::Music);
        let depth = music.mix.duck.unwrap().depth_db;
        assert!(depth < 0.);
        let level = |t: &AudioTrack<'_>| {
            t.mix
                .effects
                .iter()
                .rev()
                .find_map(|e| match e {
                    Effect::NormalizeLufs { lufs } => Some(*lufs),
                    _ => None,
                })
                .unwrap()
        };
        assert!((10.0..=14.0).contains(&(level(&voice) - level(&music) - depth)));
        let room = profile.suasana(track());
        assert_eq!(room.mix.stem(), Stem::Ambience);
        assert!((15.0..=20.0).contains(&(level(&voice) - level(&room))));
        let bed = profile.instrumen(track(), -5.);
        assert_eq!(bed.mix.effects, [] as [Effect; 0]);
        assert_eq!(bed.mix.gain_db, -5.);
        assert_eq!(bed.mix.duck, music.mix.duck);
        let contact = profile.kontak("cup", 60, 0.2, 1., 0.);
        let Second(start) = contact.range.start else {
            panic!("expected seconds")
        };
        let expected = match profile {
            Hypoverum => 0.8,
            Inverium => 2.3,
            Geoverum | Flofarana => 1.8,
        };
        assert!((start - expected).abs() < 1e-5);
    }
}
