#!/bin/bash
# split.sh <sheet.jpg> [rows per piece=4] [tile h=270]: cut a tall sheet into pieces to look at
f=$1; r=${2:-4}; th=${3:-270}; H=$(ffprobe -v error -show_entries stream=height -of csv=p=0 "$f"); n=$(( (H + r*th - 1) / (r*th) ))
for k in $(seq 0 $((n-1))); do hh=$(( H - k*r*th < r*th ? H - k*r*th : r*th )); ffmpeg -y -loglevel error -i "$f" -vf "crop=iw:$hh:0:$((k*r*th))" -q:v 3 "${f%.jpg}_$k.jpg"; done; echo $n pieces
