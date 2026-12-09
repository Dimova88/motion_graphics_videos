#!/usr/bin/env python3
"""Miniatura EP02 — «EL IMPUESTO QUE YA PAGASTE» (1280×720).

Misma gramática que la variante A del EP01, que el dueño aprobó:
  · frase en Anton, enorme, en el tercio superior
  · etiqueta de precio coral colgando de la frase con ojal e hilo
  · un solo elemento de apoyo debajo

Diferencia de contenido: en el EP01 el protagonista era un número (la
inflación); aquí lo es una IDEA (un impuesto que sigues pagando aunque ya no
exista). Así que la frase manda y la etiqueta dice lo que el espectador
reconoce de inmediato: «SIGUE EN TU FACTURA».

Texto a trazados con fontTools: no depende de fuentes instaladas.
"""
import pathlib

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

HERE = pathlib.Path(__file__).resolve().parent
BRAND = HERE.parent
FONTS = BRAND / "fonts"

GREEN, GREEN2 = "#10312B", "#0B241F"
CREAM, YELLOW, CORAL = "#EDE6D3", "#FFD84D", "#FF6B57"
W, H = 1280, 720

ANTON = FONTS / "anton-latin-400-normal.ttf"
ARCHIVO = FONTS / "archivo-latin-700-normal.ttf"


class Face:
    def __init__(self, path):
        self.font = TTFont(str(path))
        self.upem = self.font["head"].unitsPerEm
        self.cmap = self.font.getBestCmap()
        self.hmtx = self.font["hmtx"]
        self.glyphset = self.font.getGlyphSet()
        self.cap = self.font["OS/2"].sCapHeight / self.upem

    def width(self, text, size, tracking=0):
        w = 0.0
        for ch in text:
            g = self.cmap.get(ord(ch))
            if g:
                w += self.hmtx[g][0] / self.upem * size
        return w + tracking * max(0, len(text) - 1)

    def path(self, text, size, x, y, tracking=0, fill="#EDE6D3"):
        out = []
        pen_x = x
        for ch in text:
            g = self.cmap.get(ord(ch))
            if not g:
                pen_x += size * 0.3
                continue
            spen = SVGPathPen(self.glyphset)
            # fuente en coordenadas y-arriba; SVG y-abajo
            self.glyphset[g].draw(spen)
            d = spen.getCommands()
            if d:
                out.append(f'<path transform="translate({pen_x:.2f} {y:.2f}) '
                           f'scale({size/self.upem:.6f} -{size/self.upem:.6f})" d="{d}" fill="{fill}"/>')
            pen_x += self.hmtx[g][0] / self.upem * size + tracking
        return "".join(out)

    def cap_px(self, size):
        return self.cap * size


AN = Face(ANTON)
AR = Face(ARCHIVO)


def bg():
    return (
        f'<rect width="{W}" height="{H}" fill="url(#board)"/>'
        + "".join(
            f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{CREAM}" stroke-width="1" opacity="0.045"/>'
            for y in range(96, H, 96)
        )
    )


def stamp_icon(size=150):
    """El sello de goma: la aduana cobrando. Dibujado a tiza."""
    s = size / 200
    return (
        f'<g transform="translate(0,0) scale({s})" stroke="{CREAM}" stroke-width="7" '
        f'fill="none" stroke-linecap="round" stroke-linejoin="round">'
        f'<path d="M52 96 h96 v58 a10 10 0 0 1 -10 10 h-76 a10 10 0 0 1 -10 -10 z"/>'
        f'<path d="M100 28 v46"/>'
        f'<path d="M76 52 c 0 -16 12 -24 24 -24 s 24 8 24 24"/>'
        f'<path d="M64 130 h72"/>'
        f'<path d="M64 148 h44"/>'
        f'</g>'
        f'<g stroke="{YELLOW}" stroke-width="7" fill="none" stroke-linecap="round">'
        f'<path d="M148 36 l16 16 M164 36 l-16 16"/>'
        f'</g>'
    )


def build():
    # ---- frase: dos líneas enormes -------------------------------------
    L1, L2 = "EL IMPUESTO", "QUE YA PAGASTE"
    S1, S2 = 168, 168
    TR = 2
    w1, w2 = AN.width(L1, S1, TR), AN.width(L2, S2, TR)
    block = max(w1, w2)
    xt = (W - block) / 2

    cap = AN.cap_px(S1)
    b1 = 78 + cap
    b2 = b1 + cap + 6

    d1 = AN.path(L1, S1, xt + (block - w1) / 2, b1, TR, fill=CREAM)
    d2 = AN.path(L2, S2, xt + (block - w2) / 2, b2, TR, fill=YELLOW)

    # ---- etiqueta colgante ---------------------------------------------
    TAG = "SIGUE EN TU FACTURA"
    TS, TTR = 44, 2
    tw_txt = AN.width(TAG, TS, TTR)
    tcap = AN.cap_px(TS)
    PAD_X, PAD_Y, OFF = 30, 20, 54
    tw = tw_txt + PAD_X + OFF
    th = tcap + 2 * PAD_Y

    tag_x = min(xt + block - tw * 0.62, W - tw - 24)
    tag_y = b2 + 34
    ANGLE = -4.5

    hole_x = tag_x + 28
    hole_y = tag_y + th / 2
    hinge_x, hinge_y = hole_x, tag_y

    thread = (f"M {hinge_x:.1f},{hinge_y:.1f} "
              f"L {hinge_x + 9:.1f},{hinge_y - 44:.1f} "
              f"L {hinge_x - 7:.1f},{hinge_y - 86:.1f} "
              f"L {hinge_x + 2:.1f},{hinge_y - 124:.1f}")

    cx, cy = tag_x + tw / 2, tag_y + th / 2
    tag = (
        f'<g transform="rotate({ANGLE} {cx:.1f} {cy:.1f})">'
        f'<rect x="{tag_x:.1f}" y="{tag_y:.1f}" width="{tw:.1f}" height="{th:.1f}" rx="10" fill="{CORAL}"/>'
        f'<circle cx="{hole_x:.1f}" cy="{hole_y:.1f}" r="10" fill="{CORAL}" stroke="{GREEN2}" stroke-width="6"/>'
        f'<g color="{GREEN2}" style="color:{GREEN2}">{AN.path(TAG, TS, tag_x + OFF, tag_y + PAD_Y + tcap, TTR, fill=GREEN2)}</g>'
        f'</g>'
    )
    # el texto de la etiqueta va en verde oscuro para contraste sobre coral


    # ---- apoyo: el sello, abajo a la izquierda --------------------------
    stamp = f'<g transform="translate(96,500)">{stamp_icon(150)}</g>'

    # ---- microcopy: una sola línea, abajo ---------------------------------
    SUB = "UN ARANCEL ILEGAL SE SIGUE PAGANDO EN CAJA"
    ss = 30
    sw = AR.width(SUB, ss, 3)

    body = "".join([
        f'<g color="{CREAM}" style="color:{CREAM}">{d1}</g>',
        f'<g color="{YELLOW}" style="color:{YELLOW}">{d2}</g>',
        f'<path d="{thread}" fill="none" stroke="{CREAM}" stroke-width="5" '
        f'stroke-linecap="round" stroke-linejoin="round" opacity="0.7"/>',
        tag,
        stamp,
        f'{AR.path(SUB, ss, (W - sw) / 2, 672, 3, fill=CREAM).replace(chr(34)+chr(62), chr(34)+chr(32)+chr(111)+chr(112)+chr(97)+chr(99)+chr(105)+chr(116)+chr(121)+chr(61)+chr(34)+chr(48)+chr(46)+chr(54)+chr(34)+chr(62))}',
    ])


    defs = f'''<defs>
  <radialGradient id="board" cx="50%" cy="44%" r="72%">
    <stop offset="0%" stop-color="#17392F"/>
    <stop offset="55%" stop-color="{GREEN}"/>
    <stop offset="100%" stop-color="{GREEN2}"/>
  </radialGradient>
</defs>'''

    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}">{defs}{bg()}{body}</svg>')


if __name__ == "__main__":
    out = BRAND / "thumbnail-ep02.svg"
    out.write_text(build(), encoding="utf-8")
    print("escrito", out.name, f"{out.stat().st_size/1024:.1f} KB")
