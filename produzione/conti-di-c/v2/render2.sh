#!/bin/bash
# Render dei Conti di C v2 (cartone). Uso: bash render2.sh R1 R2 ...   Regole del PC: un render alla volta, priorità bassa, 6 core.
cd "$(dirname "$0")/../../remotion-c" || exit 1
OUT=../conti-di-c/v2/finale
mkdir -p "$OUT"
abbassa() { sleep 8; powershell -NoProfile -Command "Get-Process node, chrome-headless-shell, ffmpeg -EA SilentlyContinue | % { try { \$_.PriorityClass='BelowNormal'; \$_.ProcessorAffinity=63 } catch {} }" >/dev/null 2>&1; }
for ID in "$@"; do
  echo "== $ID"
  abbassa &
  if [[ "$ID" == Y* ]]; then   # video lungo YouTube 16:9
    ./node_modules/.bin/remotion render src/index.ts "CC2W-$ID" "$OUT/$ID.mp4" --public-dir=public-cc2 --concurrency=1 --crf=20 --log=error || echo "ERRORE $ID"
    ./node_modules/.bin/remotion still src/index.ts "CC2THUMB-$ID" "$OUT/$ID-miniatura.jpg" --public-dir=public-cc2 --log=error
    ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT/$ID.mp4"; continue
  fi
  ./node_modules/.bin/remotion render src/index.ts "CC2-$ID" "$OUT/$ID.mp4" --public-dir=public-cc2 --concurrency=1 --crf=20 --log=error || { echo "ERRORE $ID"; continue; }
  ./node_modules/.bin/remotion still src/index.ts "CC2COVER-$ID" "$OUT/$ID-copertina.jpg" --public-dir=public-cc2 --log=error
  python -c "from PIL import Image; Image.open('$OUT/$ID-copertina.jpg').crop((0,285,1080,1635)).save('$OUT/$ID-copertina-griglia.jpg')"
  bash ../script/tt_copertina.sh "$OUT/$ID.mp4" "$OUT/$ID-copertina.jpg" "$OUT/$ID-ttc.mp4"
  ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT/$ID.mp4"
done
