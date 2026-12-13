#!/usr/bin/env bash
# Genera la copia de ENTREGA de un vídeo y verifica que se puede reproducir
# en cualquier reproductor (Windows Media Player, QuickTime, móvil, TV).
#
# Existe por un fallo real: un máster en H.264 High 4:4:4 Predictive
# (--chroma-subsampling=444) se ve perfecto en VLC y NO abre en Windows
# Media Player (error 0x8004005, "unsupported encoding settings").
#
# Uso:
#   bash scripts/make-delivery.sh <entrada.mp4> [salida.mp4]
set -euo pipefail

IN="${1:?uso: make-delivery.sh <entrada.mp4> [salida.mp4]}"
OUT="${2:-${IN%.mp4}-entrega.mp4}"

command -v ffmpeg >/dev/null || { echo "Falta ffmpeg (bash scripts/install-ffmpeg.sh)"; exit 1; }

echo "== Entrada =="
ffprobe -v error -select_streams v:0 \
  -show_entries stream=profile,pix_fmt,level,width,height -of default=nw=1 "$IN"

echo
echo "== Convirtiendo a perfil universal (H.264 High · yuv420p · L4.0) =="
ffmpeg -hide_banner -loglevel warning -y -i "$IN" \
  -c:v libx264 -profile:v high -level:v 4.0 -pix_fmt yuv420p \
  -crf 16 -preset slow -tune animation \
  -x264-params "aq-mode=3:deblock=-1,-1" \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:a aac -b:a 192k -ar 48000 \
  -movflags +faststart \
  "$OUT"

echo
echo "== Verificación =="
prof=$(ffprobe -v error -select_streams v:0 -show_entries stream=profile -of csv=p=0 "$OUT")
pix=$(ffprobe -v error -select_streams v:0 -show_entries stream=pix_fmt -of csv=p=0 "$OUT")
aud=$(ffprobe -v error -select_streams a:0 -show_entries stream=codec_name -of csv=p=0 "$OUT")
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")

fail=0
[ "$prof" = "High" ] || { echo "  ✗ perfil '$prof' (se esperaba High)"; fail=1; }
[ "$pix" = "yuv420p" ] || { echo "  ✗ pix_fmt '$pix' (se esperaba yuv420p)"; fail=1; }
[ "$aud" = "aac" ] || { echo "  ✗ audio '$aud' (se esperaba aac)"; fail=1; }
[ "$fail" -eq 0 ] && echo "  ✓ H.264 $prof · $pix · audio $aud · ${dur}s"

if command -v ffmpeg >/dev/null; then
  echo -n "  PSNR frente al máster: "
  ffmpeg -hide_banner -i "$IN" -i "$OUT" -lavfi "[0:v][1:v]psnr" -f null - 2>&1 \
    | grep -o "average:[0-9.]*" | head -1 || echo "no medible"
fi

ls -lh "$OUT" | awk '{print "  Tamaño:", $5}'
echo
echo "Listo: $OUT"
