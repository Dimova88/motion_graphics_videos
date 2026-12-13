# Skills obligatorias

Estas skills están **vendorizadas en el repositorio** (`.agents/skills/`) y son de uso
**obligatorio en todos los vídeos** que se produzcan aquí. Copiar el contenido al repo —en
lugar de depender de una instalación global o de la red— hace que la producción sea
reproducible y que el contrato viaje con el código.

Instaladas el **2026-11-09**. Procedencia exacta, commits, licencias y dependencias en
[`_meta/manifest.json`](_meta/manifest.json).

## Orden de lectura

**Antes de escribir o modificar cualquier composición**, lee la skill que corresponda:

| Si vas a… | Lee primero |
|---|---|
| Crear/editar/renderizar un vídeo (HyperFrames) | `/hyperframes` (skill del CLI) **y** `shot-director` |
| Decidir encuadres, movimientos de cámara, ritmo de planos | [`shot-director`](shot-director/SKILL.md) |
| Animar una imagen fija con parallax/profundidad | [`still-to-film`](still-to-film/SKILL.md) |
| Meter 3D real (escena, malla, material, luz) | [`threejs-fundamentals`](threejs-fundamentals/SKILL.md) → la skill concreta |
| Sombras, luces, HDR | [`threejs-lighting`](threejs-lighting/SKILL.md) |
| Postproceso (bloom, DOF, grano) | [`threejs-postprocessing`](threejs-postprocessing/SKILL.md) |
| Shaders propios / GLSL | [`threejs-shaders`](threejs-shaders/SKILL.md) |
| Que vaya fluido a 1080p30 | [`threejs-performance`](threejs-performance/SKILL.md) |
| Probar la página/composición en un navegador | [`webapp-testing`](webapp-testing/SKILL.md) |

## Paquetes

### Three.js — `cloudai-x/threejs-skills` (MIT)

Escena y render 3D sobre WebGL o WebGPU: fundamentos, geometría, materiales, texturas,
luces, loaders, pipeline de assets (glTF/Draco/KTX2), animación (keyframes, esqueleto,
morph), interacción, postproceso, shaders y rendimiento, más el puente a React Three Fiber.

**Uso aquí:** las escenas 3D dentro de HyperFrames (objetos que giran, profundidad real,
tipografía extruida) y como referencia de rendimiento cuando la composición va justa de
tiempo de captura. Ojo: el render de HyperFrames es por captura de fotogramas con GL por
software, así que hay que respetar los límites de `threejs-performance` y no asumir GPU.

### Cinematografía — `AustinZ21/cinematic-skills` (MIT)

- **`shot-director`** — lenguaje de cámara y planificación: 22 movimientos con ejemplos,
  parejas que se confunden entre sí (paneo vs travelling, zoom vs dolly), hojas de estilo
  por sensación y por tarea, plantillas y lista de fallos. Independiente de la herramienta
  (HyperFrames, Blender, Remotion…).
- **`still-to-film`** — convierte imágenes fijas en cine: 4× de resolución, mapa de
  profundidad monocular, cámara WebGL con parallax y motion blur, movimiento dentro del
  plano, inserts CG en Blender y acabado/QA. Trae plantilla HyperFrames en
  `templates/depth-shot/`.

**Uso aquí:** `shot-director` entra en la fase de storyboard de **cada** episodio (decidir
el movimiento antes de escribirlo en GSAP, no después). `still-to-film` es la vía para
planos de archivo o ilustraciones que no se pueden animar con CSS/GSAP.

### Pruebas de webapp — `anthropics/skills` → `webapp-testing`

Playwright en Python para abrir la composición en un navegador real, capturar pantalla y
leer la consola. Incluye `scripts/with_server.py` para levantar y tumbar servidores.

**Uso aquí:** depurar una composición antes de gastar 4 minutos de render (comprobar que
los timelines llegan a `window.__timelines`, que no hay errores de consola, que un elemento
está donde debe). Complementa —no sustituye— a `npx hyperframes snapshot`.

## Requisitos

| Qué | Estado |
|---|---|
| **Node.js 22+** | ✅ instalado en esta máquina: **v22.22.3** (npm 10.9.8) |
| **FFmpeg / ffprobe** en `PATH` | Necesario para render, audio y QA. No viene con Node. |
| **Python 3.10+** | Para `still-to-film` y `webapp-testing` |
| `numpy scipy pillow opencv-python` | Para los scripts de `still-to-film` |
| `torch transformers` | Solo para generar mapas de profundidad (`prep_plate.py`); GPU recomendada |
| `playwright` (Python) | Para `webapp-testing` |

```bash
# Node: comprobar versión (el repo exige 22+)
node -v && npm -v

# Python, si vas a usar still-to-film o webapp-testing
pip install numpy scipy pillow opencv-python playwright
python -m playwright install chromium
```


## Estado del entorno (comprobado el 2026-11-09)

Ejecuta `bash scripts/check-env.sh` para verlo en un segundo.

| Requisito | Estado | Nota |
|---|---|---|
| **Node.js 22+** | ✅ **v22.22.3** (npm 10.9.8) | Ya instalado. Cumple el requisito del repo (22+). |
| Python 3.10+ | ✅ 3.11 | — |
| **FFmpeg / ffprobe** | ❌ no están en `PATH` | **Bloquea cualquier render.** Hay que instalarlo (`apt install ffmpeg` o un binario estático) y volver a comprobar. |
| Chrome/Chromium | ❌ no detectado | HyperFrames lo necesita: define `HYPERFRAMES_BROWSER_PATH`. |
| `numpy scipy pillow opencv-python` | ❌ no instalados | Solo para `still-to-film`. |
| `playwright` (Python) | ⚠️ instalable, navegador **no** | El paquete instala bien (probado: 1.66.0) pero `playwright install chromium` falla: la red de este entorno bloquea el CDN. Con el navegador que ya use HyperFrames se puede apuntar Playwright a él con `channel`/`executable_path`. |

`nodejs.org` no hace falta visitarlo: Node **no se instala desde la web** en este entorno, ya
venía en la imagen. Y **`node_modules` no se versiona** (está en `.gitignore`): se reinstala con
`npm install` en cada episodio.

## Reglas

1. **Ningún vídeo se produce sin haber leído `shot-director`** en la fase de guion/storyboard.
2. **Ningún 3D se escribe a mano** sin `threejs-fundamentals` y la skill concreta del tema.
3. **Nada se renderiza a ciegas:** primero `webapp-testing` o `snapshot`, luego render.
4. Al actualizar una skill, **actualiza `_meta/manifest.json`** con el commit nuevo.

## Actualizar

```bash
# Ejemplo: refrescar threejs-skills
curl -sL https://codeload.github.com/cloudai-x/threejs-skills/tar.gz/refs/heads/main -o /tmp/t.tgz
tar xzf /tmp/t.tgz -C /tmp
rm -rf .agents/skills/threejs-*
cp -r /tmp/threejs-skills-main/skills/* .agents/skills/
```

Y anota el commit (`git ls-remote` o la API de GitHub) en `_meta/manifest.json`.
