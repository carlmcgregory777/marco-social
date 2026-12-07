#!/bin/bash
# Copia «web» sotto i 10 MB per caricare da Chrome (il caricamento dell'estensione accetta max 10 MB).
# Uso: bash web.sh N7 N3 ...   → finale/web/ID-web.mp4 (720x1280, 2 passate, ~9,3 MB)
cd "$(dirname "$0")/finale" || exit 1
mkdir -p web; cd web
for ID in "$@"; do
  D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 ../$ID.mp4)
  VB=$(python -c "print(min(2500, int((9.3*8*1024*1024/$D - 96000)/1000)))")
  nice ffmpeg -loglevel error -y -i ../$ID.mp4 -vf scale=720:1280:flags=lanczos -c:v libx264 -preset slow -b:v ${VB}k -pass 1 -passlogfile p$ID -an -f null NUL
  nice ffmpeg -loglevel error -y -i ../$ID.mp4 -vf scale=720:1280:flags=lanczos -c:v libx264 -preset slow -b:v ${VB}k -pass 2 -passlogfile p$ID -c:a aac -b:a 96k -movflags +faststart $ID-web.mp4
  ls -la $ID-web.mp4
done
