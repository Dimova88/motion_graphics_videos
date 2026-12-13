#!/usr/bin/env bash
# Instala ffmpeg + ffprobe en /home/user/.local/bin sin necesitar root.
# Reproduce lo que se hizo el 2026-11-09, cuando el entorno venía sin FFmpeg.
# Uso: bash scripts/install-ffmpeg.sh
set -euo pipefail

BIN="${HOME}/.local/bin"
mkdir -p "$BIN"

echo "== ffmpeg =="
# PyPI entrega un build estático completo (imagen oficial, sin root).
if python3 -c "import imageio_ffmpeg" >/dev/null 2>&1; then
  FF=$(python3 -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())")
else
  pip install --quiet --break-system-packages imageio-ffmpeg
  FF=$(python3 -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())")
fi
cp -f "$FF" "$BIN/ffmpeg"
chmod +x "$BIN/ffmpeg"
echo "  $BIN/ffmpeg  ($("$BIN/ffmpeg" -version 2>&1 | head -1))"

echo "== ffprobe =="
if [ -x "$BIN/ffprobe" ]; then
  echo "  ya presente"
else
  # ffprobe no viene en el wheel: se toma del paquete npm estático de johnvansickle.
  TMP=$(mktemp -d)
  ( cd "$TMP" && npm init -y >/dev/null 2>&1 && npm install --silent @ffprobe-installer/linux-x64 )
  cp -f "$TMP/node_modules/@ffprobe-installer/linux-x64/ffprobe" "$BIN/ffprobe"
  chmod +x "$BIN/ffprobe"
  rm -rf "$TMP"
  echo "  $BIN/ffprobe ($("$BIN/ffprobe" -version 2>&1 | head -1))"
fi

echo
echo "Añade $BIN al PATH si no lo está:"
echo '  export PATH="$HOME/.local/bin:$PATH"'
echo
echo "Comprobación:"
PATH="$BIN:$PATH" bash "$(dirname "$0")/check-env.sh" || true
