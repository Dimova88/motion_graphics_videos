#!/usr/bin/env python3
"""Comprueba que el banner cabe en las tres zonas seguras de YouTube.

YouTube recorta la cabecera de canal a una franja horizontal centrada. El
tamaño de esa franja cambia según el dispositivo, y la única que garantiza que
la marca se vea SIEMPRE es la de 1546x423 («visible en todos los dispositivos»).

Este script rasteriza banner.svg, localiza los píxeles con contenido y verifica
que caen dentro de las franjas. Falla con código 1 si algo se sale.

Uso:  python3 src/check_banner.py
"""
import os
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
BRAND = HERE.parent

W, H = 2560, 1440
# franja «visible en todos los dispositivos» (la más restrictiva)
SAFE_W, SAFE_H = 1546, 423
SAFE_L = (W - SAFE_W) / 2
SAFE_R = SAFE_L + SAFE_W
SAFE_T = (H - SAFE_H) / 2
SAFE_B = SAFE_T + SAFE_H
CENTER = W / 2


def main() -> int:
    svg = BRAND / "banner.svg"
    if not svg.exists():
        print(f"✗ no existe {svg}")
        return 1

    # 1) el SVG no debe contener <text> vivos: el banner tiene que verse igual
    #    en cualquier máquina, sin depender de fuentes instaladas
    src = svg.read_text(encoding="utf-8")
    n_text = src.count("<text")
    print(f"  elementos <text> en el SVG: {n_text} (debe ser 0)")
    if n_text:
        print("  ✗ quedan textos sin vectorizar: conviértelos a trazados")
        return 1

    # 2) rasterizar y medir el contenido real
    png = BRAND / "banner-2560x1440.png"
    render = HERE.parent.parent / "brand" / "src" / "render_png.js"
    if render.exists():
        env = dict(os.environ)
        # Chromium (sparticuz/AL2023) necesita sus libs NSS/GL en el path
        env.setdefault("LD_LIBRARY_PATH", "/tmp/al2023/lib:/tmp")
        subprocess.run(["node", str(render), str(svg), str(png)], check=True, env=env)
    if not png.exists():
        print(f"✗ no hay PNG para medir: {png}")
        return 1

    import numpy as np
    from PIL import Image

    a = np.array(Image.open(png).convert("RGB")).astype(int)
    if a.shape[:2] != (H, W):
        print(f"✗ el PNG mide {a.shape[1]}x{a.shape[0]}, se esperaba {W}x{H}")
        return 1
    lum = 0.2126 * a[:, :, 0] + 0.7152 * a[:, :, 1] + 0.0722 * a[:, :, 2]
    mask = lum > 90          # el fondo es ~20; la cuadrícula tenue ~28
    ys, xs = np.where(mask)
    if not len(xs):
        print("✗ el banner está vacío")
        return 1

    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    cx = (x0 + x1) / 2

    print(f"  contenido     x {x0}…{x1}   y {y0}…{y1}")
    print(f"  franja segura x {SAFE_L:.0f}…{SAFE_R:.0f}   y {SAFE_T:.0f}…{SAFE_B:.0f}")
    print(f"  centro del contenido x={cx:.0f}  ·  centro del lienzo x={CENTER:.0f} "
          f"(desvío {abs(cx - CENTER):.0f} px)")

    ok = True
    if x0 < SAFE_L or x1 > SAFE_R:
        print("  ✗ se sale por los lados de la franja")
        ok = False
    if y0 < SAFE_T or y1 > SAFE_B:
        print("  ✗ se sale por arriba/abajo de la franja")
        ok = False
    if abs(cx - CENTER) > 20:
        print(f"  ✗ descentrado {abs(cx - CENTER):.0f} px (máx. 20)")
        ok = False
    # el avatar del canal ocupa ~x 44…220 en la esquina inferior izquierda
    if x0 < 240:
        print("  ✗ el contenido invade la zona del avatar del canal")
        ok = False

    print()
    if ok:
        print("✓ BANNER OK — cabe en móvil (1546×423), escritorio y TV (2560×423)")
        print(f"  márgenes: izq {x0 - SAFE_L:.0f} · der {SAFE_R - x1:.0f} · "
              f"sup {y0 - SAFE_T:.0f} · inf {SAFE_B - y1:.0f}")
        return 0
    print("✗ BANNER NO VÁLIDO")
    return 1


if __name__ == "__main__":
    sys.exit(main())
