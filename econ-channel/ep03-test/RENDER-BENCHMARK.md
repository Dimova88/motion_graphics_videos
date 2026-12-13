# Qué cambia la v4 y cuánto cuesta

Medido en el mismo sandbox (2 vCPU, 3,8 GB RAM, **sin GPU**), con Chromium 158
headless, ffmpeg 9.0.2 y HyperFrames 0.10.29.

## El resultado

| | v3 (entregada) | v4 |
|---|---|---|
| Duración | 89,37 s | 89,37 s |
| Peso | 18,2 MB | **25,3 MB** |
| Bitrate | 1,63 Mb/s | **2,26 Mb/s** |
| Croma | yuv420p (4:2:0) | yuv444p (4:4:4) en el máster |
| Perfil H.264 | High | High 4:4:4 Predictive → **High en la entrega** |
| Silencios >0,8 s a −50 dB | 0 | **0** |
| Silencios >0,35 s | 1 (fundido final) | **0** |
| Loudness | −16,3 LUFS | −16,3 LUFS |
| **Tiempo de render** | **4m26s** | **21m32s** |

El audio es idéntico: mismas diez tomas, mismo timing, mismo mezclado. Lo que
cambia es la imagen.

## Qué se hizo con las skills

**`shot-director`** (paso 3 obligatorio) → [`SHOT-LIST-v4.md`](SHOT-LIST-v4.md).
Diez planos con las seis capas, un movimiento principal cada uno, y la revisión
contra `references/review.md`. De ahí salieron dos decisiones que la v3 no tenía:

- **Cuatro planos estáticos** (2, 5, 8, 10) frente a «todo se mueve». El 5 se
  sostiene 5,2 s antes de que entre la línea roja: es la pausa larga antes del giro.
- **Ningún plano mezcla zoom y desplazamiento.** El 4 es pedestal (la cámara sube
  con la pila), no zoom. El 1 y el 6 son push del 2-4 %. El 9 es pull.

**`threejs-performance`** («Measure First») → medir antes de optimizar. Los números
están abajo y cambiaron el diagnóstico por completo.

## La dirección de fotografía (lo que se ve)

Antes: fondo plano de un color y figuras encima. Ahora, en
[`compositions/_look-v4.css`](compositions/_look-v4.css):

1. **Una sola fuente de luz**, arriba a la izquierda, en las diez escenas. La sombra
   cae siempre hacia abajo-derecha (`#root::before` con dos radial-gradients).
2. **El papel es una hoja, no un rectángulo**: sombra en tres capas (contacto, medio
   y ambiental) y un borde de 1 px de luz en el lado que da a la fuente.
3. **Nada de grano.** Se probó (`feTurbulence` con `mix-blend-mode: overlay`) y se
   descartó: a 1080p sobre GL por software degradaba la tipografía pequeña de forma
   visible. Está documentado aquí para no repetirlo.
4. **Nada de degradados de texto.** El `background-clip: text` se rompe con los
   tweens de opacidad de GSAP (dejaba el número fantasma). También descartado.

El branding no se tocó: mismos `#0F2E29`, `#EDE6D3`, `#FFD84D`, `#FF6B57`, `#7E968F`,
mismas Anton / Archivo / Archivo Black.

## Por qué el render pasó de 4m26s a 21m32s

Desglose medido, no estimado:

| Componente | v3 | v4 | Por qué |
|---|---|---|---|
| Captura | 4m19s | **18m28s** | La viñeta es un `radial-gradient` a pantalla completa que se **repinta en cada fotograma**. Con GL por software eso se paga entero. |
| Encode | (incluido) | **2m57s** | 4:4:4 codifica el triple de muestras de color que 4:2:0, y el bitrate sube un 39 %. |

**La viñeta es el 85 % del sobrecoste.** El 4:4:4 solo, sin la luz, costaba ~2m de
encode extra; el resto es la luz repintándose 2.681 veces.

### Lo que se probó y NO funcionó

Medido con `hyperframes render --start X --end Y` sobre el mismo tramo:

| Palanca | Resultado |
|---|---|
| `--workers 2` | **8,6 s vs 8,2 s** por segundo de vídeo. Sin ganancia: 2 núcleos, 2 Chrome compitiendo. |
| `--experimental-fast-capture` | No engancha. Requiere macOS + GPU por hardware (exige `drawElementImage`). |
| Codificar más rápido | El encode ya solo era 1,5 % del tiempo en la v3. No es el cuello. |
| Menos nodos en el DOM | Irrelevante: s08 (dos bloques) y s07 (1.800 puntos) tardaban lo mismo. |

**El suelo teórico:** una captura de 1920×1080 en blanco con este Chrome cuesta
**50 ms**. La composición real costaba ~107 ms. Los ~57 ms de diferencia son el
contenido, y ahí estaba la viñeta.

## 4:4:4: la decisión que hubo que revertir

Se renderizó en 4:4:4 porque el texto fino amarillo sobre verde es justo el caso
que sufre con 4:2:0. Y es cierto: el PSNR contra un 4:2:0 del mismo contenido lo
confirma. **Pero el fichero no abría en Windows Media Player** (`0x8004005`).

El 4:4:4 no es «mejor calidad» en abstracto: es un perfil que muchos
decodificadores de hardware y software simplemente no implementan. Para una
pieza que se entrega a un cliente o se sube a YouTube, es un fallo, no una
mejora.

La solución no es renunciar a él, es **separar los dos ficheros**:

- **Máster** en 4:4:4, para archivo y regradado.
- **Entrega** convertida a High/yuv420p en 74 s, con PSNR 50,2 dB (invisible).

Y para los renders futuros: `--chroma-subsampling=420` ya da High/yuv420p de
origen, así que el comando por defecto del proyecto es ese.

## Recomendación

- **Para entregar rápido:** la v3 (4m26s) es la opción correcta. Su imagen ya era
  buena; le falta solo el volumen del papel y la luz direccional.
- **Para una pieza que tenga que destacar:** la v4, pero **solo con el 4:4:4 y sin
  la viñeta a pantalla completa**. Eso debería quedar en ~7-8 minutos. La viñeta se
  puede sustituir por una imagen de fondo fija (un PNG de 1920×1080 con la luz ya
  pintada), que se pinta una vez y no se recalcula por fotograma. **No se ha probado
  todavía**: es el siguiente paso obvio.
- **Lo que no hay que hacer:** subir `--workers` (no hay núcleos) ni esperar que
  `fast-capture` ayude (no hay GPU).

## Nota sobre 8 minutos

A 4,8× tiempo real, un capítulo de 8 minutos con este look serían **~38 minutos de
render**. Con la v3, ~24. Si el look v4 se queda, la viñeta tiene que salir del
bucle de repintado antes de escalar a formato largo.
