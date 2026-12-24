# Jumping Hours

The hour as a number in a window that changes all at once. A disc with twelve points carries the hours. The minute hand's own arbor has a finger that moves it one point an hour, and a spring finishes the jump in an instant.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `hour_disc` | Twelve points underneath, the hours on top |
| `hour_finger` | On the arbor of the minute hand |
| `hour_jumper` | Holds the disc and finishes the jump |
| `hour_plate` | The window, and the circle of minutes round the finger's arbor |

The frame: millimetres, +z toward the viewer, every part where it works: the hour disc's axis at the origin with the hour shown at the top, the minute arbor straight below it. The star lies on z = 0 with its disc over it and the dial plate over both.

## How the parts go together

The four parts share one frame, so they go together as they come. The finger is drawn at half past the hour, pointing down; at the hour it points straight up, into the star.

The finger meets a point a few minutes before the hour and pushes it slowly. The figure drifts a little in its window, and just past the crest of the spring's nose it jumps.

All the work of the jump comes from the minute arbor, once an hour. The spring must be stiff enough to hold the disc and no stiffer, or the clock stops at five to.

The minute hand goes on the finger's own arbor, over the plate. The window shows one hour; the next one waits under the plate.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `disc_dia` | 84 | 36–180 mm | Diameter: of the disc |
| `figure_size` | 12 | 5–40 mm | Figures: height of the hours |
| `relief` | 0.8 | 0.3–2 mm | Relief: of figures and marks |
| `disc_hours` | 12 | 12–24 | Hours: on the disc |
| `star_dia` | 44 | 18–140 mm | Star: over its points |
| `finger_reach` | 22 | 10–80 mm | Finger: from its axis to its end |
| `thickness` | 2 | 1–6 mm | Thickness: of every flat part |
| `bore` | 5 | 1.5–14 mm | Disc bore: it turns on a post |
| `arbor_dia` | 6 | 1.5–20 mm | Finger bore: the arbor of the minute hand |
| `blade` | 1.2 | 0.6–3 mm | Blade: thickness of the spring |
| `screw_dia` | 3 | 1.5–6 mm | Screw: of the spring |

## Reproduction

```sh
y4d-spec check ./jumping-hours --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`, `clock_jumps`, `clock_marks`).

## En español

La hora como un número en una ventana, que cambia de golpe. Un disco de doce puntas lleva las horas. El mismo eje del minutero tiene un dedo que lo mueve una punta por hora, y un muelle termina el salto en un instante.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `hour_disc` | Doce puntas abajo, las horas arriba |
| `hour_finger` | En el eje del minutero |
| `hour_jumper` | Sujeta el disco y termina el salto |
| `hour_plate` | La ventana, y el círculo de minutos alrededor del eje del dedo |

El marco: milímetros, +z hacia quien mira, cada pieza donde trabaja: el eje del disco de horas en el origen, con la hora que se ve arriba, y el eje de los minutos derecho abajo. La estrella descansa en z = 0, con su disco encima y la carátula sobre los dos.

### Cómo van juntas las piezas

Las cuatro piezas comparten un marco, así que van juntas tal como salen. El dedo está dibujado a la media hora, apuntando hacia abajo; a la hora en punto apunta derecho hacia arriba, dentro de la estrella.

El dedo encuentra una punta unos minutos antes de la hora y la empuja despacio. El número se corre un poco en su ventana y, apenas pasada la cresta de la nariz del muelle, salta.

Todo el trabajo del salto sale del eje de los minutos, una vez por hora. El muelle debe ser tan duro como haga falta para sujetar el disco y no más, o el reloj se para a las menos cinco.

El minutero va en el mismo eje del dedo, sobre la carátula. La ventana muestra una hora; la siguiente espera debajo.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `disc_dia` | 84 | 36–180 mm | Diámetro: del disco |
| `figure_size` | 12 | 5–40 mm | Números: altura de las horas |
| `relief` | 0.8 | 0.3–2 mm | Relieve: de números y marcas |
| `disc_hours` | 12 | 12–24 | Horas: en el disco |
| `star_dia` | 44 | 18–140 mm | Estrella: sobre sus puntas |
| `finger_reach` | 22 | 10–80 mm | Dedo: de su eje a su punta |
| `thickness` | 2 | 1–6 mm | Espesor: de cada pieza plana |
| `bore` | 5 | 1.5–14 mm | Orificio del disco: gira sobre un poste |
| `arbor_dia` | 6 | 1.5–20 mm | Orificio del dedo: el eje del minutero |
| `blade` | 1.2 | 0.6–3 mm | Hoja: grueso del muelle |
| `screw_dia` | 3 | 1.5–6 mm | Tornillo: del muelle |
