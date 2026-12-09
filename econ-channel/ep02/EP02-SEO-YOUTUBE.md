# EP02 — SEO YouTube: título, descripción, capítulos y miniatura

**Vídeo:** «El impuesto que ya pagaste» · ¿Quién paga de verdad un arancel?
**Duración de referencia:** 8:00 · **Idioma:** español (ES) · **Audiencia:** España
**Estado:** datos cerrados a 2026-11-09 · cifras verificadas en `EP02-RESEARCH.md`

---

## 1. Título recomendado

```
El impuesto que ya pagaste: quién paga de verdad los aranceles
```

**64 caracteres.** La keyword («aranceles») cae entre los caracteres 40–50, dentro de la
zona que se ve en móvil. El corte de dos líneas en móvil deja «El impuesto que ya pagaste:»
arriba, que se entiende solo. Sin «2026»: envejece el vídeo y no lo busca nadie.

### Alternativas

| Título | Car. | Cuándo usarlo |
|---|---|---|
| `El impuesto que ya pagaste: quién paga de verdad los aranceles` | 64 | **Recomendado** |
| `Aranceles: el impuesto que sigues pagando aunque sea ilegal` | 60 | más «noticia», más urgente |
| `Tumbaron los aranceles. Tu factura no bajó.` | 45 | más gancho, menos keyword |

---

## 2. Descripción (lista para pegar)

```
El 20 de febrero de 2026 el Tribunal Supremo de Estados Unidos tumbó los aranceles. Los importadores dejaron de pagarlos. Y tu compra del súper no bajó ni un céntimo.

En este episodio seguimos el rastro de ese dinero: quién lo cobra, quién lo paga y por qué nunca vuelve a la estantería.

No es una opinión. Son cuatro estudios y dos sentencias:
· Instituto Kiel: 25 millones de envíos → el 96% de la carga la pagaron importadores y consumidores de EE.UU.
· Reserva Federal de Nueva York: los precios de importación se mueven casi uno a uno con el arancel.
· Harvard Pricing Lab: 359.104 productos → el arancel añadió ~0,76 puntos al IPC.
· Una botella de 4,76 $ con arancel del 25%: el consumidor paga el 134% del arancel.
· España: −8% de exportaciones a EE.UU. en 2025; el aceite de oliva, −22,1%.

Capítulos:
0:00 La sentencia que no sirvió de nada
0:17 Hoy no hay teoría: el rastro del dinero
0:35 Quién firma el cheque (y la cadena)
0:54 Dato uno: el 96% de Kiel
1:10 Dato dos: la Fed de Nueva York
1:24 Dato tres: Harvard
1:41 El giro: coste no es precio
1:52 La botella de 4,76 $
2:11 El pistón que cruza ocho fronteras
2:23 Los aguacates mexicanos
2:35 La cuenta: 200.000 millones
2:50 Febrero de 2026
3:10 Nadie devuelve un margen
3:31 Lo que vino después
3:46 España: −8%
3:58 El caso del aceite
4:13 La trampa final: el arancel es plano
4:39 Tres cosas para llevarte

Fuentes:
Instituto Kiel para la Economía Mundial (ene-2026) · Reserva Federal de Nueva York, «Who Is Paying for the 2025 U.S. Tariffs?» (12-feb-2026) · Harvard Business School Pricing Lab / NBER WP 34496 (Cavallo, Llamas, Vazquez) · Fedea, Boletín nº 28 · Ministerio de Agricultura, Pesca y Alimentación de España · US Supreme Court, Learning Resources, Inc. v. Trump (20-feb-2026) · CBP CSMS #67834313 · USTR (Sección 301, 24-jul-2026) · Comisión Europea

Contenido educativo. No es consejo financiero.

#aranceles #economía #precios #comercio #España
```

---

## 3. Capítulos: validación

Los 18 capítulos de arriba salen de `durations.json` y están **todos
por encima de los 10 segundos** que exige YouTube para mostrarlos, son
ascendentes y el primero cae en 0:00.

Cuando haya que regenerarlos (porque cambie un tiempo), no se editan a mano:

```bash
python3 - <<'EOF'
import json
d = json.load(open("durations.json"))
# las escenas que abren capítulo están en la lista CAP de
# econ-channel/ep02/EP02-SEO-YOUTUBE.md
EOF
```

> Youtube **no** muestra un capítulo de menos de 10 s: se salta y encadena
> con el siguiente. Con 25 escenas hubo que fusionar 7 (las de 8–9,5 s) para
> que la lista fuera válida.

## 4. Miniatura

**Archivo:** `brand/thumbnail-ep02-1280x720.png` (230 KB · 1280×720 · <2 MB ✔)

| Elemento | Qué es | Por qué |
|---|---|---|
| «EL IMPUESTO» en crema | Primera mitad del gancho | Anton a 168 px: se lee a 120 px de ancho |
| «QUE YA PAGASTE» en amarillo | Segunda mitad | El amarillo es el color de la cifra/dato en la marca |
| Etiqueta coral «SIGUE EN TU FACTURA» | Etiqueta de precio colgando con ojal e hilo | Es el símbolo del canal (El Precio de Todo) y el resumen del episodio en cuatro palabras |
| Sello de aduana con ✕ | La aduana que cobró y ya no cobra | Refuerza el tema sin texto |

**Reglas de la casa que cumple** (fijadas en el EP01):
- Sin kicker en la esquina superior izquierda ✔
- Sin pie con fuentes ✔
- Un solo elemento protagonista por miniatura ✔ (la frase)
- Texto a trazados (no depende de fuentes instaladas) ✔
- Ilustración de tiza en el lenguaje del canal ✔

---

## 5. Checklist antes de publicar

- [ ] Render final con las 25 tomas de voz
- [ ] Subtítulos quemados + versión limpia (`deliver` del EP02)
- [ ] Loudness −16 LUFS ±1 comprobado
- [ ] Capítulos regenerados desde `durations.json`
- [ ] Miniatura subida (comprobar que se lee a 120×68 px)
- [ ] Pantalla final apuntando al EP01
- [ ] Tarjeta de «Contenido educativo» en la descripción
