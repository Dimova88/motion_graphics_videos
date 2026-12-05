#!/usr/bin/env bash
# EP01 v7 — build the two deliverables from one master render:
#   el-precio-de-todo-ep01.mp4       with burned-in subtitles
#   el-precio-de-todo-ep01-sin-subs.mp4   clean master, no captions (for dubbing / other platforms)
set -euo pipefail

ROOT=/home/user/motion_graphics_videos/econ-channel/ep01
FF=/usr/local/lib/python3.11/dist-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2
MASTER="${1:?usage: deliver.sh <master.mp4>}"
ASS="$ROOT/renders/el-precio-de-todo-ep01.ass"
FONTS=/tmp/fonts-ep01

cd "$ROOT/renders"

echo "→ con subtítulos"
"$FF" -y -i "$MASTER" \
  -vf "subtitles='$ASS':fontsdir='$FONTS'" \
  -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -movflags +faststart \
  -c:a copy el-precio-de-todo-ep01.mp4 -loglevel error

echo "→ sin subtítulos (remux, audio intacto)"
"$FF" -y -i "$MASTER" \
  -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -movflags +faststart \
  -c:a copy el-precio-de-todo-ep01-sin-subs.mp4 -loglevel error

echo
for f in el-precio-de-todo-ep01.mp4 el-precio-de-todo-ep01-sin-subs.mp4; do
  printf '%-42s ' "$f"
  "$FF" -i "$f" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+I:|^\s+Peak:" | tr -d '\n'
  echo
  "$FF" -i "$f" 2>&1 | grep "Duration" | sed 's/^ *//'
done
