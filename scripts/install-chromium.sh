#!/usr/bin/env bash
# Instala un Chromium headless en /tmp/chromium sin necesitar root ni acceso
# a storage.googleapis.com (bloqueado en este sandbox).
#
# Fuente: paquete npm @sparticuz/chromium, que trae Chrome 158 (la misma rama
# que pide hyperframes) comprimido con brotli junto a sus libs.
# Uso: bash scripts/install-chromium.sh
set -euo pipefail

DEST="${CHROMIUM_DEST:-/tmp/chromium}"
LIBS="/tmp/al2023"

if [ -x "$DEST/chromium" ]; then
  echo "Chromium ya presente: $($DEST/chromium --version 2>/dev/null)"
  exit 0
fi

echo "== Descargando @sparticuz/chromium =="
TMP=$(mktemp -d)
( cd "$TMP" && npm init -y >/dev/null 2>&1 && npm install --silent @sparticuz/chromium )

echo "== Descomprimiendo (brotli) =="
python3 - "$TMP" "$DEST" "$LIBS" <<'PY'
import brotli, pathlib, tarfile, io, os, sys
tmp, dest, libs = map(pathlib.Path, sys.argv[1:4])
src = tmp / "node_modules/@sparticuz/chromium/bin"
dest.mkdir(parents=True, exist_ok=True)
libs.mkdir(parents=True, exist_ok=True)

raw = brotli.decompress((src / "chromium.br").read_bytes())
(dest / "chromium").write_bytes(raw)
os.chmod(dest / "chromium", 0o755)
print("  chromium:", round(len(raw) / 1048576, 1), "MB")

for name, out in [("al2023.tar.br", libs), ("swiftshader.tar.br", dest / "swiftshader")]:
    data = brotli.decompress((src / name).read_bytes())
    out.mkdir(parents=True, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(data)) as t:
        t.extractall(out)
    print(" ", name, "→", out)
PY
rm -rf "$TMP"

echo
echo "Versión: $(LD_LIBRARY_PATH=$LIBS/lib $DEST/chromium --version 2>&1 | head -1)"
echo
echo "Para renderizar:"
echo "  export HYPERFRAMES_BROWSER_PATH=$DEST/chromium"
echo "  export LD_LIBRARY_PATH=$LIBS/lib"
