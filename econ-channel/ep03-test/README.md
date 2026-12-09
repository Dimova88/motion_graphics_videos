# EP03 — pieza de prueba con HyperFrames

Vídeo documental de 93 s sobre un tema económico español vivo a 9 de diciembre de
2026: **la subida de las pensiones de 2027**. No es un episodio de la serie; es
una pieza de prueba para comparar el motor de HyperFrames con el pipeline
propio de EP01/EP02.

- **Vídeo:** [`renders/tres-coma-cinco.mp4`](renders/tres-coma-cinco.mp4) — 1:33,
  1920×1080, 30 fps, −16,5 LUFS, 18 MB.
- **Tema:** el 15 de diciembre el INE publica el IPC definitivo de noviembre.
  Con ese dato queda cerrada la revalorización de 2027: **3,5 %**.
- **Tesis:** «No es una promesa. Es una resta.» La subida no la decide nadie:
  sale de la media de doce meses de IPC (Ley 21/2021).

## Cómo se hizo

Con el skill `/hyperframes` de [HyperFrames](https://github.com/heygen-com/hyperframes)
v0.10.29, siguiendo su bucle de trabajo:

1. `SPEC.md` — cada adjetivo convertido en número, con las cifras y su fuente.
2. `VO-SCRIPT.md` — 12 tomas, cifras en palabras para que el TTS no las deletree.
3. Voz de la casa (`es-ES`, la misma de EP01/EP02) sobre 10 de las 12 tomas.
4. 12 escenas en `compositions/`, un viaje continuo de izquierda a derecha.
5. `npx hyperframes check` hasta **0 errores y 0 warnings**.
6. `npx hyperframes snapshot` para revisar fotogramas antes de renderizar.
7. `npx hyperframes render` — **3 min 50 s** para 93 s de vídeo.

## Material

| Qué | Dónde | Licencia |
|---|---|---|
| Música | `assets/music/leberch-documentary-calm-603945.mp3` | Pixabay Content License |
| Efectos | `assets/sfx/*.wav` | Pixabay Content License |
| Voz | `assets/voice/*.mp3` | voz de la casa |
| Mapa | `assets/maps/spain.json` | Natural Earth (dominio público) |

Atribuciones completas en `assets/CREDITS-AUDIO.md`.

## Datos

Todos de primera fuente, con fecha:

- **INE**, 27-nov-2026: IPC noviembre **4,1 %** anual (−0,6 % mensual),
  subyacente 2,6 %; octubre 4,9 %.
- **Ministerio de Inclusión**, 27-nov-2026: revalorización 2027 **3,5 %**;
  10.568.107 pensiones a 9,6 M de personas; nómina de noviembre 14.573,9 M€;
  paga extra 14.241 M€; pensión media del sistema 1.379,1 €; media de
  jubilación 1.580,6 €.
- **Serie del IPC** dic-2025 → nov-2026: 2,9 · 2,3 · 2,3 · 3,4 · 3,2 · 3,2 ·
  3,2 · 3,6 · 4,3 · 4,9 · 4,9 · 4,1 → media 3,525 % → **3,5 %**.
- **Cálculos propios, marcados como tales:** 1.635,92 € y +55,32 €/mes,
  +774,5 €/año; mínimas 2027.

## Lo que falta

Las tomas de voz **11 y 12** no están grabadas: el cupo de generación de voz
del turno se agota a las 10. La música y los efectos cubren esos dos tramos, así
que el vídeo no tiene silencios, pero el final va sin narración. Al grabar las
dos tomas y añadirlas al `index.html`, se vuelve a renderizar en 4 minutos.
