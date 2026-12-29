#!/bin/zsh
# lihat.sh <hasil.png> <lebar kotak> <kolom> <gambar ...>: lembar kontak untuk memeriksa gambar.
set -e
if (( $# < 4 )); then sed -n '2p' $0; exit 2; fi
hasil=$1 w=$2 k=$3; shift 3; i=(); for f in $@; do i+=(-i $f); done; n=$#
f=""; o=""
for ((j=0;j<n;j++)); do f+="color=c=0x8a9a90:s=${w}x${w}[b$j];[$j:v]scale=${w}:${w}:force_original_aspect_ratio=decrease[a$j];[b$j][a$j]overlay=(W-w)/2:(H-h)/2:shortest=1:format=auto,trim=end_frame=1[v$j];"; o+="[v$j]"; done
ffmpeg -v error -y $i -filter_complex "${f}${o}concat=n=$n:v=1,tile=${k}x$(( (n+k-1)/k ))" -frames:v 1 $hasil
