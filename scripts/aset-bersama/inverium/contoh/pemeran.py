"""Empat pemeran uji buatan sendiri dan bidikan untuk `blender/manusia.py`.

python3 pemeran.py LEMBAR keluar.json. Buat pemeran baru untuk setiap episode; berkas ini
hanya memperlihatkan jangkauan bentuk, sudut kamera, tangan dan kain."""
import json
import sys

M, U = "macrodetails/", "macrodetails/universal-"


def dua(n, w):
    return {n.format(s): w for s in "lr"}


def mata(w):
    return dua("eyes/{}-eye-scale-incr", w)


TOKOH = {
    # Pedagang gempal: kepala lebar, dagu tenggelam, sorban besar. Siluet membulat.
    "saudagar": dict(
        target={M + "asian-male-old": .7, M + "caucasian-male-young": .3, U + "male-old-averagemuscle-maxweight": 1,
                "head/head-round": 1., "head/head-scale-horiz-incr": .8, **dua("cheek/{}-cheek-volume-incr", 1.),
                "nose/nose-scale-horiz-incr": 1., "nose/nose-volume-incr": 1., "chin/chin-width-incr": .7, **mata(.6)},
        rambut="pendek", tebal_rambut=.12, jenggot=.55, penutup="sorban", kepala=1.3, tangan=1.22,
        atasan=dict(lengan=.96, bawah=-2.6, kerah=.55, longgar=1.5, lengan_lebar=1.1, pita=.22),
        bawahan=dict(jenis="sarung", panjang=-6.6, lebar=.2)),
    # Juru tulis kurus: kepala panjang, hidung bungkuk, leher maju. Siluet menyudut.
    "juru_tulis": dict(
        target={M + "asian-male-young": .5, M + "asian-male-old": .5, U + "male-old-minmuscle-minweight": 1,
                "head/head-rectangular": .9, "head/head-scale-vert-incr": .9, "head/head-scale-horiz-decr": .8,
                **dua("cheek/{}-cheek-bones-incr", 1.3), **dua("cheek/{}-cheek-volume-decr", 1.1),
                "nose/nose-hump-incr": 1.2, "nose/nose-scale-vert-incr": .9, "nose/nose-scale-depth-incr": .8,
                "chin/chin-width-decr": .8, **dua("ears/{}-ear-scale-incr", .9), **mata(.5)},
        rambut="pendek", tebal_rambut=.12, penutup="topi", kepala=1.3, tangan=1.25,
        atasan=dict(lengan=.97, bawah=-1.9, kerah=.3, longgar=1.3, lengan_lebar=.7, pita=.18),
        bawahan=dict(jenis="sarung", panjang=-6.4, lebar=.1)),
    # Nakhoda: rahang persegi, bahu lebar, lengan tebal.
    "nakhoda": dict(
        target={M + "asian-male-young": .6, M + "african-male-young": .4, U + "male-young-maxmuscle-averageweight": 1.,
                "head/head-square": 1., "chin/chin-width-incr": 1., "chin/chin-bones-incr": 1.,
                "nose/nose-scale-horiz-incr": .8, "torso/torso-scale-horiz-incr": 1., "torso/torso-vshape-incr": .7, **mata(.5)},
        rambut="kuncir", tebal_rambut=.18, jenggot=.5, penutup="iket", kepala=1.25, tangan=1.28,
        tebal={"upperarm": 1.3, "lowerarm": 1.3, "lowerleg": 1.2},
        atasan=dict(lengan=.34, bawah=-.9, kerah=1.1, longgar=1., lengan_lebar=.5, pita=0),
        bawahan=dict(jenis="celana", panjang=-4.6, longgar=1.6)),
    # Penjual: wajah bulat, gelung, lengan baju lebar.
    "penjual": dict(
        target={M + "asian-female-young": 1, U + "female-young-averagemuscle-averageweight": 1, "head/head-oval": .8,
                **dua("cheek/{}-cheek-volume-incr", .5), "chin/chin-width-decr": .4, "nose/nose-scale-vert-decr": .4,
                "mouth/mouth-upperlip-volume-incr": .6, "mouth/mouth-lowerlip-volume-incr": .6, **mata(1.)},
        rambut="gelung", tebal_rambut=.18, kepala=1.3, tangan=1.15,
        atasan=dict(lengan=.7, bawah=-.9, kerah=.6, longgar=.9, lengan_lebar=1.3, pita=.16),
        bawahan=dict(jenis="sarung", panjang=-6.4, lebar=.14)),
}
WARNA = {
    "saudagar": dict(kulit="#c9763f", atasan="#a8434a", bawahan="#4a3a6e", sabuk="#e0a63f", penutup="#e9dcc2",
                     kerah="#e8b455", rambut="#3a2a2a", uban=.35, alis=1.25, kerut=1.2, kumis=1.3, benda2="#e3a72f"),
    "juru_tulis": dict(kulit="#d8925c", atasan="#3f5f8f", bawahan="#33314f", sabuk="#8f2f3a", penutup="#2a2440",
                       kerah="#e6dcc8", alis=.85, kerut=1.3, kumis=.5),
    "nakhoda": dict(kulit="#b56a3a", atasan="#d9cdb4", bawahan="#4f4a6b", sabuk="#c8452f", penutup="#b8332a", alis=1.35, kumis=1.),
    "penjual": dict(kulit="#dc9560", atasan="#2f8478", bawahan="#7a2f4c", sabuk="#e0a63f", kerah="#f0d9a0", kerut=.25, mata=1.3),
}
KOIN = [(.01, 0), (.34, 0), (.34, .1), (.3, .11), (.32, .12), (.32, .23), (.35, .24), (.35, .35), (.31, .36), (.33, .37),
        (.33, .48), (.3, .49), (.34, .5), (.34, .61), (.01, .61)]
LENGAN_TURUN = {s: dict(ke=(.2 * x, -.94, .04), siku=(.4 * x, 0, -1)) for s, x in (("L", 1), ("R", -1))}


def bidik(nama, tokoh, **k):
    return dict(dict(nama=nama, tokoh=TOKOH[tokoh], ukuran=[1200, 1200], skala=150, jarak=42), **k)


LEMBAR = {
    # Sudut rendah, koin di telapak, kepala miring menilai.
    "koin": lambda: [bidik("koin", "saudagar", tuju=(-.6, 5.3, 0), skala=125, hadap=-24, dongak=4, matahari=(-.75, .75, .6),
                           ekspresi=["tenang", "senyum", .35], lirik=(.35, .25),
                           telapak=dict(R=dict(profil=KOIN)),
                           pose=dict(tulang=(-3, 6, 3), kepala=(4, 14, 7), bahu=dict(R=6),
                                     lengan=dict(R=dict(ke=(.12, -.34, .62), siku=(-1, -.5, -.2), jari=(.72, .1, .7), telapak=(-.05, 1, .12), bentuk="tadah"),
                                                 L=dict(ke=(-.18, -.62, .42), siku=(1, -.2, -.3), jari=(-.9, -.1, .3), telapak=(0, .2, -1), bentuk="santai"))))],
    # Tiga perempat, pena terjepit, mata naik ke lawan bicara.
    "pena": lambda: [bidik("pena", "juru_tulis", tuju=(1.1, 4.9, 0), skala=130, hadap=28, dongak=12, matahari=(.8, .7, .45),
                           ekspresi=["tenang", "takut", .3], lirik=(.5, -.25), benda=dict(L=dict(jari=.06, dari=-.7, sampai=3.2, arah=(.55, .8, -.25))),
                           pose=dict(tulang=(16, 2, -3), kepala=(6, -8, -6), bahu=dict(L=9, R=4),
                                     lengan=dict(L=dict(ke=(.16, -.28, .62), siku=(1, -.6, 0), jari=(-.5, -.35, .8), telapak=(-.55, -.75, -.1), bentuk="cubit"),
                                                 R=dict(ke=(.3, -.52, .58), siku=(-1, -.4, -.2), jari=(.9, -.15, .35), telapak=(0, -1, .1), bentuk="buka", renggang=4))))],
    # Bayangan dan perintah: telapak maju ke kamera, badan memutar.
    "henti": lambda: [bidik("henti", "nakhoda", tuju=(.9, 4.9, 0), skala=108, jarak=24, hadap=14, dongak=4, matahari=(.9, .5, .25),
                            ekspresi="marah", lirik=(.1, 0),
                            pose=dict(tulang=(-2, 16, -6), kepala=(6, -18, 4), bahu=dict(L=10), pinggul=(-.2, 0, 0), miring=(0, 0, 4),
                                      lengan=dict(L=dict(ke=(.34, .1, .86), siku=(.7, -1, 0), jari=(.1, .95, .25), telapak=(.05, -.25, 1), bentuk="buka", renggang=9),
                                                  R=dict(ke=(-.5, -.78, -.1), siku=(-1, 0, -.5), bentuk="kepal"))))],
    # Terkejut: bahu naik, jari mencengkeram kain di dada.
    "kejut": lambda: [bidik("kejut", "penjual", tuju=(-.9, 5.1, 0), skala=130, hadap=-30, dongak=8, matahari=(-.7, .8, .5),
                            ekspresi="takut", lirik=(-.4, .05),
                            pose=dict(tulang=(-7, -6, 5), kepala=(-5, -12, 6), bahu=dict(L=14, R=10),
                                      lengan=dict(L=dict(ke=(-.14, -.22, .42), siku=(1, -.6, 0), jari=(-.75, .6, .1), telapak=(-.2, 0, -1), bentuk="cengkeram"),
                                                  R=dict(ke=(-.34, -.36, .52), siku=(-.8, -1, -.2), jari=(-.35, .75, .55), telapak=(.1, -.3, 1), bentuk="buka", renggang=8))))],
}
if __name__ == "__main__":
    json.dump(LEMBAR[sys.argv[1]](), open(sys.argv[2], "w"))
