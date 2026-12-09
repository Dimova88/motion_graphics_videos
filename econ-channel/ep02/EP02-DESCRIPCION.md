# EP02 — Ficha del episodio

| Campo | Valor |
|---|---|
| Serie | El Precio de Todo |
| Episodio | 02 |
| Título de trabajo | El impuesto que ya pagaste |
| Subtítulo | ¿Quién paga de verdad los aranceles? |
| Duración objetivo | 8:00 ± 40 s |
| Formato | 1920×1080 · 30 fps · H.264 + AAC |
| Escenas | 25 |
| Voz | `voice-08` (es-ES, entretenimiento) — misma familia que el EP01 |
| Idioma | Español (España) |
| Audiencia | España |
| Fecha de cierre de datos | 2026-11-09 |

## Qué cuenta

El 20 de febrero de 2026 el Tribunal Supremo de EE.UU. tumbó los aranceles
IEEPA por 6 votos contra 3. La aduana dejó de cobrarlos el 24 de febrero.
Los importadores pidieron el reembolso. Y los precios en tienda no bajaron.

El episodio sigue el rastro de ese dinero en cinco actos:

1. **El mecanismo** — quién firma el cheque en aduana y por qué no es el exportador.
2. **La evidencia** — Kiel (96%), la Fed de Nueva York (≈90%), Harvard (359.104 productos).
3. **La amplificación** — la botella de 4,76 $ que acaba costando el 134% del arancel; el pistón que cruza ocho fronteras.
4. **La sentencia** — cae el arancel, no baja el precio. El reembolso va al importador.
5. **El régimen nuevo y España** — Sección 301 desde julio; −8% de exportaciones españolas; aceite de oliva −22,1%.

## Continuidad con el EP01

El EP01 cerraba con los precios altos por la tercera ola de inflación.
El EP02 responde a la pregunta que el EP01 dejó abierta en su outro:
**quién paga realmente un arancel**. El EP03 (anunciado en la outro) va sobre
por qué el banco gana cuando suben los tipos.

## Archivos

| Archivo | Contenido |
|---|---|
| `EP02-RESEARCH.md` | Fact pack: 40 datos con fuente + lo que NO se puede afirmar |
| `EP02-VO-SCRIPT.md` | Guion de las 25 tomas |
| `EP02-SEO-YOUTUBE.md` | Título, descripción, capítulos, miniatura |
| `index.html` | Las 25 escenas + motor de búsqueda de fotogramas |
| `build.py` | Mide la voz, escribe timing/subs/mezcla |
| `src/render_episode.cjs` | Render a MP4 con Chromium + ffmpeg |
| `deliver.sh` | Entrega dual: con subtítulos quemados y limpia |
| `assets/voice/` | Las 25 tomas de voz |
| `renders/` | MP4 + SRT + ASS |

## Comandos

```bash
# 1. montar (mide la voz y escribe timing, subtítulos y mezcla)
cd econ-channel/ep02 && python3 build.py

# 2. render (≈1 h para 8 min a 30 fps)
LD_LIBRARY_PATH=/tmp/al2023/lib:/tmp \
  node src/render_episode.cjs --out renders/ep02-master.mp4 --fps 30 --crf 19

# 3. entrega dual
./deliver.sh renders/ep02-master.mp4
```
