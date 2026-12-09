#!/usr/bin/env bash
# EP02 — entrega dual desde un master sin subtítulos:
#   el-impuesto-que-ya-pagaste.mp4             (subtítulos quemados)
#   el-impuesto-que-ya-pagaste-sin-subs.mp4    (master limpio)
#
# Uso: ./deliver.sh <master.mp4>
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
FF="${FF:-/home/user/.local/bin/ffmpeg}"
MASTER_IN="${1:?uso: deliver.sh <master.mp4>}"
MASTER="$(cd "$(dirname "$MASTER_IN")" && pwd)/$(basename "$MASTER_IN")"
ASS="$ROOT/renders/ep02.ass"
OUTDIR="$ROOT/renders"

if [ ! -f "$ASS" ]; then
  echo "falta $ASS — ejecuta antes: python3 build.py"; exit 1
fi

cd "$OUTDIR"

echo "→ con subtítulos quemados"
"$FF" -y -i "$MASTER" \
  -vf "ass='$ASS'" \
  -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -movflags +faststart \
  -c:a copy el-impuesto-que-ya-pagaste.mp4 -loglevel error

echo "→ sin subtítulos (remux)"
"$FF" -y -i "$MASTER" \
  -c:v copy -movflags +faststart \
  el-impuesto-que-ya-pagaste-sin-subs.mp4 -loglevel error

echo
for f in el-impuesto-que-ya-pagaste.mp4 el-impuesto-que-ya-pagaste-sin-subs.mp4; do
  [ -f "$f" ] || continue
  printf '%-46s %s\n' "$f" "$(du -h "$f" | cut -f1)"
  "$FF" -hide_banner -i "$f" 2>&1 | grep -E "Duration|Stream #0:(0|1)" | sed 's/^ *//' | head -3
  "$FF" -hide_banner -i "$f" -af ebur128=peak=true -f null - 2>&1 \
    | grep -E "^\s+I:|^\s+Peak:" | tr -d '\n'; echo
done
