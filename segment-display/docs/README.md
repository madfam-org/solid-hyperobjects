# Seven-segment display

One digit of a seven-segment display, as a model to look at and to touch. Choose a `figure` and its segments stand up from the plate while the others lie low.

**It is a model, not a component.** It has no contacts and does not light up. No unit has been built from it.

| Mode | What it is |
| --- | --- |
| `digit` | The plate with its seven segments, showing one figure |
| `segment` | One segment, drawn where it belongs in the digit |
| `plate` | The bare plate |

The frame is common to the three: millimetres, the origin at the middle of the digit on the plate's front face, +z toward the viewer, +y up. So seven segments and a plate make a digit with no offsets, and each segment can be lit by itself.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `figure` | 2 | 0–9 | Figure: the figure the digit shows |
| `segment_number` | 1 | 1–7 | Segment: 1 to 6 clockwise from the top, 7 in the middle |
| `digit_height` | 60 | 15–200 mm | Digit height: from the top of the figure to its foot |
| `digit_width` | 34 | 9–120 mm | Digit width: across the figure |
| `stroke` | 8 | 1.5–30 mm | Stroke: width of a segment |
| `gap` | 1 | 0.2–4 mm | Gap: between two neighbouring segments |
| `segment_height` | 3 | 0.6–15 mm | Relief: how far a segment that is on stands up |
| `rest_height` | 0.6 | 0.2–5 mm | Relief at rest: how far a segment that is off stands up |
| `margin` | 8 | 2–40 mm | Margin: from the figure to the edge of the plate |
| `plate_thickness` | 2 | 0.8–10 mm | Plate thickness: behind the segments |

## The code

Segments 1 to 7 are the letters a to g: clockwise from the top, and the middle last. Each figure is seven answers, on or off:

| Figure | Segments on | a to g |
| ---: | --- | --- |
| 0 | a b c d e f | `1111110` |
| 1 | b c | `0110000` |
| 2 | a b d e g | `1101101` |
| 3 | a b c d g | `1111001` |
| 4 | b c f g | `0110011` |
| 5 | a c d f g | `1011011` |
| 6 | a c d e f g | `1011111` |
| 7 | a b c | `1110000` |
| 8 | a b c d e f g | `1111111` |
| 9 | a b c d f g | `1111011` |

Some displays draw the 6 without its top stroke, the 9 without its foot, or the 7 with one stroke more. These are the full forms.

In a liquid-crystal watch a segment that is on turns dark and does not move. Here its height stands for that.

## Reproduction

```sh
y4d-spec check ./segment-display --render --require-openscad --parity --openscad-path libs --openscad-path .
```

Two sources build the same solids from the same parameters: `main.py` (CadQuery) and a native node graph, `display.graph.json`. `--parity` compares them at the defaults and at the seventeen presets: the ten figures and the seven segments.

## En español

Un dígito de una pantalla de siete segmentos, como modelo para ver y tocar. Elige una cifra (`figure`) y sus segmentos se levantan de la placa mientras los demás quedan bajos.

**Es un modelo, no un componente.** No tiene contactos ni enciende. No se ha construido ninguna unidad con él.

Tiene tres modos: `digit`, la placa con sus siete segmentos; `segment`, un segmento en el lugar que le toca; y `plate`, la placa sola. El marco es común a los tres: milímetros, con el origen al centro del dígito sobre la cara frontal de la placa, +z hacia quien mira y +y hacia arriba.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `figure` | 2 | 0–9 | Cifra: la cifra que muestra el dígito |
| `segment_number` | 1 | 1–7 | Segmento: 1 a 6 en el sentido del reloj desde arriba, 7 al centro |
| `digit_height` | 60 | 15–200 mm | Alto del dígito: de lo alto de la cifra a su pie |
| `digit_width` | 34 | 9–120 mm | Ancho del dígito: a lo ancho de la cifra |
| `stroke` | 8 | 1.5–30 mm | Trazo: ancho de un segmento |
| `gap` | 1 | 0.2–4 mm | Separación: entre dos segmentos vecinos |
| `segment_height` | 3 | 0.6–15 mm | Relieve: cuánto se levanta un segmento encendido |
| `rest_height` | 0.6 | 0.2–5 mm | Relieve en reposo: cuánto se levanta un segmento apagado |
| `margin` | 8 | 2–40 mm | Margen: de la cifra al borde de la placa |
| `plate_thickness` | 2 | 0.8–10 mm | Espesor de la placa: detrás de los segmentos |

Los segmentos 1 a 7 son las letras a a g: en el sentido del reloj desde arriba, y el del centro al último. La tabla de arriba dice cuáles se encienden en cada cifra. En un reloj de cristal líquido el segmento encendido se oscurece y no se mueve; aquí lo representa su altura.
