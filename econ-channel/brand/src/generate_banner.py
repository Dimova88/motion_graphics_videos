#!/usr/bin/env python3
"""Genera el SVG del banner de canal «El Precio de Todo» v2 (2026-11-09).

PROBLEMA QUE RESUELVE
---------------------
1) El banner anterior ponía el wordmark en la mitad alta del lienzo, fuera de la
   franja que YouTube recorta (2560x423 en TV/escritorio, 1546x423 en móvil):
   «EL PRECIO» desaparecía y solo se veía el slab «DE TODO».
2) Los SVG usaban `<text font-family="Anton">`, así que el resultado dependía de
   que la fuente estuviera instalada en la máquina que rasteriza. Aquí todo el
   texto se convierte a TRAZADOS: el banner se ve idéntico en cualquier equipo.

DISEÑO
------
Todo el bloque de marca cabe íntegro dentro de la franja segura de 1546x423
centrada en el lienzo de 2560x1440 (y = 508.5 … 931.5). Así no hay recorte
posible ni en móvil, ni en escritorio, ni en TV.

Reglas de marca (BRAND-FINAL.md §4): el símbolo no se recolorea ni se estira,
la grieta cae en diagonal arriba-izq → abajo-der, clearspace ≥ 25 % del Ø.

Uso:  python3 src/generate_banner.py    →  escribe banner.svg
"""
import pathlib

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.misc.transform import Transform

HERE = pathlib.Path(__file__).resolve().parent
BRAND = HERE.parent
FONTS = BRAND / "fonts"

GREEN  = "#10312B"
GREEN2 = "#0B241F"
CREAM  = "#EDE6D3"
YELLOW = "#FFD84D"
CORAL  = "#FF6B57"

# --- lienzo y zona segura ---------------------------------------------------
W, H = 2560, 1440
SAFE_W, SAFE_H = 1546, 423
SAFE_L = (W - SAFE_W) / 2          # 507
SAFE_R = SAFE_L + SAFE_W           # 2053
SAFE_T = (H - SAFE_H) / 2          # 508.5
SAFE_B = SAFE_T + SAFE_H           # 931.5
SAFE_CY = (SAFE_T + SAFE_B) / 2    # 720

PAD = 24                            # aire extra dentro de la franja
CONTENT_T = SAFE_T + PAD
CONTENT_B = SAFE_B - PAD

# --- fuentes ----------------------------------------------------------------
ANTON   = FONTS / "anton-latin-400-normal.ttf"
ARCHIVO = FONTS / "archivo-latin-400-normal.ttf"


class Face:
    """Una fuente lista para producir trazados a un tamaño dado."""

    def __init__(self, path):
        self.font = TTFont(str(path))
        self.upem = self.font["head"].unitsPerEm
        self.cmap = self.font.getBestCmap()
        self.hmtx = self.font["hmtx"]
        self.glyphset = self.font.getGlyphSet()
        self.cap = self.font["OS/2"].sCapHeight

    def text_width(self, text, size, tracking=0.0):
        """Ancho de avance en px (tracking en px entre pares)."""
        w = sum(self.hmtx[self.cmap[ord(c)]][0] for c in text if ord(c) in self.cmap)
        return w / self.upem * size + tracking * (len(text) - 1)

    def path(self, text, size, x, baseline, tracking=0.0):
        """Devuelve (d, ancho) con el texto convertido a un único <path>.

        El trazado se emite en coordenadas de usuario del SVG: y crece hacia
        abajo, así que se aplica scale(s, -s) + translate(x, baseline).
        """
        s = size / self.upem
        parts = []
        pen_x = 0.0
        for ch in text:
            gname = self.cmap.get(ord(ch))
            if gname is None:
                continue
            spen = SVGPathPen(self.glyphset, ntos=lambda v: f"{v:.2f}")
            # escala → voltea el eje y → coloca en (x + pen_x, baseline)
            tpen = TransformPen(spen, Transform(s, 0, 0, -s, x + pen_x * s, baseline))
            self.glyphset[gname].draw(tpen)
            d = spen.getCommands()
            if d:
                parts.append(d)
            pen_x += self.hmtx[gname][0] + tracking / s
        return " ".join(parts)

    def cap_px(self, size):
        return self.cap / self.upem * size


def polyline(points):
    return "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in points)


def crack_coin(cx, cy, r):
    """Moneda de tiza agrietada a radio exterior exacto r (trazos, sin fuentes
    vivas salvo el €, que también va a trazado)."""
    k = r / 300.0
    g = [f'<g transform="translate({cx:.1f},{cy:.1f}) scale({k:.5f})">']
    g.append(f'<circle r="300" fill="none" stroke="{CREAM}" stroke-width="4" opacity="0.14"/>')
    g.append(f'<circle r="284" fill="none" stroke="{CREAM}" stroke-width="24"/>')
    g.append(f'<circle r="244" fill="none" stroke="{CREAM}" stroke-width="7" '
             f'stroke-dasharray="3 27" opacity="0.85"/>')
    g.append(f'<circle r="206" fill="none" stroke="{CREAM}" stroke-width="10"/>')
    # grieta desplazada a la derecha del € para no tapar el símbolo
    crack = [(150, -320), (196, -206), (170, -116), (214, -6), (188, 96), (226, 208), (196, 336)]
    g.append(f'<path d="{polyline(crack)}" fill="none" stroke="{GREEN}" stroke-width="44" '
             f'stroke-linejoin="round" stroke-linecap="round"/>')
    g.append(f'<path d="{polyline(crack)}" fill="none" stroke="{CORAL}" stroke-width="7" '
             f'stroke-dasharray="20 16" stroke-linejoin="round" opacity="0.95"/>')
    for x1, y1, x2, y2 in [(150, -86, 122, -132), (214, 20, 252, 6), (188, 164, 160, 214)]:
        g.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{CREAM}" '
                 f'stroke-width="7" stroke-linecap="round" opacity="0.8"/>')
    # € en trazado, encima de la grieta
    euro = ANTON_FACE.path("€", 284, -74.5, 102)
    g.append(f'<path d="{euro}" fill="{YELLOW}" transform="rotate(-4)"/>')
    g.append("</g>")
    return "\n".join(g)


ANTON_FACE = Face(ANTON)
ARCHIVO_FACE = Face(ARCHIVO)


def layout():
    """Coloca el bloque de marca centrado en la franja segura."""
    COIN_R = 128.0

    E1_SIZE = 150
    E1_TRACK = 3
    E1_W = ANTON_FACE.text_width("EL PRECIO", E1_SIZE, E1_TRACK)
    E1_CAP = ANTON_FACE.cap_px(E1_SIZE)

    D2_SIZE = 150
    D2_TRACK = 3
    D2_W = ANTON_FACE.text_width("DE TODO", D2_SIZE, D2_TRACK)
    D2_CAP = ANTON_FACE.cap_px(D2_SIZE)

    SLAB_PAD_X = 46
    SLAB_W = D2_W + 2 * SLAB_PAD_X
    SLAB_H = 134

    TAG = "TODO TIENE UN PRECIO — Y UNA HISTORIA."
    TAG_SIZE, TAG_TRACK = 26, 5.2
    TAG_W = ARCHIVO_FACE.text_width(TAG, TAG_SIZE, TAG_TRACK)
    TAG_CAP = ARCHIVO_FACE.cap_px(TAG_SIZE)

    GAP1 = 34
    GAP2 = 44
    block_h = E1_CAP + GAP1 + SLAB_H + GAP2 + TAG_CAP
    top = SAFE_CY - block_h / 2

    e1_base = top + E1_CAP
    slab_y = e1_base + GAP1
    d2_base = slab_y + SLAB_H / 2 + D2_CAP / 2
    tag_base = slab_y + SLAB_H + GAP2

    CLEAR = 0.25 * 2 * COIN_R
    text_w = max(E1_W, SLAB_W, TAG_W)
    total_w = 2 * COIN_R + CLEAR + 40 + text_w
    # Centrado en el LIENZO, no en la franja: YouTube recorta a 2560x423 en TV
    # (franja centrada en el lienzo) y a 1546x423 en móvil (también centrada).
    # Centrando en el lienzo, la marca queda en el centro en ambos casos.
    left = (W - total_w) / 2

    return dict(
        COIN_R=COIN_R, COIN_X=left + COIN_R, COIN_Y=SAFE_CY,
        TEXT_X=left + 2 * COIN_R + CLEAR + 40,
        E1_SIZE=E1_SIZE, E1_TRACK=E1_TRACK, E1_W=E1_W, E1_CAP=E1_CAP, E1_BASE=e1_base,
        D2_SIZE=D2_SIZE, D2_TRACK=D2_TRACK, D2_W=D2_W, D2_CAP=D2_CAP,
        SLAB_X_SOON=None, SLAB_PAD_X=SLAB_PAD_X, SLAB_W=SLAB_W, SLAB_H=SLAB_H,
        SLAB_Y=slab_y, D2_BASE=d2_base,
        TAG=TAG, TAG_SIZE=TAG_SIZE, TAG_TRACK=TAG_TRACK, TAG_W=TAG_W, TAG_BASE=tag_base,
        BLOCK_H=block_h, TOTAL_W=total_w, LEFT=left,
    )


def build():
    L = layout()
    COIN_X, COIN_Y, COIN_R, TEXT_X = L["COIN_X"], L["COIN_Y"], L["COIN_R"], L["TEXT_X"]

    assert COIN_X - COIN_R >= SAFE_L, "moneda fuera por la izquierda"
    assert TEXT_X + max(L["E1_W"], L["SLAB_W"], L["TAG_W"]) <= SAFE_R, "texto fuera por la derecha"
    assert L["E1_BASE"] - L["E1_CAP"] >= CONTENT_T, "wordmark fuera por arriba"
    assert L["TAG_BASE"] <= CONTENT_B, "claim fuera por abajo"
    assert COIN_Y - COIN_R >= SAFE_T and COIN_Y + COIN_R <= SAFE_B, "moneda fuera arriba/abajo"

    e1 = ANTON_FACE.path("EL PRECIO", L["E1_SIZE"], TEXT_X, L["E1_BASE"], L["E1_TRACK"])
    d2 = ANTON_FACE.path("DE TODO", L["D2_SIZE"], TEXT_X + L["SLAB_PAD_X"], L["D2_BASE"],
                         L["D2_TRACK"])
    tag = ARCHIVO_FACE.path(L["TAG"], L["TAG_SIZE"], TEXT_X, L["TAG_BASE"], L["TAG_TRACK"])

    ledger = []
    y = 160
    while y < H:
        ledger.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{CREAM}" '
                      f'stroke-width="2" opacity="0.05"/>')
        y += 160

    body = f'''
<defs>
  <radialGradient id="board" cx="50%" cy="48%" r="70%">
    <stop offset="0%" stop-color="{GREEN}"/>
    <stop offset="100%" stop-color="{GREEN2}"/>
  </radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#board)"/>
{chr(10).join(ledger)}
{crack_coin(COIN_X, COIN_Y, COIN_R)}
<path d="{e1}" fill="{CREAM}"/>
<g transform="rotate(-1.1 {TEXT_X + L['SLAB_W'] / 2:.1f} {L['SLAB_Y'] + L['SLAB_H'] / 2:.1f})">
  <rect x="{TEXT_X:.1f}" y="{L['SLAB_Y']:.1f}" width="{L['SLAB_W']:.1f}"
        height="{L['SLAB_H']}" rx="8" fill="{YELLOW}"/>
  <path d="{d2}" fill="{GREEN}"/>
</g>
<path d="{tag}" fill="{CREAM}" fill-opacity="0.82"/>
'''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}">\n{body}</svg>\n')


if __name__ == "__main__":
    out = BRAND / "banner.svg"
    out.write_text(build(), encoding="utf-8")
    L = layout()
    print(f"escrito {out.name}  ({out.stat().st_size / 1024:.1f} KB)")
    print(f"franja segura  x {SAFE_L:.0f}…{SAFE_R:.0f}   y {SAFE_T:.0f}…{SAFE_B:.0f}")
    print(f"bloque marca   {L['TOTAL_W']:.0f} × {L['BLOCK_H']:.0f} px   "
          f"x {L['LEFT']:.0f}…{L['LEFT'] + L['TOTAL_W']:.0f}")
    print(f"  EL PRECIO {L['E1_W']:.0f} px · slab {L['SLAB_W']:.0f} px · claim {L['TAG_W']:.0f} px")
