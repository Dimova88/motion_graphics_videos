#!/usr/bin/env python3
"""EP01 v7 — subtitle build: SRT sidecar + ASS with a single rounded board-nameplate.

Design language taken straight from the compositions:
  board  #10312B   chalk #EDE6D3   yellow #FFD84D   coral #FF6B57
  type   Archivo Bold (same face as the on-screen body copy)

The caption sits on ONE rounded plate (board green at 84%), with chalk text and
numbers/percentages in the film's yellow accent. The plate is a single vector
shape: a filled rectangle with the four rounded corners drawn on top as arcs, so
the two to three wrapped lines share one continuous card instead of one box per
line (which is what libass' BorderStyle=3 produces).

Geometry is measured from the real Archivo-Bold metrics, so the plate always fits.
"""
import json, pathlib, re, sys

ROOT = pathlib.Path("/home/user/motion_graphics_videos/econ-channel/ep01")
SCRIPT = ROOT / "VO-SCRIPT-v2.md"
HOLD = 0.45
HOLD_LAST = 0.60
PAD_START = 0.15
MAX_CUE = 72
CUE_MIN = 0.9
LINE_WRAP = 40

CHALK, YELLOW = "D3E6ED", "4DD8FF"      # ASS is &HBBGGRR&
BOARD = "2F3816"                         # #16382F card tone, lifts off the #0B241F backdrop
BORDER = "6A4E3A"                        # #3A4E6A chalk, low-key hairline
FONT_PX, FONT_ASS = 44, 44               # px on a 1920x1080 canvas
BOLD_PX, PAD, RAD = None, 46, 22         # plate padding / corner radius
PADY = 21                                # vertical padding inside the card
TRACKING = 0.7                            # ASS Spacing, per glyph (% of font size)
BASELINE_DROP, ASCENT = 0.30, 0.20       # fraction of font size
LINE_GAP = 1.22
MARGIN_V = 44

NUM_RE = re.compile(r"(\d+[.,]?\d*\s*(?:%|por ciento|€|euros?|dólares?|barriles?)?)")

# ---------------- text metrics (Archivo Bold, real glyph advances) -----------
_TTF = "/tmp/fonts-ep01/Archivo-Bold.ttf"


class Metrics:
    def __init__(self, path):
        from fontTools.ttLib import TTFont
        f = TTFont(path)
        self.upm = f["head"].unitsPerEm
        self.cmap = f.getBestCmap()
        self.hmtx = f["hmtx"]

    def width(self, s, px=FONT_PX):
        w = sum(self.hmtx[self.cmap[ord(c)]][0] for c in s if ord(c) in self.cmap)
        return w / self.upm * px + TRACKING / 100 * px * len(s)


def load_metrics():
    try:
        return Metrics(_TTF)
    except Exception:
        return None


# ---------------- script parsing (unchanged timing model) --------------------
def parse():
    text = SCRIPT.read_text()
    scenes = {}
    for m in re.finditer(r"^##\s+(\d+)\s*$\n(.*?)(?=^##\s+\d+\s*$|\Z)", text, re.M | re.S):
        scenes[int(m.group(1))] = " ".join(m.group(2).split()).strip()
    missing = [i for i in range(1, 37) if i not in scenes]
    if missing:
        print("MISSING SCENES:", missing)
        sys.exit(1)
    return scenes


def split_units(s):
    out = []
    for u in re.split(r"(?<=[.!?…])\s+", s):
        u = u.strip()
        if not u:
            continue
        while len(u) > MAX_CUE:
            cut = u.rfind(", ", 0, MAX_CUE)
            if cut <= 10:
                cut = u.rfind(" ", 0, MAX_CUE)
            if cut <= 10:
                cut = MAX_CUE
            out.append(u[:cut + 1].strip())
            u = u[cut + 1:].strip()
        out.append(u)
    return out


def wrap(s, metrics):
    """Greedy wrap that uses real glyph widths when available, else chars."""
    lim = 1000 if metrics else 40
    words, lines, cur = s.split(), [], ""
    for w in words + [""]:
        cand = (cur + " " + w).strip()
        over = (metrics.width(cand) > lim) if metrics else (len(cand) > lim)
        if cur and (over or w == ""):
            if w:
                lines.append(cur)
                cur = w
            else:
                lines.append(cur)
        else:
            cur = cand
    return lines or [""]


def build_cues(scenes, durs):
    starts, t = {}, 0.0
    for i in range(1, 37):
        starts[i] = t
        t += durs[i] + (HOLD_LAST if i == 36 else HOLD)
    cues = []
    for i in range(1, 37):
        units = split_units(scenes[i])
        total = sum(len(u) for u in units)
        d = [max(CUE_MIN, len(u) / total * durs[i]) for u in units]
        scale = durs[i] / sum(d)
        t0, acc = starts[i] + PAD_START, 0.0
        for u, dur in zip(units, d):
            dur *= scale
            cues.append([t0 + acc, t0 + acc + dur, u])
            acc += dur
    return cues


# ---------------- rendering helpers -----------------------------------------
def paint(s):
    out, pos = [], 0
    for m in NUM_RE.finditer(s):
        out.append(s[pos:m.start()])
        out.append(r"{\1c&H" + YELLOW + "&}" + m.group(1) + r"{\1c&H" + CHALK + "&}")
        pos = m.end()
    out.append(s[pos:])
    return "".join(out)


def plate(lines, metrics):
    """One rounded card behind a whole cue, as a SINGLE vector path.

    Two `\\p1` runs in the same Dialogue line are laid out one after the other by
    libass, so the card must be a single path: straight edges plus four cubic
    corner arcs. Drawing coords are 1:1 with PlayRes pixels and `\\an5` centres
    the path's bounding box on `\\pos`, so we build the box around the origin.
    """
    widths = [metrics.width(l) if metrics else len(l) * FONT_PX * 0.52 for l in lines]
    w = max(widths)
    line_h = FONT_PX * LINE_GAP
    bh = len(lines) * line_h + PADY * 2
    bw = w + PAD * 2
    r = RAD
    k = 0.5523 * r

    x0, y0 = -bw / 2, -bh / 2
    x1, y1 = bw / 2, bh / 2

    d = (
        f"m {x0 + r:.0f} {y0:.0f} "
        f"l {x1 - r:.0f} {y0:.0f} "
        f"b {x1 - r + k:.0f} {y0:.0f} {x1:.0f} {y0 + r - k:.0f} {x1:.0f} {y0 + r:.0f} "
        f"l {x1:.0f} {y1 - r:.0f} "
        f"b {x1:.0f} {y1 - r + k:.0f} {x1 - r + k:.0f} {y1:.0f} {x1 - r:.0f} {y1:.0f} "
        f"l {x0 + r:.0f} {y1:.0f} "
        f"b {x0 + r - k:.0f} {y1:.0f} {x0:.0f} {y1 - r + k:.0f} {x0:.0f} {y1 - r:.0f} "
        f"l {x0:.0f} {y0 + r:.0f} "
        f"b {x0:.0f} {y0 + r - k:.0f} {x0 + r - k:.0f} {y0:.0f} {x0 + r:.0f} {y0:.0f}"
    )
    # card is centred (an5) on a point that the text block (an2, bottom margin)
    # also occupies: card centre = bottom baseline - text height/2 - padding/2
    text_h = len(lines) * line_h
    # Vertical: the text block is anchored to the bottom margin (\\an2), so the
    # card is centred on that block's middle.
    cy = (1080 - MARGIN_V) - text_h / 2
    # libass anchors the *bottom-right* corner of a \\p1 path on \\pos, so to centre
    # the card at (960, cy) the position must be shifted by half its size.
    return (f"{{\\an5\\pos({960 + bw / 2:.0f},{cy + bh / 2:.0f})\\p1}}{d}{{\\p0}}", bh)


def fmt_ass(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def fmt_srt(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = int(t % 60)
    ms = int(round((t - int(t)) * 1000))
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


HEADER = f"""[Script Info]
Title: El Precio de Todo — EP01
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Archivo,{FONT_ASS},&H00{CHALK},&H00{CHALK},&H00{BOARD},&H99{BOARD},-1,0,0,0,100,100,0.7,0,1,0,0,2,200,200,{MARGIN_V},1
Style: Plate,Archivo,{FONT_ASS},&H00{BOARD},&H00{BOARD},&H00{BORDER},&H00{BOARD},0,0,0,0,100,100,0,0,1,2,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def main():
    scenes = parse()
    durs = {int(k): v for k, v in json.loads((ROOT / "durations.json").read_text()).items()}
    cues = build_cues(scenes, durs)
    metrics = load_metrics()
    if metrics is None:
        print("!! font metrics unavailable — falling back to character estimates")

    # SRT sidecar (plain, for upload platforms)
    srt = []
    for i, (a, b, txt) in enumerate(cues, 1):
        srt += [str(i), f"{fmt_srt(a)} --> {fmt_srt(b)}", "\n".join(wrap(txt, metrics) if metrics else [txt]), ""]
    (ROOT / "renders" / "el-precio-de-todo-ep01.srt").write_text("\n".join(srt))

    events = []
    for a, b, txt in cues:
        lines = wrap(txt, metrics)
        card, _ = plate(lines, metrics)
        body = "\\N".join(paint(l) for l in lines)
        events.append(f"Dialogue: 0,{fmt_ass(a)},{fmt_ass(b)},Plate,,0,0,0,,{card}")
        events.append(f"Dialogue: 1,{fmt_ass(a)},{fmt_ass(b)},Cap,,0,0,0,,{body}")

    (ROOT / "renders" / "el-precio-de-todo-ep01.ass").write_text(HEADER + "\n".join(events) + "\n")
    print(f"Cues: {len(cues)} -> renders/el-precio-de-todo-ep01.srt + .ass  (plate style)")


if __name__ == "__main__":
    main()
