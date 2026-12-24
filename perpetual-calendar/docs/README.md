# Perpetual Calendar

A calendar that knows how long each month is, and which February has twenty-nine days. A wheel that turns once in four years has an edge cut in forty-eight steps, one for each month. A lever feels that edge every day; the deeper it falls, the farther its pawl reaches back, and on the last evening of a short month it carries the date wheel over the missing days.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `date_star` | Thirty-one points, the snail the pawl works on, and the finger that moves the months |
| `month_wheel` | Forty-eight months: the depth of each step is the days it lacks |
| `annual_wheel` | The simpler sort: every February counts as thirty days, to be corrected once a year |
| `grand_lever` | Its peg feels the month, its tail is driven at night |
| `month_pawl` | Slips over the snail going back and pushes its step going forward |
| `night_wheel` | One turn a day: a cam for the lever, then a finger for the date |
| `date_jumper` | Holds the date wheel |
| `month_jumper` | Holds the four-year wheel |

The frame: millimetres, +z toward the viewer, every part where it works at noon on the first of a month: the date wheel's axis at the origin and its points on z = 0, the four-year wheel to its right, the night wheel above it. The lever is drawn at the end of its stroke, with the pawl behind the snail's step where it leaves it on the thirty-first.

## How the parts go together

All the parts share one frame. Use the four-year wheel or the annual one, not both.

**An evening at the end of February.** All month the peg has lain in the deepest step, so the lever stands far back. Each evening the night wheel's cam carries it forward and lets it fall again, and the pawl slides over the snail without moving it. On the twenty-eighth the snail's step has come round in front of the pawl. This time the lever takes it along: twenty-nine, thirty, thirty-one. An hour later the night wheel's finger gives its usual step, and it is the first of March. That same step moves the four-year wheel to its next month.

**The steps.** A month of thirty-one days is the full edge; thirty is one step down, twenty-nine two, twenty-eight three. How deep each one is follows from the pawl's reach, and the part computes it. The first month of the four years is January and the leap year is the last.

**Where it ends.** The years 2100, 2200 and 2300 are not leap years, and this wheel does not know it. On the first of March 2100 somebody has to move it on by one day.

The springs that press the lever on the month wheel and the pawl on the snail are not drawn.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `star_dia` | 64 | 48–140 mm | Date wheel: over its points; everything else follows in proportion |
| `thickness` | 2 | 1–5 mm | Thickness: of each level |
| `gap` | 0.4 | 0.2–1.5 mm | Between levels: room between one part and the next |
| `bore` | 4 | 1–12 mm | Bores: of wheels and lever |
| `play` | 0.2 | 0.1–0.6 mm | Running play: of the pawl on its pin |
| `blade` | 1.1 | 0.6–3 mm | Blades: thickness of the springs |
| `screw_dia` | 3 | 1.5–6 mm | Screws: of the springs |

## Reproduction

```sh
y4d-spec check ./perpetual-calendar --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`, `clock_jumps`, `clock_cams`).

## En español

Un calendario que sabe cuánto dura cada mes y qué febrero tiene veintinueve días. Una rueda que da una vuelta en cuatro años tiene el canto cortado en cuarenta y ocho escalones, uno por mes. Una palanca toca ese canto cada día; mientras más cae, más atrás alcanza su trinquete, y la última tarde de un mes corto lleva la rueda de la fecha por encima de los días que faltan.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `date_star` | Treinta y una puntas, el caracol donde trabaja el trinquete y el dedo que mueve los meses |
| `month_wheel` | Cuarenta y ocho meses: lo hondo de cada escalón son los días que le faltan |
| `annual_wheel` | La versión sencilla: todo febrero cuenta como de treinta días y se corrige una vez al año |
| `grand_lever` | Su clavija toca el mes y su cola se mueve de noche |
| `month_pawl` | Resbala sobre el caracol al volver y empuja su escalón al avanzar |
| `night_wheel` | Una vuelta por día: una leva para la palanca y luego un dedo para la fecha |
| `date_jumper` | Sujeta la rueda de la fecha |
| `month_jumper` | Sujeta la rueda de cuatro años |

El marco: milímetros, +z hacia quien mira, cada pieza donde trabaja al mediodía del día primero: el eje de la rueda de la fecha en el origen y sus puntas en z = 0, la rueda de cuatro años a su derecha y la de la noche arriba. La palanca está dibujada al final de su carrera, con el trinquete atrás del escalón del caracol, donde lo deja el día treinta y uno.

### Cómo van juntas las piezas

Todas las piezas comparten un marco. Usa la rueda de cuatro años o la anual, no las dos.

**Una tarde al final de febrero.** Todo el mes la clavija ha estado en el escalón más hondo, así que la palanca está muy atrás. Cada tarde la leva de la rueda de la noche la lleva hacia adelante y la deja caer, y el trinquete resbala sobre el caracol sin moverlo. El día veintiocho el escalón del caracol ya quedó delante del trinquete. Esta vez la palanca se lo lleva: veintinueve, treinta, treinta y uno. Una hora después el dedo de la rueda de la noche da su paso de siempre, y es primero de marzo. Ese mismo paso mueve la rueda de cuatro años al mes siguiente.

**Los escalones.** Un mes de treinta y un días es el canto completo; treinta es un escalón abajo, veintinueve dos y veintiocho tres. Lo hondo de cada uno sale del alcance del trinquete, y la pieza lo calcula. El primer mes de los cuatro años es enero y el año bisiesto es el último.

**Dónde termina.** Los años 2100, 2200 y 2300 no son bisiestos, y esta rueda no lo sabe. El primero de marzo de 2100 alguien tendrá que adelantarla un día.

No están dibujados los resortes que aprietan la palanca contra la rueda de los meses y el trinquete contra el caracol.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `star_dia` | 64 | 48–140 mm | Rueda de la fecha: sobre sus puntas; todo lo demás sale en proporción |
| `thickness` | 2 | 1–5 mm | Espesor: de cada nivel |
| `gap` | 0.4 | 0.2–1.5 mm | Entre niveles: espacio entre una pieza y la siguiente |
| `bore` | 4 | 1–12 mm | Orificios: de las ruedas y la palanca |
| `play` | 0.2 | 0.1–0.6 mm | Juego: del trinquete en su clavija |
| `blade` | 1.1 | 0.6–3 mm | Hojas: grueso de los muelles |
| `screw_dia` | 3 | 1.5–6 mm | Tornillos: de los muelles |
