#!/usr/bin/env python3
"""Genera la miniatura de EP01 (1280x720) para YouTube.

FÓRMULA DE MARCA (BRAND-FINAL.md §5):
  fondo pizarra · kicker CORAL tracking ancho · UN número gigante en Anton
  amarillo · UN único garabato coral · slab crema con 2 palabras · pie con
  fuente en Archivo tracking ancho · sin caras · ≤ 5 palabras en total.

DECISIONES DE ESTA MINIATURA (por qué es así y no otra cosa):
  · El número es «4,0%»: es el dato más reciente del episodio (Eurostat,
    flash de octubre 2026) y el que un espectador puede contrastar hoy.
  · «OTRA VEZ» es el slab: emocional y de dos palabras. En el nicho español
    la competencia usa titulares de alarma («es peor de lo que pensábamos»);
    la contención de la marca es la diferenciación, no el grito.
  · El pie da la prueba (zona euro · IPC oct-2026 · Eurostat): la credibilidad
    es el activo del canal.
  · Contraste: amarillo #FFD84D sobre pizarra #10312B = ratio ~11:1, legible
    a tamaño de tarjeta en móvil (la miniatura se ve a ~120 px de ancho).

Todo el texto va a TRAZADOS (fontTools) para que no dependa de tener las
fuentes instaladas. Mismo criterio que el banner.

Uso:  python3 src/generate_thumbnail.py   →  escribe thumbnail-ep01.svg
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

W, H = 1280, 720

ANTON = FONTS / "anton-latin-400-normal.ttf"
ARCHIVO = FONTS / "archivo-latin-400-normal.ttf"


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
        return w / self.upem * size + tracking * (len(text) - 1)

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


ANTON_F = Face(ANTON)
ARCHIVO_F = Face(ARCHIVO)


def build():
    # --- el número: el elemento que tiene que leerse a 120 px de ancho -------
    # La cifra se compone en TRES piezas para controlar la coma: en un cartel,
    # la coma de una cifra gigante se centra verticalmente entre los dígitos;
    # el glifo de la fuente baja de la línea base y queda ilegible a ese tamaño.
    NUM_TRACK = -4
    target_w = W * 0.775
    lo, hi = 100.0, 700.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if ANTON_F.text_width("+4,0%", mid, NUM_TRACK) < target_w:
            lo = mid
        else:
            hi = mid
    NUM_SIZE = lo
    NUM_CAP = ANTON_F.cap_px(NUM_SIZE)

    NUM_BASE = 520                                     # línea base de los dígitos

    # anchos individuales para componer
    w_plus = ANTON_F.text_width("+", NUM_SIZE, 0)
    w_4    = ANTON_F.text_width("4", NUM_SIZE, 0)
    w_com  = ANTON_F.text_width(",", NUM_SIZE, 0)
    w_0    = ANTON_F.text_width("0", NUM_SIZE, 0)
    w_pct  = ANTON_F.text_width("%", NUM_SIZE, 0)

    # la coma se dibuja a 34 % del cuerpo, centrada en la mitad de la mayúscula
    COM_SIZE = NUM_SIZE * 0.34
    COM_Y = NUM_BASE - NUM_CAP * 0.34

    GAP = NUM_TRACK  # interletra (negativa: aprieta)
    x = 0.0
    pos = {}
    for key, w in (("+", w_plus), ("4", w_4), ("0", w_0), ("%", w_pct)):
        pos[key] = x
        x += w + GAP
    # hueco de la coma: un tercio de su ancho normal, para que no abra un boquete
    pos[","] = pos["4"] + w_4 + w_com * 0.18
    shift_after_comma = w_com * 0.18 + w_com * 0.42 + GAP
    pos["0"] += shift_after_comma
    pos["%"] += shift_after_comma
    NUM_W = pos["%"] + w_pct
    NUM_X = (W - NUM_W) / 2

    # subrayado coral (el único garabato)
    UL_Y = NUM_BASE + 34
    UL_X0 = (W - NUM_W) / 2 - 6
    UL_X1 = UL_X0 + NUM_W + 12

    # --- kicker arriba a la izquierda --------------------------------------
    KICK = "FLASH · OCTUBRE 2026"
    KICK_SIZE, KICK_TRACK = 26, 9
    KICK_W = ARCHIVO_F.text_width(KICK, KICK_SIZE, KICK_TRACK)

    # --- slab «OTRA VEZ» arriba a la derecha -------------------------------
    SLAB_TXT = "OTRA VEZ"
    SLAB_SIZE, SLAB_TRACK = 92, 2
    SLAB_TW = ANTON_F.text_width(SLAB_TXT, SLAB_SIZE, SLAB_TRACK)
    SLAB_CAP = ANTON_F.cap_px(SLAB_SIZE)
    SLAB_PAD_X = 26
    SLAB_PAD_Y = 20
    SLAB_W = SLAB_TW + 2 * SLAB_PAD_X
    SLAB_H = SLAB_CAP + 2 * SLAB_PAD_Y
    SLAB_X = W - 54 - SLAB_W
    SLAB_Y = 34

    # --- pie de página con la fuente ---------------------------------------
    FOOT = "ZONA EURO · IPC OCT-2026 · EUROSTAT"
    FOOT_SIZE, FOOT_TRACK = 27, 6.6
    FOOT_W = ARCHIVO_F.text_width(FOOT, FOOT_SIZE, FOOT_TRACK)
    FOOT_X = (W - FOOT_W) / 2
    FOOT_Y = 648
    RULE_Y = 600
    RULE_X0 = 54
    RULE_X1 = W - 54

    # --- trazados ----------------------------------------------------------
    num_d = " ".join([
        ANTON_F.path("+", NUM_SIZE, NUM_X + pos["+"], NUM_BASE),
        ANTON_F.path("4", NUM_SIZE, NUM_X + pos["4"], NUM_BASE),
        ANTON_F.path("0", NUM_SIZE, NUM_X + pos["0"], NUM_BASE),
        ANTON_F.path("%", NUM_SIZE, NUM_X + pos["%"], NUM_BASE),
    ])
    kick_d = ARCHIVO_F.path(KICK, KICK_SIZE, 54, 108, KICK_TRACK)
    slab_d = ANTON_F.path(SLAB_TXT, SLAB_SIZE, SLAB_X + SLAB_PAD_X,
                          SLAB_Y + SLAB_PAD_Y + SLAB_CAP, SLAB_TRACK)
    com_d = ANTON_F.path(",", COM_SIZE, NUM_X + pos[","], COM_Y)
    foot_d = ARCHIVO_F.path(FOOT, FOOT_SIZE, FOOT_X, FOOT_Y, FOOT_TRACK)

    body = f'''
<defs>
  <radialGradient id="board" cx="50%" cy="44%" r="78%">
    <stop offset="0%" stop-color="{GREEN}"/>
    <stop offset="100%" stop-color="{GREEN2}"/>
  </radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#board)"/>
<path d="{kick_d}" fill="{CORAL}" fill-opacity="0.95"/>
<g transform="rotate(2.2 {SLAB_X + SLAB_W/2:.1f} {SLAB_Y + SLAB_H/2:.1f})">
  <rect x="{SLAB_X:.1f}" y="{SLAB_Y:.1f}" width="{SLAB_W:.1f}" height="{SLAB_H:.1f}"
        rx="10" fill="{CREAM}"/>
  <path d="{slab_d}" fill="{GREEN}"/>
</g>
<path d="{num_d}" fill="{YELLOW}"/>
<path d="{com_d}" fill="{YELLOW}"/>
<rect x="{UL_X0:.1f}" y="{UL_Y}" width="{UL_X1 - UL_X0:.1f}" height="14" rx="7" fill="{CORAL}"/>
<rect x="{RULE_X0}" y="{RULE_Y}" width="{RULE_X1 - RULE_X0}" height="2"
      fill="{CREAM}" fill-opacity="0.22"/>
<path d="{foot_d}" fill="{CREAM}" fill-opacity="0.88"/>
'''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}">\n{body}</svg>\n'), dict(
        NUM_SIZE=NUM_SIZE, NUM_W=NUM_W, NUM_CAP=NUM_CAP,
        SLAB_W=SLAB_W, FOOT_W=FOOT_W, KICK_W=KICK_W)


if __name__ == "__main__":
    svg, m = build()
    out = BRAND / "thumbnail-ep01.svg"
    out.write_text(svg, encoding="utf-8")
    print(f"escrito {out.name} ({out.stat().st_size/1024:.1f} KB)")
    print(f"  +4,0%  → {m['NUM_SIZE']:.0f} px de cuerpo · ancho {m['NUM_W']:.0f} de {W}")
    print(f"  slab OTRA VEZ → {m['SLAB_W']:.0f} px")
    print(f"  pie → {m['FOOT_W']:.0f} px")
