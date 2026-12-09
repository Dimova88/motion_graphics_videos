#!/usr/bin/env python3
"""Dos variantes de miniatura para EP01 (1280x720), con ilustración de tiza.

CAMBIO DE CRITERIO RESPECTO A LA v1 (petición del dueño, 2026-11-09):
  · fuera el kicker coral de la esquina superior izquierda
  · fuera el pie con las fuentes (ZONA EURO · IPC · EUROSTAT)
  · dentro una ilustración a línea de tiza, en el lenguaje visual del vídeo

Cada variante responde a una pregunta distinta del espectador:

  A · «¿cuánto?»   → el número manda. Tres objetos cotidianos (café, gasolina,
                     casa) dicen de qué va sin escribir una palabra más.
  B · «¿qué me pasa?» → la metáfora manda. La moneda partida por la grieta es
                     el símbolo de la marca; el título ya está en el texto del
                     vídeo, así que la miniatura puede ser imagen pura.

Todo el texto va a TRAZADOS (fontTools): no depende de fuentes instaladas.
Las ilustraciones se dibujan aquí con el mismo lenguaje de línea que
`ep01/illustrations.py` (tiza, stroke 7, remates redondos, amarillo y coral).
"""
import math
import pathlib

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.misc.transform import Transform

HERE = pathlib.Path(__file__).resolve().parent
BRAND = HERE.parent
FONTS = BRAND / "fonts"

GREEN, GREEN2 = "#10312B", "#0B241F"
CREAM, YELLOW, CORAL, COOL = "#EDE6D3", "#FFD84D", "#FF6B57", "#7BD0FF"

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
        self.cap = self.font["OS/2"].sCapHeight

    def text_width(self, text, size, tracking=0.0):
        w = sum(self.hmtx[self.cmap[ord(c)]][0] for c in text if ord(c) in self.cmap)
        return w / self.upem * size + tracking * (max(len(text) - 1, 0))

    def path(self, text, size, x, baseline, tracking=0.0):
        s = size / self.upem
        parts, pen_x = [], 0.0
        for ch in text:
            gname = self.cmap.get(ord(ch))
            if gname is None:
                continue
            spen = SVGPathPen(self.glyphset, ntos=lambda v: f"{v:.2f}")
            tpen = TransformPen(spen, Transform(s, 0, 0, -s, x + pen_x * s, baseline))
            self.glyphset[gname].draw(tpen)
            d = spen.getCommands()
            if d:
                parts.append(d)
            pen_x += self.hmtx[gname][0] + tracking / s
        return " ".join(parts)

    def cap_px(self, size):
        return self.cap / self.upem * size


AF = Face(ANTON)
AR = Face(ARCHIVO)


# ---------------------------------------------------------------- ilustraciones
def g(inner, stroke=CREAM, sw=7, fill="none", op=None):
    o = f' opacity="{op}"' if op else ""
    return (f'<g stroke="{stroke}" stroke-width="{sw}" fill="{fill}" '
            f'stroke-linecap="round" stroke-linejoin="round"{o}>{inner}</g>')


def ico_coffee():
    return (g('<path d="M46 86 h86 v34 a34 34 0 0 1 -34 34 h-18 a34 34 0 0 1 -34 -34 z"/>'
              '<path d="M132 96 h16 a17 17 0 0 1 0 34 h-16"/>'
              '<path d="M40 168 h108"/>')
            + g('<path d="M70 58 c 10 -12 -10 -22 0 -34"/><path d="M96 58 c 10 -12 -10 -22 0 -34"/>',
                YELLOW, 6))


def ico_pump():
    return (g('<rect x="52" y="44" width="70" height="118" rx="10"/>'
              '<rect x="66" y="60" width="42" height="30" rx="5"/>'
              '<path d="M122 66 h16 a10 10 0 0 1 10 10 v66 a14 14 0 0 0 14 14"/>'
              '<path d="M132 156 h18"/><path d="M46 162 h86"/>')
            + g('<path d="M78 120 h18"/><path d="M78 136 h18"/>', YELLOW, 6)
            + g('<path d="M156 86 l14 -10 v30 l-14 -10 z"/>', CORAL, 5))


def ico_house():
    return (g('<path d="M34 96 L100 44 L166 96"/>'
              '<path d="M48 92 v76 h104 v-76"/>'
              '<path d="M86 168 v-40 h28 v40"/>')
            + g('<rect x="60" y="108" width="22" height="22" rx="3"/>'
                '<rect x="118" y="108" width="22" height="22" rx="3"/>', YELLOW, 6))


def ico_barrel():
    return (g('<path d="M62 54 h76 v96 a20 12 0 0 1 -76 0 z"/>'
              '<ellipse cx="100" cy="54" rx="38" ry="12"/>'
              '<path d="M62 88 h76"/><path d="M62 126 h76"/>')
            + g('<path d="M100 74 c 14 16 10 26 0 26 c -10 0 -14 -10 0 -26 z"/>',
                CORAL, 6))


def ico_arrow_up():
    return (g('<path d="M38 150 L86 104 L118 128 L166 62"/>', CORAL, 11)
            + g('<path d="M166 62 L128 62 M166 62 L166 100"/>', CORAL, 11))


def crack_coin(cx, cy, r, seed=7):
    """Moneda de tiza agrietada de la marca (mismo dibujo que el banner)."""
    k = r / 300.0
    o = [f'<g transform="translate({cx},{cy}) scale({k:.5f})">']
    o.append(f'<circle r="300" fill="none" stroke="{CREAM}" stroke-width="3" opacity="0.13"/>')
    o.append(f'<circle r="284" fill="none" stroke="{CREAM}" stroke-width="22"/>')
    o.append(f'<circle r="244" fill="none" stroke="{CREAM}" stroke-width="6" '
             f'stroke-dasharray="3 27" opacity="0.85"/>')
    o.append(f'<circle r="206" fill="none" stroke="{CREAM}" stroke-width="9"/>')
    crack = [(150, -268), (196, -206), (170, -116), (214, -6), (188, 96), (226, 208), (196, 268)]
    d = "M " + " L ".join(f"{x},{y}" for x, y in crack)
    o.append(f'<path d="{d}" fill="none" stroke="{GREEN}" stroke-width="44" '
             f'stroke-linejoin="round" stroke-linecap="round"/>')
    o.append(f'<path d="{d}" fill="none" stroke="{CORAL}" stroke-width="7" '
             f'stroke-dasharray="20 16" stroke-linejoin="round" opacity="0.95"/>')
    for x1, y1, x2, y2 in [(150, -86, 122, -132), (214, 20, 252, 6), (188, 164, 160, 214)]:
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{CREAM}" '
                 f'stroke-width="6" stroke-linecap="round" opacity="0.75"/>')
    euro = AF.path("€", 284, -74.5, 102)
    o.append(f'<path d="{euro}" fill="{YELLOW}" transform="rotate(-4)"/>')
    o.append("</g>")
    return "\n".join(o)


def bg(extra="", idname="board"):
    ledger = []
    y = 120
    while y < H:
        ledger.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{CREAM}" '
                      f'stroke-width="2" opacity="0.045"/>')
        y += 120
    return (f'<defs><radialGradient id="{idname}" cx="50%" cy="46%" r="76%">'
            f'<stop offset="0%" stop-color="{GREEN}"/>'
            f'<stop offset="100%" stop-color="{GREEN2}"/></radialGradient>{extra}</defs>'
            f'<rect width="{W}" height="{H}" fill="url(#{idname})"/>'
            + "\n".join(ledger))


def slab(text, size, x, y, track=2, rot=2.2, pad_x=26, pad_y=16, fill=CREAM, ink=GREEN):
    tw = AF.text_width(text, size, track)
    cap = AF.cap_px(size)
    sw, sh = tw + 2 * pad_x, cap + 2 * pad_y
    d = AF.path(text, size, x + pad_x, y + pad_y + cap, track)
    return (f'<g transform="rotate({rot} {x + sw/2:.1f} {y + sh/2:.1f})">'
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{sw:.1f}" height="{sh:.1f}" rx="10" fill="{fill}"/>'
            f'<path d="{d}" fill="{ink}"/></g>'), sw, sh


# --------------------------------------------------------------------- variante A
def variant_a():
    """«¿Cuánto?» — frase gigante + etiqueta de precio colgando.

    La idea es que la miniatura se lea como un escaparate: la frase ocupa el
    bloque principal y el dato cuelga de ella en una etiqueta coral con su
    hilo, como una etiqueta de precio de verdad. Eso además ata la miniatura
    al nombre del canal (El Precio de Todo).
    """
    # ---------- LA FRASE: el 70 % de la atención --------------------------
    L1, L2 = "TODO ESTÁ", "MÁS CARO"
    S1, S2 = 210, 210
    TR = 3
    w1 = AF.text_width(L1, S1, TR)
    w2 = AF.text_width(L2, S2, TR)
    block_w = max(w1, w2)
    x_text = (W - block_w) / 2

    cap = AF.cap_px(S1)
    base1 = 88 + cap                      # primera línea
    base2 = base1 + cap + 12              # segunda línea, muy juntas

    d_l1 = AF.path(L1, S1, x_text + (block_w - w1) / 2, base1, TR)
    d_l2 = AF.path(L2, S2, x_text + (block_w - w2) / 2, base2, TR)

    # ---------- LA ETIQUETA colgante --------------------------------------
    TAG_TXT = "4,0 %"
    TAG_S = 62
    TAG_TR = 2
    tag_tw = AF.text_width(TAG_TXT, TAG_S, TAG_TR)
    tag_cap = AF.cap_px(TAG_S)
    PAD_X, PAD_Y = 30, 18
    TEXT_OFFSET = 58
    tw = tag_tw + PAD_X + TEXT_OFFSET
    th = tag_cap + 2 * PAD_Y

    # cuelga de la esquina inferior derecha de la frase, un poco ladeada
    tag_x = x_text + block_w - tw * 0.60
    tag_y = base2 + 30
    ANGLE = -5.5

    # ojal de la etiqueta: a la izquierda y separado del texto
    hole_x = tag_x + 30
    hole_y = tag_y + th / 2

    # hilo: sale del ojal y sube hasta el texto
    hinge_x = hole_x
    hinge_y = tag_y
    d_thread = (f"M {hinge_x:.1f},{hinge_y:.1f} "
                f"L {hinge_x + 10:.1f},{hinge_y - 40:.1f} "
                f"L {hinge_x - 6:.1f},{hinge_y - 78:.1f} "
                f"L {hinge_x + 4:.1f},{hinge_y - 112:.1f}")

    tag_body = (
        f'<g transform="rotate({ANGLE} {tag_x + tw/2:.1f} {tag_y + th/2:.1f})">'
        f'<rect x="{tag_x:.1f}" y="{tag_y:.1f}" width="{tw:.1f}" height="{th:.1f}" '
        f'rx="9" fill="{CORAL}"/>'
        f'<circle cx="{hole_x:.1f}" cy="{hole_y:.1f}" r="8" fill="{GREEN2}"/>'
        f'<path d="{AF.path(TAG_TXT, TAG_S, tag_x + TEXT_OFFSET, tag_y + PAD_Y + tag_cap, TAG_TR)}" '
        f'fill="{GREEN2}"/>'
        f'</g>'
    )

    # ---------- los tres objetos, pequeños, al pie ------------------------
    icon_size = 108
    icon_y = 588
    label_y = 700
    label_size = 24
    cx = [W / 2 - 310, W / 2, W / 2 + 310]
    labels = ["CAFÉ", "GASOLINA", "ALQUILER"]
    icons = ""
    for i, (ic, lab) in enumerate(zip([ico_coffee(), ico_pump(), ico_house()], labels)):
        ix = cx[i] - icon_size / 2
        icons += (f'<g transform="translate({ix:.1f},{icon_y}) '
                  f'scale({icon_size/200:.4f})">{ic}</g>')
        lw = AR.text_width(lab, label_size, 4)
        icons += (f'<path d="{AR.path(lab, label_size, cx[i] - lw/2, label_y, 4)}" '
                  f'fill="{CREAM}" fill-opacity="0.62"/>')

    parts = [
        bg(),
        f'<path d="{d_l1}" fill="{CREAM}"/>',
        f'<path d="{d_l2}" fill="{CREAM}"/>',
        f'<path d="{d_thread}" fill="none" stroke="{CREAM}" stroke-width="5" '
        f'stroke-linecap="round" stroke-linejoin="round" opacity="0.75"/>',
        tag_body,
        icons,
    ]
    return "\n".join(parts)


# --------------------------------------------------------------------- variante B
def variant_b():
    """«¿Qué pasa?» — la metáfora de marca manda, con el mensaje escrito.

    La moneda partida es el símbolo del canal: en el feed se reconoce aunque
    no conozcas nada. El mensaje va en dos palabras grandes para que también
    se entienda sin leer el título.
    """
    # moneda a la izquierda, algo menor para dejar respirar el texto
    coin = crack_coin(384, 372, 206)

    # mensaje en dos líneas, Anton, crema — grande y legible a tamaño de tarjeta
    L1, L2 = "TODO ESTÁ", "MÁS CARO"
    s1, s2 = 116, 132
    x_text = 660
    d1 = AF.path(L1, s1, x_text, 330, 2)
    d2 = AF.path(L2, s2, x_text, 470, 2)

    # el número, como acento amarillo, debajo del mensaje
    NUM = "+4,0%"
    nsize = 84
    d_num = AF.path(NUM, nsize, x_text + 4, 600, -2)

    # subrayado coral bajo el mensaje: el único garabato
    ul_w = AF.text_width(L2, s2, 2)
    underline = (f'<rect x="{x_text}" y="500" width="{ul_w:.1f}" height="12" rx="6" '
                 f'fill="{CORAL}"/>')

    parts = [
        bg(),
        coin,
        f'<path d="{d1}" fill="{CREAM}"/>',
        f'<path d="{d2}" fill="{YELLOW}"/>',
        underline,
        f'<path d="{d_num}" fill="{CREAM}" fill-opacity="0.9"/>',
    ]
    return "\n".join(parts)


def wrap(body, name):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}">\n<!-- {name} -->\n{body}\n</svg>\n')


if __name__ == "__main__":
    for fn, name in ((variant_a, "thumbnail-ep01-A"), (variant_b, "thumbnail-ep01-B")):
        out = BRAND / f"{name}.svg"
        out.write_text(wrap(fn(), name), encoding="utf-8")
        print(f"escrito {out.name} ({out.stat().st_size/1024:.1f} KB)")
