# SPEC — «Tres coma cinco»

Pieza de prueba de 90 s para HyperFrames. Documental económico moderno, 1920×1080 a 30 fps.

## La idea

**Lo que se entiende:** la subida de las pensiones de 2027 no la decide nadie: sale de
una media aritmética de doce meses de IPC. Por eso la cifra ya se sabe (3,5 %) antes de
que se publique el último dato (15 de diciembre), y por eso va un paso por detrás de la
inflación que la gente ve en la tienda (4,1 %).

**Lo que se recuerda:** «No es una promesa. Es una resta.»

## Fecha de referencia

9 de diciembre de 2026. El dato de noviembre es el **adelantado** del INE (27-nov-2026).
El definitivo sale el **15 de diciembre de 2026**. Nada de la pieza presenta el adelantado
como definitivo.

## Cifras (todas trazables)

| Dato | Valor | Fuente |
|---|---|---|
| IPC noviembre 2026 (adelantado) | 4,1 % anual · −0,6 % mensual | INE, 27-11-2026 |
| IPC octubre 2026 | 4,9 % | INE |
| Subyacente noviembre | 2,6 % | INE |
| Revalorización 2027 | 3,5 % (media 3,525 %) | MITES, 27-11-2026 |
| Serie dic-25 → nov-26 | 2,9 · 2,3 · 2,3 · 3,4 · 3,2 · 3,2 · 3,2 · 3,6 · 4,3 · 4,9 · 4,9 · 4,1 | INE |
| Suma de las doce tasas | 42,3 puntos ÷ 12 = 3,525 % | cálculo aritmético |
| Pensiones contributivas | 10.568.107 a 9,6 M de personas | MITES, 27-11-2026 |
| Nómina ordinaria noviembre | 14.573,9 M€ (+6,2 %) | MITES |
| Paga extraordinaria noviembre | 14.241 M€ | MITES |
| Pensión media del sistema | 1.379,1 €/mes (+4,7 %) | MITES |
| Pensión media de jubilación | 1.580,6 €/mes (+4,6 %) | MITES |
| Jubilación media en 2027 | 1.635,92 € → +55,32 €/mes, +774,5 €/año (14 pagas) | cálculo sobre la media |
| Mínima 65 a. con cónyuge a cargo | 1.256,60 € → 1.435,04 € (+14,2 %) | MITES |
| Mínima 65 a. sin cónyuge | 936,20 € → 1.018,59 € (+8,8 %) | MITES |
| No contributiva | 628,80 € → 717,46 € (+14,1 %) | MITES |

**Derivadas, marcadas como cálculo en pantalla:** la media de 3,525 %, los importes de
2027 y las diferencias mensuales. Todo lo demás es dato publicado.

**Lo que NO se afirma:** que la subida sea insuficiente (es una opinión); que el IPC
definitivo vaya a coincidir con el adelantado; ninguna cifra de coste total del sistema
en 2027, porque no está publicada.

## LOOK

Papel de boletín oficial sobre pizarra. La marca del canal, sin inventar paleta nueva.

- `ground` **#0F2E29** (pizarra) · `paper` **#EDE6D3** (crema) · `accent` **#FFD84D** (amarillo)
- `alert` **#FF6B57** (coral) · `muted` **#7E968F**
- Display **Anton** (400) · texto **Archivo** (400/700) · cifras **Archivo Black**
- Material: **papel impreso** — rejilla de boletín, sello de tinta, filetes finos, grano.
  Nada de degradados a pantalla completa (bandean en H.264): relleno sólido + un halo local.
- El coral se raciona: solo el hueco entre 4,1 y 3,5, y el sello final.

**BANNED:** fondo negro vacío; partículas y brillos; tarjetas flotantes en fila de tres;
iconos en círculo; todo entrando con el mismo fade+slide; el logotipo anclado en la esquina.

## Sonido

Cama: `leberch-documentary-calm` (Pixabay Content License), entrada en el compás fuerte a
−22 dB, sube a −16 dB en el revelado (4,1 vs 3,5) y baja a −24 dB bajo la voz.
Efectos, solo con causa en pantalla: `tick` en cada mes de la gráfica, `whoosh` en los dos
cortes grandes, `riser`+`hit` una sola vez, en el aterrizaje del 3,5 %.
Voz: la de la casa (es-ES), a −16 LUFS integrados; música a 0,14 de ganancia bajo la voz.

## Forma

12 escenas, viaje continuo de izquierda a derecha: cada escena empuja la anterior fuera de
cuadro, nunca hay corte a negro. El mapa de España abre a pantalla completa en la escena 10
y se acopla arriba a la derecha.

| # | s | Qué se ve | Qué se oye |
|---|---|---|---|
| 1 | 0–7 | «18 DÍAS» gigante, calendario de diciembre | «Dieciocho días…» |
| 2 | 7–15 | El 3,5 % se escribe solo sobre papel | «Ya sabemos la cifra» |
| 3 | 15–22 | 15 de diciembre, sello del INE | «El último dato» |
| 4 | 22–31 | Dos barras: 4,1 y 3,5. El hueco se ilumina en coral | «Hay algo raro» |
| 5 | 31–41 | La fórmula se dibuja: doce meses, una media | «La ley es de 2021» |
| 6 | 41–52 | Gráfica de los doce meses, mes a mes | «Doce números» |
| 7 | 52–60 | La media aterriza en 3,5 % | «La media» |
| 8 | 60–68 | 1.580,60 € → 1.635,92 € | «En la jubilación media» |
| 9 | 68–76 | Mínimas: +14,2 % / +8,8 % / +14,1 % | «En las mínimas no es igual» |
| 10 | 76–84 | España, la nómina de noviembre, 14.573,9 M€ | «La factura» |
| 11 | 84–90 | El desfase: la subida llega un año tarde | «Llega un paso por detrás» |
| 12 | 90–96 | Cierre: «No es una promesa. Es una resta.» | «Es una resta» |

**Duración final: 96 s.** Pediste 90; la narración no cabía sin atropellarla. Si hay que
clavarlos, se recorta la escena 6 a costa de dos meses de la gráfica.
