# Word Clock

A clock with no hands and no figures: it lights the words that say the time, five minutes at a time. A thin face with nine rows of letters lets the light through, a grid of cells keeps each light behind its own letter, and a plate holds the lights. In Spanish or in English.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `letter_face` | The letters are cut from behind and leave a skin that light passes through |
| `light_grid` | One cell for each letter |
| `lamp_plate` | One hole for each light |
| `wall_frame` | Holds the three together and hangs on a nail |

The frame: millimetres, +z toward the reader, x to the right and y up, centred on the face. The parts lie one behind the other as they work: the front of the face is the highest.

## How the parts go together

Print the face dark and front down, so that its skin is one or two layers thick. Lay face, grid and lamp plate in the frame from behind.

**How it says the time.** The words follow the order of the sentence. In Spanish: *ES LA* or *SON LAS*, the hour, *Y* or *MENOS*, and the minutes. In English: *IT IS*, the minutes, *PAST* or *TO*, and the hour. After the half hour it counts back from the hour to come.

**What it needs.** One small light for each letter and any controller that keeps time. A `quartz-module` shows what keeps the time.

**The letters.** Counters, as in O or A, stay in place because the skin holds them. The arrangement of the words is this project's own.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `cell` | 14 | 8–30 mm | Cell: from one letter to the next |
| `language` | 0 | 0–1 | Language: 0 Spanish, 1 English |
| `margin` | 8 | 3–40 mm | Margin: round the letters |
| `face_thick` | 2 | 1.2–5 mm | Face: thickness |
| `skin` | 0.6 | 0.2–1.2 mm | Skin: what is left over each letter |
| `grid_depth` | 14 | 6–40 mm | Grid: its depth, to spread the light |
| `wall` | 1.2 | 0.8–3 mm | Walls: of the grid |
| `plate_thick` | 2.4 | 1.2–6 mm | Lamp plate: thickness |
| `lamp_dia` | 5.1 | 1.8–12 mm | Lamps: diameter of their holes |
| `rim` | 5 | 3–20 mm | Frame: its width |
| `play` | 0.3 | 0.1–0.8 mm | Play: between the frame and what it holds |

## Reproduction

```sh
y4d-spec check ./word-clock --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`, `clock_marks`).

## En español

Un reloj sin manecillas ni números: enciende las palabras que dicen la hora, de cinco en cinco minutos. Una cara delgada con nueve renglones de letras deja pasar la luz, una rejilla de celdas mantiene cada luz detrás de su letra, y una placa sostiene las luces. En español o en inglés.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `letter_face` | Las letras se cortan por detrás y dejan una capa que la luz atraviesa |
| `light_grid` | Una celda para cada letra |
| `lamp_plate` | Un orificio para cada luz |
| `wall_frame` | Sujeta las tres y cuelga de un clavo |

El marco: milímetros, +z hacia quien lee, x a la derecha e y hacia arriba, centrado en la cara. Las piezas están una detrás de otra como trabajan: el frente de la cara es lo más alto.

### Cómo van juntas las piezas

Imprime la cara en color oscuro y con el frente hacia abajo, para que la capa delgada sea de una o dos pasadas. Pon la cara, la rejilla y la placa de luces en el marco por detrás.

**Cómo dice la hora.** Las palabras siguen el orden de la frase. En español: *ES LA* o *SON LAS*, la hora, *Y* o *MENOS*, y los minutos. En inglés: *IT IS*, los minutos, *PAST* o *TO*, y la hora. Después de la media cuenta hacia atrás desde la hora que viene.

**Qué necesita.** Una luz pequeña por letra y cualquier controlador que lleve la hora. Un `quartz-module` muestra qué la lleva.

**Las letras.** Los centros, como en la O o la A, se quedan en su lugar porque la capa delgada los sostiene. El acomodo de las palabras es propio de este proyecto.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `cell` | 14 | 8–30 mm | Celda: de una letra a la siguiente |
| `language` | 0 | 0–1 | Idioma: 0 español, 1 inglés |
| `margin` | 8 | 3–40 mm | Margen: alrededor de las letras |
| `face_thick` | 2 | 1.2–5 mm | Cara: espesor |
| `skin` | 0.6 | 0.2–1.2 mm | Capa delgada: lo que queda sobre cada letra |
| `grid_depth` | 14 | 6–40 mm | Rejilla: su fondo, para repartir la luz |
| `wall` | 1.2 | 0.8–3 mm | Paredes: de la rejilla |
| `plate_thick` | 2.4 | 1.2–6 mm | Placa de luces: espesor |
| `lamp_dia` | 5.1 | 1.8–12 mm | Luces: diámetro de sus orificios |
| `rim` | 5 | 3–20 mm | Marco: su ancho |
| `play` | 0.3 | 0.1–0.8 mm | Juego: entre el marco y lo que sujeta |
