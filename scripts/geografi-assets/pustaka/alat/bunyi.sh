#!/usr/bin/env bash
# Buat radar.wav dan gemuruh.wav. Pakai: bash bunyi.sh FOLDER_HASIL
set -euo pipefail
out=${1:?"Pakai: bash bunyi.sh FOLDER_HASIL"}
mkdir -p "$out"
ping='0.45*exp(-7*t)*sin(2*PI*1320*t)+0.18*exp(-9*t)*sin(2*PI*2640*t)'
ffmpeg -v error -y -f lavfi -i "aevalsrc='$ping|$ping':s=48000:d=0.8" \
    -af "afade=t=in:d=0.003,aecho=0.8:0.6:90|180:0.35|0.18" -c:a pcm_s16le "$out/radar.wav"
ffmpeg -v error -y -f lavfi -i "anoisesrc=c=brown:r=48000:d=6:seed=7" \
    -af "lowpass=f=170,highpass=f=38,tremolo=f=3.1:d=0.35,loudnorm=I=-20:TP=-3,aresample=48000" \
    -ac 2 -c:a pcm_s16le "$out/gemuruh.wav"
