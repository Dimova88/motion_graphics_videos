#!/usr/bin/env python3
"""EP01 — geography layer: a world map with the relevant country/place lit up.

Only appears when the VO names a country or a place. Every shot shows the same
framing (full world) so the viewer keeps their bearings, with the named region
filled in the film's coral and a pulsing locator dot on the exact spot
(Washington / Brussels / Madrid / Kyiv / Strait of Hormuz …).

The geometry is Natural Earth 110m (@world-atlas) projected equirectangular and
stored once in `assets/maps/regions.json`; `assets/maps/world.svg` is the muted
base silhouette loaded as an <img> (static asset, not inlined 35 times).
"""
import json, pathlib

ROOT = pathlib.Path("/home/user/motion_graphics_videos/econ-channel/ep01")
REG = json.loads((ROOT / "assets" / "maps" / "regions.json").read_text())
POI = REG["poiPx"]
DUR = {int(k): v for k, v in json.loads((ROOT / "durations.json").read_text()).items()}

# scene -> (caption chip, [region keys], [poi keys])
PLAN = {
    1:  ("EL MUNDO · TU NEVERA", [], []),
    6:  ("EE. UU. · LA CESTA", ["us"], ["washington"]),
    10: ("EE. UU. · LOS CHEQUES", ["us"], ["washington"]),
    11: ("EL ATASCO · PUERTOS", ["us", "nl"], ["washington", "brussels"]),
    12: ("FEB 2022 · LA INVASIÓN", ["ru", "ua"], ["moscow", "kyiv"]),
    13: ("JUN 2022 · DOS RÉCORDS", ["us", "es", "de", "fr", "it", "pt", "nl"], ["washington", "brussels"]),
    15: ("EE. UU. · LA FED", ["us"], ["washington"]),
    16: ("ZONA EURO · EL BCE", ["es", "de", "fr", "it", "pt", "nl"], ["brussels"]),
    21: ("2026 · EL ATAQUE", ["us", "il", "ir"], ["washington", "jerusalem", "tehran"]),
    22: ("EL PETRÓLEO · ORMUZ", ["ir"], ["hormuz"]),
    23: ("EL ESTRECHO DE ORMUZ", ["ir"], ["hormuz"]),
    24: ("LA ENERGÍA MANDA", ["ir", "us"], ["hormuz", "washington"]),
    26: ("ESPAÑA · EL IPC", ["es"], ["madrid"]),
}

CSS = """
    /* --- geography layer (geography.py) --- */
    /* the map opens the scene full-frame, then docks into the top-right corner
       while the copy comes in — so nothing is ever stacked on top of anything */
    .geo { position: absolute; left: 50%; top: 50%; width: 860px; height: 430px;
           margin-left: -430px; margin-top: -215px; transform-origin: 50% 50%; }
    .geo .base { width: 100%; display: block; opacity: 0.55; }
    .geo .ov { position: absolute; inset: 0; width: 100%; height: 100%; }
    .geo-fill { fill: #FF6B57; fill-opacity: 0.34; stroke: #FF6B57; stroke-width: 2.4;
                stroke-linejoin: round; }
    .geo-fill.euro { fill: #FFD84D; fill-opacity: 0.26; stroke: #FFD84D; }
    .geo-dot { fill: #FFD84D; stroke: #0B241F; stroke-width: 3; }
    .geo-pulse { fill: none; stroke: #FFD84D; stroke-width: 3; }
    .geo-inset { position: absolute; right: -26px; top: -92px; width: 250px; height: 126px;
                 border: 2px solid rgba(255,216,77,0.55); border-radius: 10px;
                 background: rgba(11,36,31,0.92); overflow: hidden; }
    .geo-inset svg { display: block; width: 100%; height: 100%; }
    .geo-link { fill: none; stroke: rgba(255,216,77,0.45); stroke-width: 2; stroke-dasharray: 6 6; }
    .geo-chip { position: absolute; left: 50%; transform: translateX(-50%); top: -30px;
                font-size: 15px; font-weight: 700; letter-spacing: 0.34em; text-transform: uppercase;
                color: rgba(237,230,211,0.62); white-space: nowrap; }
"""


# small places need a magnified inset to be visible on a world map
INSET = {
    "es": dict(view="-13 34 24 15", poi="madrid"),
    "nl": dict(view="1.5 48.6 9 7", poi="brussels"),
    "il": dict(view="32 28 14 11", poi="jerusalem"),
    "ir": dict(view="34 12 36 28", poi="hormuz"),
}


def inset(focus: str, n: int) -> str:
    spec = INSET[focus]
    dot = ""
    poi = spec.get("poi")
    if poi and poi in REG["poiGeo"]:
        x, y = REG["poiGeo"][poi]
        if focus == "nl":   # Brussels sits above the Low Countries: label, don't cover them
            dot = (f'<circle class="geo-pulse" id="s{n:02d}-ip" cx="{x}" cy="{y}" r="2.2" '
                   f'fill="none" stroke="#FFD84D" stroke-width="1.2"/>')
        else:
            dot = (f'<circle cx="{x}" cy="{y}" r="2.6" fill="#FFD84D" stroke="#0B241F" stroke-width="1.2"/>'
                   f'<circle class="geo-pulse" id="s{n:02d}-ip" cx="{x}" cy="{y}" r="3.4" '
                   f'fill="none" stroke="#FFD84D" stroke-width="1.4"/>')
    # explicit attributes: SVG presentation attributes beat any inherited CSS,
    # and a thumbnail this small needs a fatter stroke to read at all
    fills = (f'<path d="{REG["geo"][focus]}" fill="#FF6B57" fill-opacity="0.55" '
             f'stroke="#FF6B57" stroke-width="1.6" stroke-linejoin="round" vector-effect="non-scaling-stroke"/>')
    return (f'<div class="geo-inset" id="s{n:02d}-inset">'
            f'<svg viewBox="{spec["view"]}" preserveAspectRatio="xMidYMid meet">'
            f'{fills}{dot}</svg></div>')


def svg(n: int, regions, pois) -> str:
    fills = "".join(f'<path class="geo-fill" id="s{n:02d}-f{i}" d="{REG["px"][r]}"/>'
                    for i, r in enumerate(regions))
    dots = []
    for i, p in enumerate(pois):
        x, y = POI[p]
        dots.append(f'<circle class="geo-pulse" id="s{n:02d}-p{i}" cx="{x}" cy="{y}" r="8"/>')
        dots.append(f'<circle class="geo-dot" id="s{n:02d}-d{i}" cx="{x}" cy="{y}" r="7"/>')
    focus = next((r for r in regions if r in INSET), None) \
            or next((p for p in pois if p in INSET), None)
    extra = inset(focus, n) if focus else ""
    return (f'<div class="geo" id="s{n:02d}-geo">'
            f'<img class="base" src="./assets/maps/world.svg" alt="">'
            f'<svg class="ov" viewBox="0 0 1000 500" preserveAspectRatio="xMidYMid meet">'
            f'{fills}{"".join(dots)}</svg>{extra}</div>')


def inject(path: pathlib.Path):
    n = int(path.name[:2])
    if n not in PLAN:
        return False
    src = path.read_text()
    for pat in (r"\n?\s*<!--geo-->.*?<!--/geo-->",
                r"\n\s*<!--geo-css-->.*?<!--/geo-css-->",
                r"\n\s*<!--geo-gsap-->.*?<!--/geo-gsap-->"):
        import re
        src = re.sub(pat, "", src, flags=re.S)

    chip, regions, pois = PLAN[n]
    focus = next((r for r in regions if r in INSET), None) \
            or next((p for p in pois if p in INSET), None)
    block = (f'<!--geo-->{svg(n, regions, pois)}<!--/geo-->')
    head = '<!--geo-css--><style id="geo-css">' + CSS + "    </style><!--/geo-css-->"
    src = src.replace("  </style>", "  </style>\n  " + head, 1)

    # the map is a sibling of .stack (never a flex item) and opens the scene
    # the map goes right after </div> that closes .stack, before <audio>/<script>
    m = re.search(r"\n    </div>(\s*\n\s*(?:<audio|<script|</template>))", src)
    assert m, path.name
    src = src[:m.start(1)] + "\n    " + block + src[m.start(1):]
    # hide the copy until the map has docked
    src = src.replace(".stack {", ".stack { opacity: 0;", 1) if ".stack { opacity: 0;" not in src else src

    dur = DUR.get(n, 12.0)
    dock = round(min(4.4, max(2.6, dur * 0.30)), 2)
    tweens = [f'    tl.fromTo("#s{n:02d}-geo", {{ opacity: 0, scale: 0.94 }}, '
              f'{{ opacity: 1, scale: 1, duration: 0.5, ease: "power2.out" }}, 0.2);',
              f'    tl.to("#s{n:02d}-geo", {{ scale: 0.40, x: 700, y: -398, duration: 0.75, '
              f'ease: "power3.inOut" }}, {dock});',
              f'    tl.to("#s{n:02d}-inset", {{ opacity: 0, duration: 0.3 }}, {dock});',
              f'    tl.fromTo(".stack", {{ opacity: 0 }}, '
              f'{{ opacity: 1, duration: 0.4 }}, {dock + 0.55});']
    for i, _ in enumerate(regions):
        tweens.append(f'    tl.fromTo("#s{n:02d}-f{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, '
                      f'{0.75 + i * 0.12:.2f});')
    for i, _ in enumerate(pois):
        tweens.append(f'    tl.fromTo("#s{n:02d}-d{i}", {{ opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }}, '
                      f'{{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }}, {1.0 + i * 0.15:.2f});')
        tweens.append(f'    tl.fromTo("#s{n:02d}-p{i}", {{ opacity: 0.85, scale: 0.5, transformOrigin: "50% 50%" }}, '
                      f'{{ opacity: 0, scale: 2.6, duration: 1.6, repeat: 2, ease: "power1.out" }}, {1.2 + i * 0.15:.2f});')
    if focus:
        tweens.append(f'    tl.fromTo("#s{n:02d}-inset", {{ opacity: 0, y: -10 }}, '
                      f'{{ opacity: 1, y: 0, duration: 0.5, ease: "power2.out" }}, 1.1);')
        tweens.append(f'    tl.fromTo("#s{n:02d}-ip", {{ opacity: 0.9, scale: 0.4, transformOrigin: "50% 50%" }}, '
                      f'{{ opacity: 0, scale: 2.4, duration: 1.5, repeat: 2, ease: "power1.out" }}, 1.4);')
    gsap = "    <!--geo-gsap-->\n" + "\n".join(tweens) + "\n    <!--/geo-gsap-->"
    src = src.replace("    window.__timelines[", gsap + "\n    window.__timelines[", 1)
    path.write_text(src)
    return True


def main():
    done = []
    for p in sorted((ROOT / "compositions-v2").glob("*.html")):
        if inject(p):
            done.append(p.name)
    print(f"World map injected in {len(done)} scenes")
    for d in done:
        print("  ", d)

    # --- guard: every scene must keep a valid <audio id="sNN-vo"> element -----
    # a malformed tag (e.g. "<audioid=...") is silently ignored by the renderer,
    # which leaves that whole scene without narration.
    broken = []
    for i in range(1, 37):
        cands = sorted((ROOT / "compositions-v2").glob(f"{i:02d}-*.html"))
        if not cands:
            broken.append(f"{i:02d}: scene file missing")
            continue
        src = cands[0].read_text()
        if f'<audio id="s{i:02d}-vo"' not in src:
            broken.append(f"{i:02d}: no valid <audio id=...> for the voice-over")
        if "<audioid" in src:
            broken.append(f"{i:02d}: malformed <audioid tag")
    if broken:
        raise SystemExit("AUDIO GUARD FAILED:\n  " + "\n  ".join(broken))
    print("Audio guard OK: 36/36 scenes carry a valid voice-over element")


if __name__ == "__main__":
    main()
