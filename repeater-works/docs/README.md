# Repeater Works

How a watch tells the time in the dark. Push a lever and three toothed racks fall, each until its beak meets a snail: the hours, the quarters and the minutes. One ridge on the arbor then brings them home one after another, and their teeth trip two hammers: low notes for the hours, two notes for each quarter, high notes for the minutes. A governor inside a cup keeps the pace.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `quarter_snail` | Four steps, one turn in an hour |
| `minute_snail` | Four arms of fifteen steps |
| `hour_rack` | Twelve teeth for the low hammer |
| `quarter_rack` | Two rows of three teeth, for both hammers |
| `minute_rack` | Fourteen teeth for the high hammer |
| `drive_arbor` | Its ridge picks up the racks in their order |
| `push_lever` | The thumb winds the spring with it |
| `low_hammer` | Trips on the two lower rows of teeth |
| `high_hammer` | Trips on the two upper rows |
| `low_gong` | A long bent wire on its foot |
| `high_gong` | A shorter wire |
| `governor_rotor` | Two weights on thin arms that spread as it turns |
| `governor_cup` | The weights rub inside it |

The frame: millimetres, +z toward the viewer, the minute axis at the origin, every part drawn silent: racks and arbor home, hammers just off the gongs. The racks turn round a post to the upper left. The governor lies below by itself.

## How the parts go together

**Pushing.** The lever turns the arbor back by a quarter turn and winds its spring. Nothing holds the racks any more, and light springs of their own bring each beak down on its snail. The hour rack works with the `hour_snail` of `striking-works` at the same `snail_dia`, on a post of its own.

**Sounding.** Let go, and the arbor comes back. Its ridge runs in a wide slot in each hub. The slot of the hour rack ends first, so the hours sound first: as many teeth pass the low hammer as steps were missing. The slot of the quarters ends next, then the one of the minutes. At 12:59 that is twelve low notes, three double ones and fourteen high ones.

**The gongs** stand on their feet, screwed to the case, and touch nothing else. The hammers rest a hair's breadth away on a stop.

**The governor** belongs on the last axis of a small train driven by the arbor. The faster it turns, the harder its weights rub.

**Left out:** the piece that keeps the minutes right in the last seconds of a quarter, and the one that lets nothing sound unless the lever was pushed all the way.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `snail_dia` | 80 | 60–200 mm | Snails: largest diameter; racks, hammers and gongs follow it |
| `wire` | 2 | 1–6 mm | Gongs: thickness of the wire |
| `low_turn` | 310 | 120–330° | Low gong: how far round it goes; longer sounds lower |
| `high_turn` | 250 | 100–330° | High gong: how far round it goes |
| `thickness` | 2.4 | 1.6–8 mm | Thickness: of snails, racks and hammers |
| `gap` | 0.6 | 0.3–2 mm | Between levels: room between one part and the next |
| `post_dia` | 3.6 | 2–9 mm | Posts: what the parts turn on |
| `play` | 0.15 | 0.1–0.4 mm | Play: of the posts and the arbor |

## Reproduction

```sh
y4d-spec check ./repeater-works --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`, `clock_bars`).

## En español

Cómo dice un reloj la hora en la oscuridad. Se empuja una palanca y caen tres cremalleras, cada una hasta que su pico toca un caracol: las horas, los cuartos y los minutos. Una cresta en el eje las regresa una tras otra, y sus dientes disparan dos martillos: notas graves para las horas, dos notas para cada cuarto, notas agudas para los minutos. Un regulador dentro de una copa lleva el paso.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `quarter_snail` | Cuatro escalones, una vuelta por hora |
| `minute_snail` | Cuatro brazos de quince escalones |
| `hour_rack` | Doce dientes para el martillo grave |
| `quarter_rack` | Dos hileras de tres dientes, para los dos martillos |
| `minute_rack` | Catorce dientes para el martillo agudo |
| `drive_arbor` | Su cresta recoge las cremalleras en su orden |
| `push_lever` | Con ella el pulgar da cuerda al resorte |
| `low_hammer` | Lo disparan las dos hileras de abajo |
| `high_hammer` | Lo disparan las dos hileras de arriba |
| `low_gong` | Un alambre largo y curvo en su pie |
| `high_gong` | Un alambre más corto |
| `governor_rotor` | Dos pesas en brazos delgados que se abren al girar |
| `governor_cup` | Las pesas rozan por dentro |

El marco: milímetros, +z hacia quien mira, el eje de los minutos en el origen, cada pieza dibujada en silencio: cremalleras y eje en su sitio, los martillos apenas separados de los timbres. Las cremalleras giran en un poste arriba a la izquierda. El regulador queda abajo, aparte.

### Cómo van juntas las piezas

**Al empujar.** La palanca regresa el eje un cuarto de vuelta y le da cuerda a su resorte. Ya nada detiene las cremalleras, y sus propios resortes suaves bajan cada pico sobre su caracol. La cremallera de las horas trabaja con el `hour_snail` de `striking-works` con el mismo `snail_dia`, en un poste propio.

**Al sonar.** Se suelta, y el eje regresa. Su cresta corre en una ranura ancha en cada cubo. La ranura de las horas termina primero, así que primero suenan las horas: pasan por el martillo grave tantos dientes como escalones faltaban. Luego termina la de los cuartos, y al final la de los minutos. A las 12:59 son doce notas graves, tres dobles y catorce agudas.

**Los timbres** se apoyan en sus pies, atornillados a la caja, y no tocan nada más. Los martillos descansan en un tope, a un pelo de distancia.

**El regulador** va en el último eje de un tren pequeño movido por el eje motor. Mientras más rápido gira, más fuerte rozan sus pesas.

**Lo que falta:** la pieza que mantiene bien los minutos en los últimos segundos de un cuarto, y la que no deja sonar nada si la palanca no se empujó hasta el fondo.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `snail_dia` | 80 | 60–200 mm | Caracoles: diámetro mayor; cremalleras, martillos y timbres lo siguen |
| `wire` | 2 | 1–6 mm | Timbres: grueso del alambre |
| `low_turn` | 310 | 120–330° | Timbre grave: cuánto rodea; más largo suena más grave |
| `high_turn` | 250 | 100–330° | Timbre agudo: cuánto rodea |
| `thickness` | 2.4 | 1.6–8 mm | Espesor: de caracoles, cremalleras y martillos |
| `gap` | 0.6 | 0.3–2 mm | Entre niveles: espacio entre una pieza y la siguiente |
| `post_dia` | 3.6 | 2–9 mm | Postes: donde giran las piezas |
| `play` | 0.15 | 0.1–0.4 mm | Juego: de los postes y del eje |
