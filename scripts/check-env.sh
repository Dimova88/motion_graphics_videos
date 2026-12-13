#!/usr/bin/env bash
# Comprueba que el entorno puede ejecutar las skills obligatorias de .agents/skills/.
# Uso: bash scripts/check-env.sh
set -u

ok()   { printf "  \033[32mOK\033[0m    %s\n" "$1"; }
bad()  { printf "  \033[31mFALTA\033[0m %s\n" "$1"; }
warn() { printf "  \033[33mAVISO\033[0m %s\n" "$1"; }

fallos=0

echo "Node.js (el repo exige 22+)"
if command -v node >/dev/null 2>&1; then
  v=$(node -v); major=${v#v}; major=${major%%.*}
  if [ "$major" -ge 22 ]; then ok "node $v"; else bad "node $v (hace falta 22+)"; fallos=$((fallos+1)); fi
else
  bad "node no está en PATH"; fallos=$((fallos+1))
fi
if command -v npm >/dev/null 2>&1; then ok "npm $(npm -v)"; else bad "npm no está en PATH"; fallos=$((fallos+1)); fi

echo
echo "FFmpeg (render, audio y QA)"
for c in ffmpeg ffprobe; do
  if command -v "$c" >/dev/null 2>&1; then
    ok "$c ($("$c" -version 2>&1 | head -1 | cut -c1-40))"
  elif [ -x "$HOME/.local/bin/$c" ]; then
    bad "$c está en ~/.local/bin pero no en PATH → export PATH=\"\$HOME/.local/bin:\$PATH\""
    fallos=$((fallos+1))
  else
    bad "$c no está en PATH (instala con: bash scripts/install-ffmpeg.sh)"
    fallos=$((fallos+1))
  fi
done

echo
echo "Python (3.10+ para still-to-film y webapp-testing)"
if command -v python3 >/dev/null 2>&1; then
  py=$(python3 -c 'import sys;print("%d.%d"%sys.version_info[:2])')
  if python3 -c 'import sys;sys.exit(0 if sys.version_info>=(3,10) else 1)'; then ok "python $py"; else bad "python $py (hace falta 3.10+)"; fallos=$((fallos+1)); fi
else
  bad "python3 no está en PATH"
fi

echo
echo "Dependencias de Python (opcionales, solo si usas esas skills)"
for m in numpy scipy PIL cv2 playwright; do
  if python3 -c "import $m" >/dev/null 2>&1; then ok "$m"; else warn "$m no importable (pip install)"; fi
done

echo
echo "Navegador para HyperFrames"
if [ -n "${HYPERFRAMES_BROWSER_PATH:-}" ] && [ -x "${HYPERFRAMES_BROWSER_PATH:-}" ]; then
  ok "HYPERFRAMES_BROWSER_PATH=$HYPERFRAMES_BROWSER_PATH"
elif [ -x /tmp/chromium/chromium ]; then
  ok "/tmp/chromium/chromium ($(LD_LIBRARY_PATH=/tmp/al2023/lib /tmp/chromium/chromium --version 2>&1 | head -1))"
  warn "export HYPERFRAMES_BROWSER_PATH=/tmp/chromium/chromium y LD_LIBRARY_PATH=/tmp/al2023/lib"
elif command -v google-chrome >/dev/null 2>&1 || command -v chromium >/dev/null 2>&1; then
  ok "Chrome/Chromium en PATH"
else
  warn "sin Chrome/Chromium: bash scripts/install-chromium.sh"
fi

echo
echo "Skills obligatorias (.agents/skills)"
base="$(cd "$(dirname "$0")/.." && pwd)/.agents/skills"
n=0
for d in "$base"/*/; do
  d=${d%/}
  [ "$(basename "$d")" = "_meta" ] && continue
  if [ -f "$d/SKILL.md" ] && head -1 "$d/SKILL.md" | grep -q '^---' && grep -q '^name:' "$d/SKILL.md"; then
    n=$((n+1))
  else
    bad "skill inválida: $(basename "$d")"; fallos=$((fallos+1))
  fi
done
if [ "$n" -eq 16 ]; then ok "16/16 skills presentes y con frontmatter válido"; else bad "esperadas 16, válidas $n"; fallos=$((fallos+1)); fi

echo
if [ "$fallos" -eq 0 ]; then
  printf "\033[32mEntorno listo.\033[0m\n"
else
  printf "\033[31m%d comprobación(es) fallida(s).\033[0m\n" "$fallos"
  exit 1
fi
