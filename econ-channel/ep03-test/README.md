# EP03 — pieza de prueba con HyperFrames

Documental de **90 s** sobre un tema económico español vivo a 9 de diciembre de
2026: **la subida de las pensiones de 2027**. Es una pieza de prueba para
comparar el motor de HyperFrames con el pipeline propio de EP01/EP02, con la
forma y el ritmo que tendría un capítulo de 8 minutos.

- **Vídeo:** [`renders/tres-coma-cinco.mp4`](renders/tres-coma-cinco.mp4) — 1:30,
  1920×1080, 30 fps, −16,2 LUFS, 19 MB.
- **Tesis:** «No es una promesa. Es una resta.»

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

**Render: 90,5 s en 3 min 47 s.** El pipeline anterior habría tardado unos 19
minutos para la misma duración.

## Material

| Qué | Dónde | Licencia |
|---|---|---|
| Música | `assets/music/leberch-documentary-calm-603945.mp3` | Pixabay |
| Efectos | `assets/sfx/*.wav`, `thud.wav` | Pixabay / generado |
| Voz | `assets/voice/v2-*.mp3` | voz de la casa |
| Mapa | `assets/maps/spain.json` | Natural Earth |
