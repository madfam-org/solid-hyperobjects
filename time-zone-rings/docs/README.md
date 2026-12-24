# Time Zone Works

Two ways to carry a second time. For the whole world at once, a ring of twenty-four places round a ring of twenty-four hours that turns once a day: each place reads the hour beside it. For a traveller, an hour hand that jumps: its pipe has a star of twelve points held by two springs inside the hour wheel, so the crown can move it hour by hour while the minutes run on.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `city_ring` | Twenty-four places, one for each whole hour from Greenwich |
| `day_ring` | Turns once a day; the night half stands higher |
| `zone_wheel` | Its two springs hold the star |
| `zone_star` | Carries the hour hand, and jumps an hour at a time |

The frame: millimetres, the hands' axis at the origin, +z toward the viewer, twelve o'clock toward +y. The two rings lie on z = 0, one inside the other. The hour wheel and the star have their own z = 0, the lower face of both.

## How the parts go together

**The world.** The ring of hours turns anticlockwise, once in twenty-four hours, inside the ring of places. Going clockwise the places lie farther east and the figures grow. Set the ring of places so that your own is at twelve and every other hour is right. Places with a half hour of their own, as in India, are not on it.

The ring names one place for each hour: from Tarawa, twelve hours ahead of Greenwich, to Pago Pago, eleven behind. All of them keep one time through the year, checked in 2026. Governments change their minds: look again before you cut one in brass.

**The traveller.** The star's pipe stands inside the hour wheel and turns with it, held by the two noses. Pushed by the crown it clicks on by a twelfth, one hour, and the minute hand never notices. A second hour hand on an ordinary hour wheel stays at home.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `ring_dia` | 190 | 100–320 mm | Outside: of the ring of places |
| `word_size` | 5 | 2–12 mm | Letters: height of the names |
| `word_room` | 34 | 14–70 mm | Band: width of the ring of places |
| `hour_size` | 8 | 3–20 mm | Figures: height of the hours |
| `relief` | 0.7 | 0.3–2 mm | Relief: of letters and figures |
| `thickness` | 2 | 1–6 mm | Thickness: of rings and wheel |
| `play` | 0.4 | 0.2–1.2 mm | Clearance: between parts that turn |
| `module` | 1.2 | 0.6–3 mm | Module: pitch diameter over teeth |
| `wheel_teeth` | 48 | 36–96 | Teeth: of the hour wheel |
| `leaves` | 12 | 6–16 | Leaves: of the pinion that drives it |
| `star_dia` | 22 | 10–60 mm | Star: over its points |
| `blade` | 1 | 0.5–3 mm | Blades: thickness of the springs |
| `pipe_bore` | 7 | 1.5–24 mm | Pipe: inside, over the cannon pinion |
| `pipe_wall` | 1.2 | 0.6–4 mm | Pipe wall: the hour hand is pressed on it |
| `pipe_length` | 10 | 3–30 mm | Pipe length: above the wheel |

## Reproduction

```sh
y4d-spec check ./time-zone-rings --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`, `clock_jumps`, `clock_marks`).

## En español

Dos maneras de llevar una segunda hora. Para todo el mundo a la vez, un aro con veinticuatro lugares alrededor de otro de veinticuatro horas que gira una vez al día: cada lugar lee la hora que tiene al lado. Para quien viaja, una manecilla de horas que salta: su tubo tiene una estrella de doce puntas sujeta por dos muelles dentro de la rueda de horas, y la corona la mueve de hora en hora mientras los minutos siguen.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `city_ring` | Veinticuatro lugares, uno por cada hora entera desde Greenwich |
| `day_ring` | Da una vuelta al día; la mitad de noche está más alta |
| `zone_wheel` | Sus dos muelles sujetan la estrella |
| `zone_star` | Lleva la manecilla de las horas y salta de hora en hora |

El marco: milímetros, el eje de las manecillas en el origen, +z hacia quien mira, las doce hacia +y. Los dos aros descansan en z = 0, uno dentro del otro. La rueda de horas y la estrella tienen su propio z = 0, la cara inferior de las dos.

### Cómo van juntas las piezas

**El mundo.** El aro de horas gira al revés de las manecillas, una vuelta en veinticuatro horas, dentro del aro de lugares. En el sentido de las manecillas los lugares quedan cada vez más al este y los números crecen. Pon el aro de lugares con el tuyo en las doce y todas las demás horas salen bien. No aparecen los lugares que tienen media hora propia, como la India.

El aro nombra un lugar por cada hora: de Tarawa, doce horas adelante de Greenwich, a Pago Pago, once atrás. Todos conservan una sola hora durante el año, según se revisó en 2026. Los gobiernos cambian de opinión: vuelve a revisar antes de cortarlo en latón.

**Quien viaja.** El tubo de la estrella está dentro de la rueda de horas y gira con ella, sujeto por las dos narices. Empujado por la corona avanza un doceavo, una hora, y el minutero ni se entera. Una segunda manecilla de horas en una rueda común se queda en casa.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `ring_dia` | 190 | 100–320 mm | Diámetro exterior: del aro de lugares |
| `word_size` | 5 | 2–12 mm | Letras: altura de los nombres |
| `word_room` | 34 | 14–70 mm | Franja: ancho del aro de lugares |
| `hour_size` | 8 | 3–20 mm | Números: altura de las horas |
| `relief` | 0.7 | 0.3–2 mm | Relieve: de letras y números |
| `thickness` | 2 | 1–6 mm | Espesor: de los aros y la rueda |
| `play` | 0.4 | 0.2–1.2 mm | Holgura: entre piezas que giran |
| `module` | 1.2 | 0.6–3 mm | Módulo: diámetro primitivo entre dientes |
| `wheel_teeth` | 48 | 36–96 | Dientes: de la rueda de horas |
| `leaves` | 12 | 6–16 | Hojas: del piñón que la mueve |
| `star_dia` | 22 | 10–60 mm | Estrella: sobre sus puntas |
| `blade` | 1 | 0.5–3 mm | Hojas: grueso de los muelles |
| `pipe_bore` | 7 | 1.5–24 mm | Tubo: por dentro, sobre el piñón de cañón |
| `pipe_wall` | 1.2 | 0.6–4 mm | Pared del tubo: en él se aprieta la manecilla de horas |
| `pipe_length` | 10 | 3–30 mm | Largo del tubo: sobre la rueda |
