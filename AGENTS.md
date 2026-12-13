# AGENTS.md

Instrucciones para cualquier agente que trabaje en este repositorio.

## Skills obligatorias

Antes de escribir, modificar o renderizar **cualquier** vídeo o composición de este repo,
carga las skills de [`.agents/skills/`](.agents/skills/README.md). No son opcionales.

| Paquete | Cuándo | Entrada |
|---|---|---|
| **cinematic-skills** (MIT) | **Siempre**, en la fase de guion y storyboard: encuadre, movimiento de cámara, ritmo de planos | [`shot-director`](.agents/skills/shot-director/SKILL.md) |
| **cinematic-skills** (MIT) | Cuando un plano sale de una imagen fija (parallax/profundidad) | [`still-to-film`](.agents/skills/still-to-film/SKILL.md) |
| **threejs-skills** (MIT) | Cuando la pieza lleva 3D real | [`threejs-fundamentals`](.agents/skills/threejs-fundamentals/SKILL.md) y la skill del tema |
| **webapp-testing** | Antes de cada render: comprobar la composición en un navegador | [`webapp-testing`](.agents/skills/webapp-testing/SKILL.md) |

Reglas:

1. **`shot-director` se lee antes de escribir el storyboard**, no después. El movimiento se
   decide en guion; el GSAP solo lo ejecuta.
2. **Nada de 3D improvisado:** `threejs-fundamentals` primero, luego la skill concreta
   (geometría, materiales, luces, shaders, postproceso, rendimiento).
3. **Nada se renderiza a ciegas:** `webapp-testing` o `npx hyperframes snapshot` antes de
   gastar un render completo. El render de 90 s tarda ~4,5 min.
4. El render de HyperFrames captura fotogramas con GL por **software**: aplica los límites
   de `threejs-performance` y no des por hecho que hay GPU.
5. Al actualizar una skill, anota el commit nuevo en
   [`.agents/skills/_meta/manifest.json`](.agents/skills/_meta/manifest.json).


## Regla de entrega (obligatoria)

**Un vídeo no está terminado hasta que es reproducible en cualquier reproductor.**
Comprobado a base de golpes: un máster en `H.264 High 4:4:4 Predictive` se ve
perfecto en VLC y **no abre en Windows Media Player** (`0x8004005`).

Antes de entregar, `ffprobe` tiene que decir exactamente:

| Campo | Valor obligatorio |
|---|---|
| perfil de vídeo | `High` |
| `pix_fmt` | `yuv420p` |
| `level` | `40` |
| audio | `aac`, 48 kHz |

```bash
bash scripts/make-delivery.sh entrada.mp4 salida.mp4   # convierte y valida
```

Se puede renderizar en 4:4:4 como **máster de archivo**, pero entonces hay que
generar además la copia de entrega. Nunca se entrega el 4:4:4.

## Entorno

- **Node.js 22+** (comprobado: v22.22.3, npm 10.9.8) y **FFmpeg/ffprobe** en `PATH`
  (instalados en `~/.local/bin`; si desaparecen, `bash scripts/install-ffmpeg.sh`).
- Verificación rápida de todo: `bash scripts/check-env.sh`.
- Chrome/Chromium para HyperFrames (`HYPERFRAMES_BROWSER_PATH` si no se detecta solo).
- Python 3.10+ solo para `still-to-film` y `webapp-testing`.

## Proyecto

Canal de economía en español de España. Cada episodio es una composición HyperFrames
autocontenida en `econ-channel/ep0N/`. Ver [`README.md`](README.md),
[`PIPELINE.md`](PIPELINE.md) y [`YOUTUBE-HYPERFRAMES-PLAYBOOK.md`](YOUTUBE-HYPERFRAMES-PLAYBOOK.md).
