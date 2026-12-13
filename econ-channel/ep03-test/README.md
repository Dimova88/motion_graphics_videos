# EP03 — pieza de prueba con HyperFrames

Documental de **90 s** sobre un tema económico español vivo a 9 de diciembre de
2026: **la subida de las pensiones de 2027**. Es una pieza de prueba para
comparar el motor de HyperFrames con el pipeline propio de EP01/EP02, con la
forma y el ritmo que tendría un capítulo de 8 minutos.

- **Vídeo:** [`renders/tres-coma-cinco.mp4`](renders/tres-coma-cinco.mp4) — 1:29,4,
  1920×1080, 30 fps, −16,3 LUFS, 18 MB, **sin un solo silencio** (salvo el
  fundido final de 0,5 s).
- **Tesis:** «No es una promesa. Es una resta.»

## v4 — la misma pieza, con dirección de fotografía

La v4 no cambia el guion, ni la voz, ni el branding. Cambia **la luz**. Y está hecha
con las skills obligatorias del repositorio (ver [`../../AGENTS.md`](../../AGENTS.md)).

| | v3 | v4 |
|---|---|---|
| Vídeo | `renders/tres-coma-cinco.mp4` | [`renders/tres-coma-cinco-v4-entrega.mp4`](renders/tres-coma-cinco-v4-entrega.mp4) |
| Peso · bitrate | 18,2 MB · 1,63 Mb/s | 14,3 MB · 1,28 Mb/s |
| Croma | 4:2:0 | 4:2:0 (entrega) · 4:4:4 (máster) |
| Silencios | 0 | 0 |
| Loudness | −16,3 LUFS | −16,3 LUFS |
| Render | 4m26s | **21m32s** |


### Compatibilidad: el fallo que sí importa

El primer render de la v4 salió en **H.264 High 4:4:4 Predictive**. Se ve
perfecto en VLC y **no abre en Windows Media Player**: error `0x8004005,
unsupported encoding settings`. El perfil 4:4:4 no está en el decodificador de
Windows, y eso mata la pieza para cualquiera que la abra con doble clic.

**Regla, desde ahora:** un vídeo no está entregado hasta que `ffprobe` diga
`profile=High`, `pix_fmt=yuv420p`, `level=40` y audio AAC.

| Fichero | Perfil | Para qué |
|---|---|---|
| `tres-coma-cinco-v4-entrega.mp4` | High · yuv420p · L4.0 · AAC 48 kHz | **La que se entrega.** Abre en todo. |
| `tres-coma-cinco-v4.mp4` | High 4:4:4 Predictive | Máster de archivo. Solo para reeditar/regradar. |

La conversión cuesta **74 s** (no hay que re-renderizar los 21 min) y no pierde
calidad medible: **PSNR 50,2 dB** frente al máster, cuando por encima de 40 dB
la diferencia es invisible. El 4:4:4 solo guarda más resolución de color que un
reproductor normal ni siquiera usa.

```bash
npm run entrega          # convierte y VALIDA el perfil antes de dar el OK
npm run render           # renderiza ya en 420 (compatible de origen)
npm run render:master    # solo si hace falta el máster 4:4:4
```

**Las skills, aplicadas de verdad:**

- **`shot-director`** → [`SHOT-LIST-v4.md`](SHOT-LIST-v4.md), escrito *antes* de
  tocar el código: diez planos con las seis capas, un movimiento principal cada uno,
  y la revisión contra `references/review.md`. De ahí salen los cuatro planos
  estáticos (2, 5, 8, 10) y la pausa de 5,2 s antes del giro.
- **`threejs-performance`** → medir antes de optimizar. El benchmark completo está en
  [`RENDER-BENCHMARK.md`](RENDER-BENCHMARK.md), con lo que funcionó y **lo que no**.
- **`webapp-testing`** → no se pudo usar: Playwright no descarga navegador en esta
  red. Se sustituyó por `npx hyperframes snapshot`, que mira los mismos fotogramas.

**Lo que se ve distinto:** una sola fuente de luz en las diez escenas (arriba a la
izquierda, sombra abajo-derecha); el papel con sombra en tres capas y borde de luz,
así que es una hoja y no un rectángulo; y el 4:4:4, que en una pieza con texto fino
amarillo sobre verde se nota en los bordes de las letras.

**Lo que se probó y se descartó:** el grano (`feTurbulence` + `mix-blend-mode:
overlay`) degradaba el texto pequeño; los degradados de texto (`background-clip:
text`) se rompen con los tweens de opacidad de GSAP.

**El coste:** la viñeta es un `radial-gradient` a pantalla completa que se repinta en
cada fotograma, y con GL por software eso se paga entero: 18m28s de captura frente a
4m19s. Está todo medido en [`RENDER-BENCHMARK.md`](RENDER-BENCHMARK.md), incluida la
recomendación de cómo recuperar el tiempo sin perder el look.

## La historia

La primera versión contaba **doce datos en doce escenas**. Se perdía el hilo.
Esta cuenta **una sola cosa, siguiendo un solo objeto**.

Una tira de papel sale de una impresora con el 3,5 % ya escrito. Nadie la ha
firmado. El vídeo sigue esa tira: se imprime doce veces (un mes por línea), se
corta en doce trozos, se apila, y la altura de la pila es la subida. Después
el papel se convierte en una persona, luego en diez millones de personas, luego
en una factura mensual. En el último plano la tira vuelve a aparecer entera,
con los doce meses y el sello del 3,5 % al pie.

| Acto | Escenas | Qué hace |
|---|---|---|
| I. El objeto | 1–2 | La tira sale impresa. Ya está decidido y no lo firma nadie |
| II. La máquina | 3–4 | Doce meses impresos, cortados y apilados |
| III. El hueco | 5 | La media no llega al precio de hoy |
| IV. La escala | 6–8 | Una pensión → 10,57 millones → 9,6 millones de personas |
| V. El cierre | 9–10 | La factura. La tira vuelve al principio |

**La regla que arregló la pieza:** un dato por escena. Si una escena necesita
dos cifras para funcionar, está mal contada.

## Los motion graphics

Cada escena tiene un mecanismo propio y todos ilustran la idea, no la decoran:

1. la impresora echando papel, con las líneas apareciendo a golpe;
2. la lupa sobre el 3,5 %, y el hueco de la firma con un sello **vacío**;
3. la tira alargándose doce veces, con la barra de inflación dentro del papel;
4. los doce trozos cayendo y apilándose;
5. la línea del precio de hoy que no alcanza la pila, y el hueco medido;
6. la ficha de una sola pensión y sus catorce pagas;
7. 1.800 puntos encendiéndose en oleada;
8. dos retículas que se comparan: 10 de cada 11 puntos tienen dueño;
9. el recibo mensual desplegándose;
10. la tira completa, por fin vista de un golpe.

## Datos

De primera fuente, y **la escena solo dice uno**:

- **INE** (27-nov-2026): IPC noviembre **4,1 %**; subyacente 2,6 %; octubre 4,9 %.
- **Ministerio de Inclusión** (27-nov-2026): revalorización 2027 **3,5 %**;
  10.568.107 pensiones a 9,6 M de personas; nómina de noviembre 14.573,9 M€;
  pensión media del sistema 1.379,1 €; media de jubilación 1.580,6 €.
- **Serie del IPC** dic-25 → nov-26 → media 3,525 % → **3,5 %**.

Lo que **no** se afirma: si la subida es justa o insuficiente, ni que el IPC
definitivo coincida con el adelantado.

## Cómo se hizo

Con el skill `/hyperframes` de HyperFrames v0.10.29: `SPEC.md` → `VO-SCRIPT.md`
→ voz de la casa → diez escenas → `check` hasta 0 errores → `snapshot` para
revisar fotogramas → `render`.

**Render: 89,4 s en 4 min 27 s.** El pipeline anterior habría tardado unos 19
minutos para la misma duración.

### v3 — el ritmo lo marca la voz

La v2 respiraba: dejaba 2,6–3,4 s entre tomas y las escenas corrían por su
cuenta. Al verlo, el diagnóstico fue claro: **la animación iba por delante del
narrador**. En la v3 se invirtió la dependencia.

- La narración se grabó **de una sola vez** (diez tomas continuas) y se recortó
  el silencio de cabeza y cola de cada una con `silenceremove`.
- Los diez inicios de escena se calcularon **desde la duración real de la voz**,
  con 0,25 s de respiración entre tomas y cero pausas: `0 · 8,35 · 17,55 ·
  26,09 · 33,89 · 42,05 · 50,06 · 57,86 · 65,44 · 73,83`.
- Cada timeline se reescribió más lenta (entradas de 1,0–1,6 s, la impresora
  tarda 3,4 s en echar el papel) para que la ilustración termine **cuando la
  frase termina**, no antes.
- Verificado en el máster: **0 silencios > 0,8 s a −50 dB**; el único tramo
  bajo −45 dB es el fundido final. En las nueve fronteras de escena hay voz
  sonando (−15,6 a −19,7 dB).

**Lección:** en un documental narrado, el audio manda. Si el vídeo y la voz se
montan por separado, el espectador siempre nota el desfase.

## Material

| Qué | Dónde | Licencia |
|---|---|---|
| Música | `assets/music/leberch-documentary-calm-603945.mp3` | Pixabay |
| Efectos | `assets/sfx/*.wav`, `thud.wav` | Pixabay / generado |
| Voz | `assets/voice/v3-01…10.mp3` (recortadas en `voice/trim/`) | voz de la casa |
| Mapa | `assets/maps/spain.json` | Natural Earth |
