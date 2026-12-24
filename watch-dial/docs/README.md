# Watch and Clock Dial

The plate a clock is read from. The plain dial carries raised minute and hour marks and, if asked, figures in the numerals of either script, for twelve hours or for twenty-four, with a window for the date. The regulator dial gives each hand its own circle, minutes outside, seconds above, hours below, as in the clocks watchmakers set the others by.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `dial` | One centre for all the hands |
| `regulator_dial` | A circle for each hand |

The frame: millimetres, the centre of the dial at the origin, its back at z = 0 and its face toward +z, twelve o'clock toward +y.

## How the parts go together

The feet go into the front plate of the movement, at half past ten and half past four, `0.36 * dial_dia` from the centre. The hour pipe of a `motion-work` comes through the centre hole.

In the regulator dial the minute hand has the centre, the seconds hand a circle above it and the hour hand one below it, each `0.215 * dial_dia` from the centre, so the wheel that carries each hand must stand there. Nothing crosses the seconds, which is why a regulator can be read to the second from across a room.

Old clock dials write four as IIII. The Roman figures here follow them.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `dial_dia` | 120 | 40–260 mm | Diameter: of the plate |
| `thickness` | 2 | 0.8–6 mm | Thickness: of the plate |
| `relief` | 0.8 | 0.3–2 mm | Relief: height of the marks and figures |
| `centre_bore` | 10 | 1–30 mm | Centre hole: for the hour pipe |
| `feet` | 3 | 0–8 mm | Feet: length of the pins that hold the dial to the movement; 0 leaves them out |
| `dial_hours` | 12 | 12–24 | Hours on the dial: once round for the hour hand |
| `mark_length` | 6 | 2–20 mm | Hour marks: their length; the minute marks are half as long |
| `mark_width` | 2 | 0.6–8 mm | Mark width: of the hour marks |
| `numerals` | 2 | 0–3 | Numerals: 0 none, 1 only 12, 3, 6 and 9, 2 all, 3 all in Roman |
| `figure_size` | 11 | 3–40 mm | Figure size: height of the letters |
| `date_window` | 0 | 0–1 | Date window: 1 opens it at three o'clock, in place of the figure |

## Reproduction

```sh
y4d-spec check ./watch-dial --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`, `clock_marks`).

## En español

La placa donde se lee un reloj. La carátula sencilla lleva en relieve las marcas de minutos y horas y, si se pide, números arábigos o romanos, de doce horas o de veinticuatro, con una ventana para la fecha. La de regulador da a cada manecilla su propio círculo, minutos afuera, segundos arriba y horas abajo, como en los relojes con los que un relojero ajustaba los demás.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `dial` | Un solo centro para todas las manecillas |
| `regulator_dial` | Un círculo para cada manecilla |

El marco: milímetros, el centro de la carátula en el origen, el reverso en z = 0 y la cara hacia +z, con las doce hacia +y.

### Cómo van juntas las piezas

Las patas entran en la placa delantera del movimiento, a las diez y media y a las cuatro y media, a `0.36 * dial_dia` del centro. El tubo de las horas de un `motion-work` sale por el orificio central.

En la carátula de regulador el minutero tiene el centro, el segundero un círculo arriba y la manecilla de horas uno abajo, cada uno a `0.215 * dial_dia` del centro, así que la rueda que lleva cada manecilla debe estar ahí. Nada cruza los segundos, y por eso un regulador se lee al segundo desde el otro lado de un cuarto.

Las carátulas antiguas escriben el cuatro como IIII. Los números romanos de aquí las siguen.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `dial_dia` | 120 | 40–260 mm | Diámetro: de la placa |
| `thickness` | 2 | 0.8–6 mm | Espesor: de la placa |
| `relief` | 0.8 | 0.3–2 mm | Relieve: altura de las marcas y los números |
| `centre_bore` | 10 | 1–30 mm | Orificio central: para el tubo de las horas |
| `feet` | 3 | 0–8 mm | Patas: largo de los pernos que sujetan la carátula al movimiento; 0 los quita |
| `dial_hours` | 12 | 12–24 | Horas de la carátula: una vuelta de la manecilla de las horas |
| `mark_length` | 6 | 2–20 mm | Marcas de horas: su largo; las de los minutos miden la mitad |
| `mark_width` | 2 | 0.6–8 mm | Ancho de las marcas: de las marcas de horas |
| `numerals` | 2 | 0–3 | Números: 0 ninguno, 1 sólo 12, 3, 6 y 9, 2 todos, 3 todos en romanos |
| `figure_size` | 11 | 3–40 mm | Tamaño de los números: altura de las letras |
| `date_window` | 0 | 0–1 | Ventana de fecha: 1 la abre a las tres, en lugar del número |
