#!/bin/bash
# $1: path dalam repo Microsoft Rocketbox (MIT)
f="sumber/rb/${1#Assets/}"; mkdir -p "$(dirname "$f")"
[ -s "$f" ] || curl -sf --retry 3 -o "$f" "https://raw.githubusercontent.com/microsoft/Microsoft-Rocketbox/master/$1"
