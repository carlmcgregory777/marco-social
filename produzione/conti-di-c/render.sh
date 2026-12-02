#!/bin/bash
# Render finale dei Conti di C. Uso: bash render.sh K1 K2 ...   (oppure: bash render.sh tutti)
# Regole del PC di Marco: un render alla volta, concurrency 1, priorità bassa, 6 core su 8, cache video 256 MB.
cd "$(dirname "$0")/../remotion-c" || exit 1
OUT=../conti-di-c/finale
mkdir -p "$OUT"
IDS="$*"
[ "$IDS" = "tutti" ] && IDS="K1 K2 K3 K4 K5 K6 K7 K8 K9 K10"
abbassa() {
  sleep 8
  powershell -NoProfile -Command "Get-Process node, chrome-headless-shell, ffmpeg -EA SilentlyContinue | % { try { \$_.PriorityClass='BelowNormal'; \$_.ProcessorAffinity=63 } catch {} }" >/dev/null 2>&1
}
for ID in $IDS; do
  echo "== $ID"
  abbassa &
  npx remotion render src/index.ts "CONTIC-$ID" "$OUT/$ID.mp4" --public-dir=public-contic --concurrency=1 \
    --offthreadvideo-cache-size-in-bytes=268435456 --crf=20 --log=error || { echo "ERRORE render $ID"; continue; }
  npx remotion still src/index.ts "CONTICCOVER-$ID" "$OUT/$ID-copertina.jpg" --public-dir=public-contic --log=error
  python -c "
from PIL import Image
im=Image.open('$OUT/$ID-copertina.jpg'); im.crop((0,285,1080,1635)).save('$OUT/$ID-copertina-griglia.jpg')"
  bash ../script/tt_copertina.sh "$OUT/$ID.mp4" "$OUT/$ID-copertina.jpg" "$OUT/$ID-ttc.mp4"
  ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT/$ID.mp4"
done
