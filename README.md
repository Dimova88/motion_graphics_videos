# motion_graphics_videos

Motion-graphics videos for an **economics-education YouTube channel**, built with [HyperFrames](https://github.com/heygen-com/hyperframes) (HTML + CSS + GSAP compositions rendered headlessly to MP4). Every video pairs verified real-world data with the strict dead-centre layout and sub-composition architecture in [PIPELINE.md](PIPELINE.md).

## Skills obligatorias

Toda pieza de este repositorio se produce con las skills de [`.agents/skills/`](.agents/skills/README.md).
Están **vendorizadas en el repo** (no instaladas globalmente) para que el contrato de
producción viaje con el código y el resultado sea reproducible.

| Paquete | Origen | Skills |
|---|---|---|
| Escena 3D | [`cloudai-x/threejs-skills`](https://github.com/cloudai-x/threejs-skills) (MIT) | fundamentos, geometría, materiales, texturas, luces, loaders, animación, interacción, postproceso, shaders, rendimiento, R3F |
| Cámara y planos | [`AustinZ21/cinematic-skills`](https://github.com/AustinZ21/cinematic-skills) (MIT) | `shot-director`, `still-to-film` |
| Pruebas en navegador | [`anthropics/skills`](https://github.com/anthropics/skills) → `webapp-testing` | `webapp-testing` |

**Regla de trabajo:** `shot-director` se lee *antes* de escribir el storyboard; el 3D no se
improvisa sin `threejs-fundamentals`; y nada se renderiza sin haberlo mirado antes en el
navegador. Detalle, commits y licencias en [`_meta/manifest.json`](.agents/skills/_meta/manifest.json).

Requisitos: **Node.js 22+** (comprobado: v22.22.3) y **FFmpeg + ffprobe** en `PATH`
(instalados en `~/.local/bin`; se recuperan con `bash scripts/install-ffmpeg.sh`). Python 3.10+
solo para `still-to-film` y `webapp-testing`. Comprueba el entorno con
`bash scripts/check-env.sh`.

## Vídeos

Cada episodio se entrega en dos versiones: con subtítulos quemados (la que se
sube a YouTube) y limpia (sin subtítulos, para reeditar o traducir).

### EP02 — «El impuesto que ya pagaste»

> ¿Quién paga de verdad un arancel: el importador, el exportador… o tú?

| Versión | Archivo | Duración |
|---|---|---|
| Con subtítulos | [`el-impuesto-que-ya-pagaste.mp4`](econ-channel/ep02/renders/el-impuesto-que-ya-pagaste.mp4) | 5:03 |
| Sin subtítulos | [`el-impuesto-que-ya-pagaste-sin-subs.mp4`](econ-channel/ep02/renders/el-impuesto-que-ya-pagaste-sin-subs.mp4) | 5:03 |

1920×1080 · 30 fps · H.264/AAC · −16,1 LUFS · 25 escenas

> ⚠️ **Versión de revisión.** Las escenas 19 a 25 van sin voz grabada: el cupo
> de generación de voz de la sesión se agotó tras la toma 18. El resto está
> completo. Al grabar las 7 que faltan, `build.py` recalcula tiempos,
> subtítulos y capítulos, y el episodio pasa a ≈8:00.

Material del episodio: [investigación con fuentes](econ-channel/ep02/EP02-RESEARCH.md) ·
[guion de VO](econ-channel/ep02/EP02-VO-SCRIPT.md) ·
[SEO y capítulos](econ-channel/ep02/EP02-SEO-YOUTUBE.md) ·
[miniatura](econ-channel/brand/thumbnail-ep02-1280x720.png)

### EP01 — «El precio de todo» (¿por qué todo está más caro?)

| Versión | Archivo | Duración |
|---|---|---|
| Con subtítulos | [`el-precio-de-todo-ep01.mp4`](econ-channel/ep01/renders/el-precio-de-todo-ep01.mp4) | 8:17 |
| Sin subtítulos | [`el-precio-de-todo-ep01-sin-subs.mp4`](econ-channel/ep01/renders/el-precio-de-todo-ep01-sin-subs.mp4) | 8:17 |

1920×1080 · 30 fps · H.264/AAC · −16,8 LUFS · 36 escenas ·
[subtítulos `.srt`](econ-channel/ep01/renders/el-precio-de-todo-ep01.srt)

## Cómo ver los vídeos en GitHub

Pulsa el enlace del `.mp4`: GitHub lo reproduce en el navegador. Para
descargarlo, usa el botón **Download** del visor o el icono ⬇ de la lista de
archivos. Si prefieres verlo en local:

```bash
git lfs version   # no se usa LFS: los MP4 están versionados tal cual
git clone https://github.com/Dimova88/motion_graphics_videos.git
open econ-channel/ep02/renders/el-impuesto-que-ya-pagaste.mp4
```

## Status

Channel pivot (2026-11-09): the previous F1 content was removed at the channel owner's direction; the repo is being rebuilt around economics explainers with current, sourced examples. See [CHECKPOINTS.md](CHECKPOINTS.md).

- Brand options and niche analysis: [`econ-channel/BRAND.md`](econ-channel/BRAND.md)
- Brand final: [`econ-channel/BRAND-FINAL.md`](econ-channel/BRAND-FINAL.md)

## Workflow

Each episode is a self-contained HyperFrames composition. You need Node.js 22+, FFmpeg on `PATH`, and a Chrome/Chromium executable (set `HYPERFRAMES_BROWSER_PATH` if Chrome is not auto-detected):

```bash
cd <episode>
npx hyperframes lint      # validate the composition
npx hyperframes render     # writes renders/<name>.mp4
```

Fonts and tooling are vendored locally, so builds are deterministic and offline. See [PIPELINE.md](PIPELINE.md) for the full workflow and [YOUTUBE-HYPERFRAMES-PLAYBOOK.md](YOUTUBE-HYPERFRAMES-PLAYBOOK.md) for the long-form/VO research.

### Render de un episodio (pipeline propio)

El render real no usa `npx hyperframes`: hay un motor de dos fases reanudable
que captura PNG a disco y después codifica (evita el `EPIPE` de los pipes
largos hacia ffmpeg).

```bash
cd econ-channel/ep02
PYTHONPATH=<pylibs> python3 build.py --final       # timing, .srt, .ass, voice-mix.wav
node src/render_episode.cjs --out renders/ep02-master.mp4 --fps 30 --crf 19
node src/render_episode.cjs --encode-only          # reusa los PNG de /tmp/ep02-frames
./deliver.sh renders/ep02-master.mp4               # version con/sin subtítulos
```

Si cambia el timing hay que borrar `/tmp/ep02-frames` antes de volver a
capturar, porque los nombres de fotograma son posicionales.

## Notas sobre los MP4 en Git

Los renders pesan decenas de MB y `.gitignore` los excluye por defecto
(`econ-channel/*/renders/*.mp4`) para no engordar el repo en cada iteración.
Las **entregas finales** sí se versionan a propósito con `git add -f`, porque
GitHub las reproduce en el navegador y sirven como copia de seguridad del
master. Los intermedios (`ep02-master.mp4`) se quedan fuera.
