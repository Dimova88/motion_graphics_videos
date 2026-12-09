# SPEC — «Tres coma cinco» (v2, historia)

> **v3 (9-dic):** duración 89,35 s; la voz va continua (0,25 s entre tomas,
> cero pausas) y las timelines están alineadas a la duración real de cada toma.
> Reemplaza los tiempos de la v2.

Pieza de 89,35 s para HyperFrames. 1920×1080 a 30 fps. Reescrita tras la
devolución: la v1 era una lista de doce datos; esta es una historia con un
objeto que la atraviesa.

## La idea

La subida de las pensiones de 2027 no la decide nadie, y no por casualidad: la
calcula una máquina que mira doce meses hacia atrás. El espectador lo entiende
siguiendo **una sola cosa**: la tira de papel que la máquina imprime. Aparece en
el minuto 1 y no se va hasta el último fotograma.

**Lo que se recuerda:** «No es una promesa. Es una resta.»

## La regla que arregla la v1

> Un dato por escena. Si una escena necesita dos cifras para funcionar, la
> escena está mal contada.

En la v1 había escenas con cuatro y cinco cifras. Aquí cada escena tiene **una**,
y el resto se ve pero no se dice.

## Los cinco actos

| Acto | Escenas | Qué hace | Tensión |
|---|---|---|---|
| I. El objeto | 1–2 | La tira sale impresa con «3,5 %». Ya está decidido y no lo firmó nadie | ¿quién lo decidió? |
| II. La máquina | 3–4 | Doce meses impresos, luego cortados en doce trozos y apilados | ¿cómo se calcula? |
| III. El hueco | 5 | El último trozo no llega donde llegó el precio de hoy | la media miente |
| IV. La escala | 6–8 | Una pensión que es 10,57 millones; una factura; y quién la paga | no es una persona, es un sistema |
| V. El cierre | 9–10 | La máquina mira atrás. La tira vuelve al principio | la resta no acaba |

## Cifras: una por escena

| Escena | Dato único | Fuente |
|---|---|---|
| 1 | **3,5 %** | MITES, 27-11-2026 |
| 2 | **nadie** (no hay firma) | Ley 21/2021 |
| 3 | **12 meses** de inflación | INE |
| 4 | **3,525 → 3,5** (la media) | cálculo sobre la serie del INE |
| 5 | **4,1 %** (precios de noviembre) | INE, adelantado 27-11-2026 |
| 6 | **1.580,60 → 1.635,92 €** | Seguridad Social |
| 7 | **10,57 millones** de pensiones | Seguridad Social |
| 8 | **9,6 millones** de personas → **0,9** por persona | Seguridad Social |
| 9 | **14.573,9 M€/mes** | Seguridad Social |
| 10 | **15-dic** (lo que falta) | INE |

La serie de los doce meses **se ve** en la escena 3, pero solo se dice «doce
meses». Es el único sitio donde entra el detalle, y entra como textura.

**Lo que NO se afirma:** que la subida sea justa o insuficiente; que el IPC
definitivo coincida con el adelantado.
**Cifra corregida respecto a la v1:** 10.568.107 pensiones a 9,6 M de personas
son ~1,1 pensiones por persona y ~0,9 pensionistas por pensión; lo que se dice
en voz se limita a 9,6 M.

## LOOK

Boletín oficial sobre pizarra. La paleta de la casa, sin inventar.

- `ground` **#0F2E29** · `paper` **#EDE6D3** · `accent` **#FFD84D** · `alert` **#FF6B57** · `muted` **#7E968F**
- Display **Anton** · texto **Archivo** · cifras **Archivo Black**
- Material: **papel de térmica**. La tira tiene bordes dentados, líneas de
  filete y una tipografía monoespaciada en las cifras impresas.
- El coral se raciona: el hueco de la escena 5 y nada más hasta el cierre.

**BANNED:** lista de datos; tres tarjetas en fila al mismo tiempo; cada escena
entrando igual; cifras viviendo en el mismo plano que el texto.

## Motion graphics: todos ilustran

Cada escena tiene un mecanismo propio, no un fade:

1. **La tira se imprime** — el papel sale por la ranura y el texto aparece de golpe, línea a línea, como una térmica.
2. **La lupa** — la tira se acerca y el 3,5 % ocupa todo el cuadro; detrás no hay nada.
3. **Doce meses impresos** — la tira se alarga doce veces, con un tirón por mes.
4. **Corte y apilado** — la tira se parte en doce trozos que se apilan con física; la pila crece sola.
5. **El hueco** — un cursor sube por la pila y se detiene antes de llegar; el tramo que falta se pinta de coral.
6. **La persona** — la tira se enrolla hasta ser una sola línea de pensión; a su lado se encienden cuarenta y dos marcas (14 pagas × 3 años).
7. **La multiplicación** — de una persona salen rayos hacia 10,57 millones de puntos.
8. **El reparto** — 9,6 millones de puntos se reorganizan en 10,57 millones de trazos.
9. **La factura** — un contador sube hasta 14.573,9 y la tira se convierte en la línea de un recibo.
10. **El bucle** — la cámara retrocede y la tira entera vuelve a verse como al principio, ahora con su final escrito.

## Sonido

Cama: `leberch-documentary-calm` (Pixabay), −22 dB bajo la voz, sube a −16 en la
escena 5 y baja en el cierre. Efectos con causa en pantalla: un **tick de
impresora** por cada línea que sale (escenas 1 y 3), un **corte de tijera** por
cada trozo (escena 4), un **whoosh** en los dos cortes grandes, y **un solo
golpe** al caer la pila en la escena 5.

## Forma

Diez escenas. Cámara continua: la tira es el mismo objeto en todas, así que el
paso de una a otra es de escala, no de corte.
