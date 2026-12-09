#!/usr/bin/env python3
"""build.py — monta el EP02 a partir de la voz real.

Lee los clips de assets/voice/, mide su duración exacta y escribe:
  · assets/timing.js      → window.__TIMING  (duración de cada escena)
  · durations.json        → la misma tabla, legible
  · renders/ep02.srt      → subtítulos sidecar
  · renders/ep02.ass      → subtítulos para quemar (estilo de la casa)
  · assets/voice-mix.wav  → mezcla de la narración en la línea de tiempo

Los cortes entre escenas son contiguos: cada escena dura su clip + un pequeño
respiro. Nunca hay silencio: el respiro lo ocupa el final de la propia voz.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FF = "/home/user/.local/bin/ffmpeg"
VOICE = ROOT / "assets/voice"
RENDERS = ROOT / "renders"
HOLD = 0.55          # respiro entre escenas
HOLD_LAST = 0.90

# Texto de cada toma: debe coincidir palabra por palabra con lo narrado.
LINES = {
 1: "Veinte de febrero de dos mil veintiséis. El Tribunal Supremo de Estados Unidos tumba los aranceles. Seis votos contra tres. Los importadores celebran. Y tu aceite de oliva sigue igual de caro.",
 2: "Si los aranceles eran ilegales, ¿por qué sigues pagándolos?",
 3: "Hoy no te voy a contar una teoría. Voy a seguir el rastro de tu dinero. Paso a paso. Y al final vas a saber exactamente quién se lo quedó.",
 4: "Primero, una trampa de vocabulario. Cuando oyes arancel, piensas en un impuesto al producto extranjero. Como si lo pagara el otro.",
 5: "No funciona así. El arancel lo paga quien lo mete en el país. En Estados Unidos, el importador. La aduana no llama a China. Llama a la empresa que está aquí.",
 6: "Y esa empresa tiene tres salidas. Baja su margen. Se lo pide al proveedor. O te lo pone en la etiqueta. Adivina cuál es la más fácil.",
 7: "Instituto Kiel. Veinticinco millones de envíos. Casi cuatro billones en importaciones. Noventa y seis por ciento de la carga la pagaron importadores y consumidores estadounidenses. Los exportadores extranjeros, cuatro por ciento.",
 8: "La Reserva Federal de Nueva York lo mide distinto y llega al mismo sitio. Los precios de importación se mueven casi uno a uno con el arancel. Los extranjeros absorbieron en torno al diez por ciento. El resto lo pagó América.",
 9: "Harvard. Trescientos cincuenta y nueve mil productos, precio a precio, cinco grandes cadenas. Los bienes importados subieron un seis por ciento más de lo que habrían subido sin aranceles. Los nacionales, un tres con seis. El arancel contagia a lo de aquí.",
 10: "Y aquí está la parte que casi nadie cuenta. El arancel no sube el precio. Sube el coste. Y el precio lo pone después un señor con un bolígrafo y una hoja de márgenes.",
 11: "Una botella que entra a cuatro dólares con setenta y seis. Arancel del veinticinco por ciento: un dólar con diecinueve para el Estado. Pero el precio en tienda subió un dólar con cincuenta y nueve. El consumidor pagó el ciento treinta y cuatro por ciento del arancel. El resto se lo quedaron los intermediarios.",
 12: "Un pistón de motor puede cruzar la frontera entre Estados Unidos, Canadá y México hasta ocho veces. Ocho aranceles. Un solo pistón. Al final lo pagas tú, en el concesionario.",
 13: "Ocho de cada diez aguacates que se comen en Estados Unidos vienen de México. No hay sustituto rápido. No hay fábrica de aguacates en Ohio. Cuando no hay alternativa, el arancel se paga entero.",
 14: "Doscientos mil millones de dólares en ingresos aduaneros en un año. Los mismos que Kiel describe como extraídos de empresas y hogares estadounidenses. Y entre mil seiscientos y dos mil dólares al año por familia. Un impuesto. Con otro nombre.",
 15: "Y entonces llegó febrero. El Tribunal Supremo dijo: esto no se puede hacer así. La aduana dejó de cobrar. Y todos esperaban la bajada de precios.",
 16: "La bajada no llegó. Los precios no bajan cuando cae un impuesto. Se quedan donde estaban. Baja la velocidad a la que suben. Eso es todo.",
 17: "Piensa como la empresa. Subí el precio hace un año. Nadie se quejó. Vendí igual. ¿Por qué lo bajaría ahora? La competencia no me obliga. Así que no lo bajo. Y punto.",
 18: "¿Y el dinero de los aranceles ilegales? Se devuelve. Pero a quien lo pagó en aduana. Al importador. Tú no tienes número de aduana. Tú no cobras.",
 19: "Y sin aranceles no se quedó el mundo. En julio de dos mil veintiséis entraron otros, con otra ley. Sección trescientos uno, sesenta economías, diez o doce con cinco por ciento. Y siguen los del acero, el aluminio y los coches.",
 20: "España vendió a Estados Unidos un ocho por ciento menos en dos mil veinticinco. Mil ochocientos millones de euros que no entraron. Y el aceite de oliva: veintidós por ciento menos.",
 21: "Estados Unidos es el segundo comprador mundial de aceite de oliva español. Y le puso un quince por ciento. La Comisión Europea pidió en julio que lo quitara. Sin respuesta. Mientras, el precio en tu supermercado no bajó ni un céntimo.",
 22: "Aquí está la trampa final. El arancel es plano: quince por ciento para todos. El daño no. La familia que gasta el cuarenta por ciento de su sueldo en comida y gasolina paga el mismo arancel que un millonario. Pero le duele ocho veces más.",
 23: "Así que la próxima vez que oigas que un país paga los aranceles, mira la etiqueta de precio. Ahí está la respuesta. Siempre estuvo ahí.",
 24: "Tres cosas para llevarte. Uno: el arancel lo cobra la aduana, lo paga el importador y lo acabas pagando tú. Dos: cuando un impuesto desaparece, el precio no vuelve. Tres: si no hay sustituto, no hay negociación.",
 25: "Esto era El Precio de Todo. Si te ha servido, suscríbete. El próximo episodio: por qué tu banco gana más cuando los tipos suben, y tú no.",
}
N = len(LINES)


def dur(path: Path) -> float:
    out = subprocess.run([FF, "-i", str(path)], stderr=subprocess.PIPE).stderr.decode()
    m = re.search(r"Duration:\s*(\d+):(\d+):([\d.]+)", out)
    if not m:
        raise SystemExit(f"no puedo leer la duración de {path}")
    h, mi, s = m.groups()
    return int(h) * 3600 + int(mi) * 60 + float(s)


# ---------------------------------------------------------------- cue text
def split_cues(text: str, n_parts: int):
    """Parte una línea en trozos por frase, agrupando hasta n_parts."""
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", text) if p.strip()]
    if len(parts) <= n_parts:
        return parts
    # agrupa frases cortas para no pasar de n_parts
    out, buf = [], ""
    per = len(parts) / n_parts
    acc = 0.0
    for p in parts:
        buf = (buf + " " + p).strip()
        acc += 1
        if acc >= per and len(out) < n_parts - 1:
            out.append(buf)
            buf, acc = "", 0.0
    if buf:
        out.append(buf)
    return out


def wrap(s: str, width: int = 52):
    words, lines, cur = s.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 <= width:
            cur = (cur + " " + w).strip()
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def _rebalance(chunk: str, limit: int):
    """Parte un trozo demasiado largo en dos por la coma o el punto más cercano."""
    if len(chunk) <= limit:
        return [chunk]
    mid = len(chunk) // 2
    best, best_d = None, 10 ** 6
    for m in re.finditer(r"[,;:.!?]\s", chunk):
        d = abs(m.end() - mid)
        if d < best_d:
            best, best_d = m.end(), d
    if best is None:
        sp = chunk.rfind(" ", 0, limit)
        best = sp if sp > 0 else limit
    out = [chunk[:best].strip(), chunk[best:].strip()]
    return [c for c in out if c]


def srt_ts(t: float) -> str:
    h = int(t // 3600); m = int((t % 3600) // 60); s = int(t % 60); ms = int(round((t - int(t)) * 1000))
    if ms == 1000:
        s += 1; ms = 0
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def ass_ts(t: float) -> str:
    h = int(t // 3600); m = int((t % 3600) // 60); s = int(t % 60); cs = int(round((t - int(t)) * 100))
    if cs == 100:
        s += 1; cs = 0
    return f"{h:d}:{m:02d}:{s:02d}.{cs:02d}"


# ------------------------------------------------------------------- main
def main():
    import sys as _s
    final = "--final" in _s.argv
    missing = [i for i in range(1, N + 1) if not (VOICE / f"{i:02d}.mp3").exists()]
    if missing:
        msg = "FALTAN TOMAS: " + ", ".join(f"{m:02d}" for m in missing)
        if final:
            print(msg); return 1
        print(msg, "· modo parcial (duraciones estimadas por longitud del texto)")

    def est(i):
        # ~15,5 caracteres por segundo con la narradora de la casa
        return max(4.0, len(LINES[i]) / 15.5)

    durs = {i: (dur(VOICE / f"{i:02d}.mp3") if i not in missing else est(i))
            for i in range(1, N + 1)}

    starts, t = {}, 0.0
    for i in range(1, N + 1):
        starts[i] = t
        t += durs[i] + (HOLD_LAST if i == N else HOLD)
    total = t

    # ---- timing.js ----
    timing = {f"s{i:02d}": round(durs[i] + (HOLD_LAST if i == N else HOLD), 3) for i in range(1, N + 1)}
    (ROOT / "assets/timing.js").write_text(
        "window.__TIMING = " + json.dumps(timing, indent=2) + ";\n", encoding="utf-8")

    # ---- durations.json ----
    (ROOT / "durations.json").write_text(
        json.dumps({str(k): round(v, 3) for k, v in durs.items()}, indent=2), encoding="utf-8")

    # ---- subtítulos ----
    RENDERS.mkdir(exist_ok=True)
    cues = []
    for i in range(1, N + 1):
        # una toma de más de 10 s se parte en 2-3 tarjetas para que se lea
        # 1 tarjeta cada ~7 s de voz; nunca más de 3
        n_parts = max(1, min(3, round(durs[i] / 7)))
        chunks = split_cues(LINES[i], n_parts)
        # ninguna tarjeta debe pasar de 3 líneas de 52 caracteres
        chunks = [c for ch in chunks for c in _rebalance(ch, 3 * 52)]
        # reparte el tiempo por número de caracteres
        tot_chars = sum(len(c) for c in chunks)
        tt = starts[i] + 0.12
        span = durs[i] - 0.24
        for c in chunks:
            share = len(c) / tot_chars * span
            cues.append((tt, tt + share - 0.04, c))
            tt += share

    with open(RENDERS / "ep02.srt", "w", encoding="utf-8") as f:
        for k, (a, b, c) in enumerate(cues, 1):
            f.write(f"{k}\n{srt_ts(a)} --> {srt_ts(b)}\n")
            for line in wrap(c):
                f.write(line + "\n")
            f.write("\n")

    # ASS con el estilo de la casa: placa verde-tarjeta, Archivo Bold 44,
    # crema, cifras en amarillo. Se quema con ffmpeg (libass).
    header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Casa,Archivo,46,&H00D3E6ED,&H00D3E6ED,&H002F3816,&H002F3816,-1,0,0,0,100,100,0.5,0,1,26,0,2,60,60,52,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    def highlight(s: str) -> str:
        # cifras y porcentajes en amarillo tiza
        return re.sub(r"(\d[\d.,]*\s?%?|\bpor ciento\b)",
                      r"{\\c&H4DD8FF&}\1{\\c&H00D3E6ED&}", s)

    with open(RENDERS / "ep02.ass", "w", encoding="utf-8") as f:
        f.write(header)
        for a, b, c in cues:
            txt = "\\N".join(wrap(c, 52))
            f.write(f"Dialogue: 0,{ass_ts(a)},{ass_ts(b)},Casa,,0,0,0,,{highlight(txt)}\n")

    # ---- mezcla de voz ----
    # amix se atraganta con muchas entradas: mezclamos por tramos de 6 y
    # volcamos cada mezcla a un WAV intermedio; al final se suman los tramos.
    import tempfile, os
    present = [i for i in range(1, N + 1) if i not in missing]
    if not present:
        print("sin voz todavía: no hay mezcla"); return 0

    tmp = Path(tempfile.mkdtemp(prefix="ep02mix-"))
    partials = []
    CH = 6
    for b in range(0, len(present), CH):
        chunk = present[b:b + CH]
        a = [FF, "-hide_banner", "-loglevel", "error", "-y"]
        f, m = [], ""
        for k, i in enumerate(chunk):
            a += ["-i", str(VOICE / f"{i:02d}.mp3")]
            d = int(round(starts[i] * 1000))
            f.append(f"[{k}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,adelay={d}|{d}[a{k}]")
            m += f"[a{k}]"
        out = tmp / f"part{b//CH}.wav"
        a += ["-filter_complex",
              ";".join(f) + f";{m}amix=inputs={len(chunk)}:normalize=0:dropout_transition=0,"
              f"apad=whole_dur={total:.3f},atrim=0:{total:.3f}[o]",
              "-map", "[o]", "-ar", "48000", "-ac", "2", str(out)]
        subprocess.run(a, check=True)
        partials.append(out)

    if len(partials) == 1:
        subprocess.run([FF, "-hide_banner", "-loglevel", "error", "-y", "-i", str(partials[0]),
                        "-af", f"apad=whole_dur={total:.3f},atrim=0:{total:.3f}",
                        "-ar", "48000", "-ac", "2", str(ROOT / "assets/voice-mix.wav")], check=True)
    else:
        a = [FF, "-hide_banner", "-loglevel", "error", "-y"]
        for pth in partials:
            a += ["-i", str(pth)]
        f = "".join(f"[{k}:a]aformat=sample_fmts=fltp:channel_layouts=stereo[p{k}];" for k in range(len(partials)))
        m = "".join(f"[p{k}]" for k in range(len(partials)))
        f += (f"{m}amix=inputs={len(partials)}:normalize=0:dropout_transition=0,"
              f"apad=whole_dur={total:.3f},atrim=0:{total:.3f}[o]")
        a += ["-filter_complex", f, "-map", "[o]", "-ar", "48000", "-ac", "2",
              str(ROOT / "assets/voice-mix.wav")]
        subprocess.run(a, check=True)

    print(f"EP02 · {N} escenas · {total:.1f}s = {total/60:.2f} min")
    for i in range(1, N + 1):
        print(f"  {i:02d}  start {starts[i]:7.2f}  voz {durs[i]:6.2f}  escena {timing[f's{i:02d}']:6.2f}")
    print(f"subtítulos: {len(cues)} tarjetas")
    return 0


if __name__ == "__main__":
    sys.exit(main())
