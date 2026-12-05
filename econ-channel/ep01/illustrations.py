#!/usr/bin/env python3
"""EP01 — illustration layer.

Injects one hand-drawn (inline SVG) spot illustration into the compositions of
`compositions-v2/` that talk about a concrete thing, in the episode's own
palette and line language (chalk #EDE6D3, yellow #FFD84D, coral #FF6B57,
cool #7BD0FF, stroke 7, round caps).

Only scenes that *name* the object get an illustration; scenes that are pure
argument (desinflación, nadie devolvió, expectativas…) stay typographic.

The injection is idempotent: everything between <!--ill--> and <!--/ill--> is
stripped before a fresh block is inserted, and the CSS/GSAP lines carry the
marker comments too.
"""
import pathlib, re

ROOT = pathlib.Path("/home/user/motion_graphics_videos/econ-channel/ep01/compositions-v2")

C, Y, R, B = "#EDE6D3", "#FFD84D", "#FF6B57", "#7BD0FF"   # chalk / yellow / coral / cool
W = 7

def g(inner, stroke=C, sw=W, fill="none", extra=""):
    return (f'<g stroke="{stroke}" stroke-width="{sw}" fill="{fill}" stroke-linecap="round" '
            f'stroke-linejoin="round"{extra}>{inner}</g>')

def svg(inner, vb="0 0 200 200"):
    return f'<svg viewBox="{vb}" width="100%" height="100%" aria-hidden="true">{inner}</svg>'

# --------------------------------------------------------------------------- #
#  Icons
# --------------------------------------------------------------------------- #
def coffee():
    inner = (g('<path d="M46 86 h86 v34 a34 34 0 0 1 -34 34 h-18 a34 34 0 0 1 -34 -34 z"/>'
               '<path d="M132 96 h16 a17 17 0 0 1 0 34 h-16"/>'
               '<path d="M40 168 h108"/>', C, 7)
             + g('<path d="M70 58 c 10 -12 -10 -22 0 -34"/><path d="M96 58 c 10 -12 -10 -22 0 -34"/>', Y, 6))
    return svg(inner)

def pump():
    inner = (g('<rect x="52" y="44" width="70" height="118" rx="10"/>'
               '<rect x="66" y="60" width="42" height="30" rx="5"/>'
               '<path d="M122 66 h16 a10 10 0 0 1 10 10 v66 a14 14 0 0 0 14 14"/>'
               '<path d="M132 156 h18"/>'
               '<path d="M46 162 h86"/>', C, 7)
             + g('<path d="M78 120 h18"/><path d="M78 136 h18"/>', Y, 6)
             + g('<path d="M156 86 l14 -10 v30 l-14 -10 z"/>', R, 5))
    return svg(inner)

def house():
    inner = (g('<path d="M34 96 L100 44 L166 96"/>'
               '<path d="M48 92 v76 h104 v-76"/>'
               '<path d="M86 168 v-40 h28 v40"/>', C, 7)
             + g('<rect x="60" y="108" width="22" height="22" rx="3"/>'
                 '<rect x="118" y="108" width="22" height="22" rx="3"/>', Y, 6))
    return svg(inner)

def cart():
    inner = (g('<path d="M28 40 h26 l18 74 h84 l14 -46 H58"/>'
               '<circle cx="82" cy="132" r="10"/><circle cx="146" cy="132" r="10"/>', C, 7)
             + g('<path d="M96 76 h44"/><path d="M102 96 h34"/>', Y, 5))
    return svg(inner)

def pricetag():
    inner = (g('<path d="M92 30 h60 a12 12 0 0 1 12 12 v60 L100 166 a12 12 0 0 1 -17 0 L30 113 a12 12 0 0 1 0 -17 z"/>'
               '<circle cx="132" cy="64" r="9"/>', C, 7)
             + g('<path d="M62 120 l22 -22 l22 22"/><path d="M84 98 v56"/>', Y, 7))
    return svg(inner)

def match():
    inner = (g('<path d="M64 178 L118 96"/>', C, 9)
             + g('<path d="M118 96 c -14 -16 -6 -34 4 -40 c 10 8 16 26 -4 40 z"/>', Y, 7, "rgba(255,216,77,.18)")
             + g('<path d="M126 52 c 8 -12 2 -22 -4 -28"/><path d="M104 44 c -8 -10 -4 -20 2 -26"/>', R, 5))
    return svg(inner)

def ship():
    inner = (g('<path d="M24 128 h152 l-20 32 h-112 z"/>'
               '<path d="M60 128 v-22 h34 v22"/><path d="M100 128 v-34 h36 v34"/>', C, 7)
             + g('<path d="M46 176 q10 -8 20 0 q10 8 20 0 q10 -8 20 0 q10 8 20 0 q10 -8 20 0"/>', B, 6))
    return svg(inner)

def coins():
    inner = (g('<circle cx="56" cy="108" r="38"/>', Y, 7)
             + g('<circle cx="122" cy="72" r="38"/>', Y, 7)
             + g('<circle cx="128" cy="134" r="30"/>', C, 6)
             + g('<text x="56" y="122" text-anchor="middle" font-family="Anton" font-size="40" '
                 'fill="#10312B" stroke="none">€</text>', Y, 7))
    return svg(inner)

def bank():
    inner = (g('<path d="M28 76 L100 34 L172 76 Z"/><path d="M24 76 h152"/>'
               '<path d="M48 90 v58 M84 90 v58 M120 90 v58 M156 90 v58"/>'
               '<path d="M32 156 h136"/>', C, 7)
             + g('<path d="M100 104 v30"/><path d="M88 118 h24"/>', Y, 6))
    return svg(inner)

def thermometer():
    inner = (g('<path d="M86 44 a16 16 0 0 1 32 0 v78 a26 26 0 1 1 -32 0 z"/>', C, 7)
             + g('<path d="M102 128 V76"/><circle cx="102" cy="146" r="11" fill="#7BD0FF"/>', B, 8)
             + g('<path d="M148 48 l24 24 M172 48 l-24 24 M160 40 v40 M140 60 h40"/>', B, 5))
    return svg(inner)

def wallet():
    inner = (g('<rect x="34" y="66" width="132" height="92" rx="14"/>'
               '<path d="M34 92 h132"/>', C, 7)
             + g('<path d="M120 112 h56 v34 h-56 a17 17 0 0 1 0 -34 z"/>', Y, 6)
             + g('<circle cx="100" cy="52" r="7"/>', R, 5))
    return svg(inner)

def barrel():
    inner = (g('<path d="M62 54 h76 v96 a20 12 0 0 1 -76 0 z"/>'
               '<ellipse cx="100" cy="54" rx="38" ry="12"/>'
               '<path d="M62 88 h76"/><path d="M62 126 h76"/>', C, 7)
             + g('<path d="M100 74 c 14 16 10 26 0 26 c -10 0 -14 -10 0 -26 z"/>', R, 6, "rgba(255,107,87,.2)"))
    return svg(inner)

def gauge():
    inner = (g('<path d="M36 142 a64 64 0 1 1 128 0"/>'
               '<path d="M100 142 L146 90"/>'
               '<circle cx="100" cy="142" r="9" fill="#FFD84D"/>', C, 7)
             + g('<path d="M56 96 a56 56 0 0 1 34 -30"/><path d="M150 118 a56 56 0 0 0 -6 -38"/>', Y, 6)
             + g('<path d="M30 164 h140"/>', C, 5))
    return svg(inner)

def domino():
    inner = (g('<rect x="34" y="34" width="46" height="96" rx="7"/>'
               '<rect x="94" y="52" width="46" height="96" rx="7" transform="rotate(14 117 100)"/>', C, 6)
             + g('<path d="M57 54 v56"/><path d="M117 76 v66"/>', C, 4)
             + g('<circle cx="46" cy="50" r="4" fill="#FFD84D"/><circle cx="68" cy="50" r="4" fill="#FFD84D"/>'
                 '<circle cx="46" cy="72" r="4" fill="#FFD84D"/><circle cx="68" cy="72" r="4" fill="#FFD84D"/>', Y, 2))
    return svg(inner)

def windmill():
    inner = (g('<path d="M74 172 L86 96 h28 l12 76 z"/><path d="M70 172 h60"/>', C, 7)
             + g('<path d="M100 96 L100 34"/><path d="M100 96 L154 62"/><path d="M100 96 L46 62"/>', C, 7)
             + g('<circle cx="100" cy="96" r="8" fill="#FFD84D"/>', Y, 4)
             + g('<rect x="24" y="24" width="34" height="9" rx="2" fill="#FF6B57"/>'
                 '<rect x="24" y="33" width="34" height="9" rx="0" fill="#EDE6D3"/>'
                 '<rect x="24" y="42" width="34" height="9" rx="2" fill="#7BD0FF"/>', C, 1))
    return svg(inner)

def bolt():
    inner = (g('<circle cx="100" cy="100" r="66"/>', C, 6)
             + g('<path d="M112 46 L70 108 h30 l-12 48 l42 -62 h-30 z"/>', Y, 7, "rgba(255,216,77,.16)"))
    return svg(inner)

def road():
    inner = (g('<path d="M100 172 V108"/><path d="M100 108 L58 44"/><path d="M100 108 L142 44"/>', C, 10)
             + g('<path d="M28 40 h34 M180 40 h-34"/>', Y, 6)
             + g('<path d="M100 148 v14"/><path d="M100 128 v10"/>', C, 5))
    return svg(inner)

def payslip():
    inner = (g('<path d="M46 30 h74 l34 34 v106 h-108 z"/><path d="M120 30 v34 h34"/>', C, 7)
             + g('<path d="M66 92 h68"/><path d="M66 112 h68"/><path d="M66 132 h44"/>', C, 5)
             + g('<circle cx="132" cy="132" r="34" fill="none"/>', Y, 8)
             + g('<path d="M118 148 l28 -32"/>', Y, 7))
    return svg(inner)

def statement():
    inner = (g('<path d="M40 26 h96 v148 h-96 z"/><path d="M40 60 h96"/>', C, 6)
             + g('<path d="M58 86 l8 8 l14 -16"/><path d="M58 120 l8 8 l14 -16"/><path d="M58 154 l8 8 l14 -16"/>', Y, 6)
             + g('<path d="M96 86 h26"/><path d="M96 120 h26"/><path d="M96 154 h26"/>', C, 4)
             + g('<path d="M150 118 l26 26"/><circle cx="140" cy="108" r="22"/>', R, 7))
    return svg(inner)

def tiles():
    inner = (g('<rect x="22" y="72" width="44" height="58" rx="6"/>'
               '<rect x="78" y="72" width="44" height="58" rx="6"/>'
               '<rect x="134" y="72" width="44" height="58" rx="6"/>', C, 6)
             + g('<text x="44" y="115" text-anchor="middle" font-family="Anton" font-size="40" fill="#FFD84D" stroke="none">1</text>'
                 '<text x="100" y="115" text-anchor="middle" font-family="Anton" font-size="40" fill="#FFD84D" stroke="none">2</text>'
                 '<text x="156" y="115" text-anchor="middle" font-family="Anton" font-size="40" fill="#FFD84D" stroke="none">3</text>', Y, 1)
             + g('<path d="M30 150 h140"/>', C, 4))
    return svg(inner)

def container():
    inner = (g('<rect x="26" y="54" width="148" height="66" rx="7"/>'
               '<path d="M62 54 v66 M98 54 v66 M134 54 v66"/>', C, 7)
             + g('<text x="100" y="102" text-anchor="middle" font-family="Anton" font-size="46" '
                 'fill="#FFD84D" stroke="none">$</text>', Y, 1)
             + g('<path d="M40 146 q10 -8 20 0 q10 8 20 0 q10 -8 20 0 q10 8 20 0 q10 -8 20 0 q10 8 20 0"/>', B, 6))
    return svg(inner)

def lock():
    inner = (g('<rect x="46" y="92" width="108" height="80" rx="12"/>'
               '<path d="M70 92 V72 a30 30 0 0 1 60 0 v20"/>', C, 7)
             + g('<path d="M86 132 l12 14 l22 -30"/>', Y, 7))
    return svg(inner)

def piggy():
    inner = (g('<path d="M36 118 a56 46 0 0 1 112 0 v22 a18 18 0 0 1 -18 18 h-76 a18 18 0 0 1 -18 -18 z"/>'
               '<path d="M148 118 l22 -8 v30 l-22 -6"/>'
               '<path d="M58 164 v18 M126 164 v18"/>', C, 7)
             + g('<circle cx="76" cy="110" r="6" fill="#FFD84D"/>', Y, 2)
             + g('<path d="M100 34 v22"/><path d="M86 46 h28"/>', Y, 6))
    return svg(inner)

def snail():
    inner = (g('<path d="M34 148 h132 a20 20 0 0 0 0 -40"/>', C, 7)
             + g('<circle cx="82" cy="112" r="34"/>'
                 '<path d="M82 112 m-14 0 a14 14 0 1 1 28 0 a14 14 0 1 1 -28 0"/>', Y, 7)
             + g('<path d="M116 78 c 12 -8 26 -4 30 6"/><path d="M142 84 l6 -8"/><path d="M142 84 l-2 10"/>', C, 5))
    return svg(inner)

def map_hormuz():
    """Stylised Strait of Hormuz: Iran to the north, Oman/UAE peninsula south."""
    inner = (g('<path d="M10 30 h180 v34 c -40 6 -46 30 -34 46 c 12 16 6 34 -18 40 c -22 6 -30 22 -24 40"/>', C, 7, "rgba(237,230,211,.05)")
             + g('<path d="M16 168 c 26 -6 34 -22 28 -40 c -6 -18 4 -32 26 -38 c 20 -6 26 -22 20 -38"/>', C, 7, "rgba(237,230,211,.05)")
             + g('<path d="M96 96 l30 12"/><path d="M96 96 l-8 -16"/><path d="M126 108 l14 8"/>', C, 6)
             + g('<circle cx="100" cy="98" r="10" fill="#FF6B57"/>', R, 3)
             + g('<path d="M110 76 h34"/><path d="M144 76 l-10 -6 M144 76 l-10 6"/>', R, 4)
             + g('<text x="104" y="150" font-family="Archivo" font-weight="700" font-size="12" '
                 'letter-spacing="3" fill="#FF6B57" stroke="none">ORMUZ</text>', C, 1))
    return svg(inner)

def globe_dollar():
    inner = (g('<circle cx="100" cy="100" r="64"/>'
               '<ellipse cx="100" cy="100" rx="26" ry="64"/>'
               '<path d="M38 84 h124 M38 116 h124"/>', C, 6)
             + g('<path d="M100 62 v76"/><path d="M114 76 c -6 -8 -28 -8 -28 6 c 0 16 28 8 28 24 c 0 14 -22 14 -30 4"/>', Y, 7))
    return svg(inner)

def fire_calc():
    inner = (g('<rect x="46" y="34" width="88" height="128" rx="10"/>'
               '<rect x="60" y="48" width="60" height="26" rx="4"/>', C, 7)
             + g('<circle cx="70" cy="98" r="7"/><circle cx="94" cy="98" r="7"/><circle cx="118" cy="98" r="7"/>'
                 '<circle cx="70" cy="126" r="7"/><circle cx="94" cy="126" r="7"/><circle cx="118" cy="126" r="7"/>', C, 4)
             + g('<path d="M152 168 c -20 -20 -10 -46 2 -56 c 4 6 8 10 8 10 c 2 -14 10 -26 18 -32 c 14 26 12 62 -28 78 z"/>',
                 R, 7, "rgba(255,107,87,.16)"))
    return svg(inner)

ICONS = {
    "coffee": coffee, "pump": pump, "house": house, "cart": cart, "pricetag": pricetag,
    "match": match, "ship": ship, "coins": coins, "bank": bank, "thermometer": thermometer,
    "wallet": wallet, "barrel": barrel, "gauge": gauge, "domino": domino, "windmill": windmill,
    "bolt": bolt, "road": road, "payslip": payslip, "statement": statement, "tiles": tiles,
    "container": container, "lock": lock, "piggy": piggy, "snail": snail,
    "map": map_hormuz, "globe": globe_dollar, "firecalc": fire_calc,
}

# --------------------------------------------------------------------------- #
#  Scene -> illustration  (only where the VO names the object)
# --------------------------------------------------------------------------- #
PLAN = {
    1:  ("hero",  ["coffee", "pump", "house"]),
    2:  ("spot",  "pricetag"),
    4:  ("hero",  ["coffee"]),
    5:  ("spot",  "wallet"),
    11: ("spot",  "ship"),
    13: ("spot",  "firecalc"),
    15: ("spot",  "bank"),
    16: ("spot",  "bank"),
    17: ("spot",  "thermometer"),
    18: ("hero",  ["house"]),
    19: ("spot",  "snail"),
    20: ("spot",  "wallet"),
    21: ("spot",  "match"),
    22: ("hero",  ["barrel"]),
    23: ("hero",  ["map"]),
    24: ("spot",  "gauge"),
    25: ("spot",  "domino"),
    26: ("hero",  ["windmill"]),
    27: ("spot",  "bolt"),
    28: ("spot",  "globe"),
    29: ("spot",  "road"),
    32: ("spot",  "lock"),
    33: ("spot",  "payslip"),
    34: ("spot",  "statement"),
    35: ("spot",  "tiles"),
    36: ("spot",  "container"),
}

CSS = """
    /* --- illustration layer (illustrations.py) --- */
    .ill { pointer-events: none; flex: 0 0 auto; }
    .ill svg { display: block; }
    .ill-spot { width: 182px; height: 182px; }
    .ill-hero { width: 208px; height: 208px; }
    .ill-row { display: flex; gap: 44px; justify-content: center; }
    .ill-row .ill { width: 156px; height: 156px; }
"""

def scene_no(path: pathlib.Path) -> int:
    m = re.match(r"(\d+)", path.name)
    return int(m.group(1)) if m else -1


def build_block(n: int, mode: str, spec) -> str:
    if mode == "hero" and isinstance(spec, list) and len(spec) > 1:
        cells = "".join(f'<div class="ill" id="s{n:02d}-i{i}">{ICONS[c]()}</div>'
                        for i, c in enumerate(spec))
        return (f'<!--ill--><div class="ill-row" id="s{n:02d}-ill">{cells}</div><!--/ill-->')
    name = spec[0] if isinstance(spec, list) else spec
    side = "ill-hero-l" if n in HERO_LEFT else "ill-hero-r"
    cls = "ill-hero " + side if mode == "hero" else "ill-spot " + ("ill-tr" if n % 2 else "ill-tl")
    return f'<!--ill--><div class="ill {cls}" id="s{n:02d}-ill">{ICONS[name]()}</div><!--/ill-->'

# hero scenes where the room is on the left (because the content sits right)
HERO_LEFT = {4, 18, 22, 26, 23}


def inject(path: pathlib.Path):
    n = scene_no(path)
    if n not in PLAN:
        return "skip"
    src = path.read_text()
    # strip previous injection
    src = re.sub(r"\n?\s*<!--ill-->.*?<!--/ill-->", "", src, flags=re.S)
    src = re.sub(r"\n\s*/\* --- illustration layer.*?\.ill-row \.ill \{[^}]*\}\n", "", src, flags=re.S)
    src = re.sub(r"\n\s*<!--ill-css-->.*?<!--/ill-css-->", "", src, flags=re.S)
    src = re.sub(r"\n\s*<!--ill-gsap-->.*?<!--/ill-gsap-->", "", src, flags=re.S)

    mode, spec = PLAN[n]
    block = build_block(n, mode, spec)
    # CSS must live in its own <style> element, right after the first one
    head = '<!--ill-css--><style id="ill-css">' + CSS + "    </style><!--/ill-css-->"

    src = src.replace("  </style>", "  </style>\n  " + head, 1)

    # markup: first child of .stack
    anchor = '<div class="stack">'
    assert anchor in src, path.name
    src = src.replace(anchor, anchor + "\n      " + block, 1)

    # GSAP pop-in, just before the timeline registration
    if mode == "hero" and isinstance(spec, list) and len(spec) > 1:
        tweens = []
        for i in range(len(spec)):
            tweens.append(
                f'    tl.fromTo("#s{n:02d}-i{i}", {{ opacity: 0, y: 26, scale: 0.85 }}, '
                f'{{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.7)" }}, {0.45 + i * 0.28:.2f});')
    else:
        tweens = [
            f'    tl.fromTo("#s{n:02d}-ill", {{ opacity: 0, scale: 0.82, y: 18 }}, '
            f'{{ opacity: 1, scale: 1, y: 0, duration: 0.55, ease: "back.out(1.6)" }}, 0.5);'
        ]
    gsap = "    <!--ill-gsap-->\n" + "\n".join(tweens) + "\n    <!--/ill-gsap-->"
    src = src.replace('    window.__timelines[', gsap + "\n    window.__timelines[", 1)
    path.write_text(src)
    return "ok"


def main():
    done = []
    for p in sorted(ROOT.glob("*.html")):
        if inject(p) == "ok":
            done.append(p.name)
    print(f"Illustrations injected in {len(done)} scenes")
    for d in done:
        print("  ", d)


if __name__ == "__main__":
    main()
