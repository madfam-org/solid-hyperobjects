# Motion Work

The three small parts behind every dial that make one arbor drive two hands. The cannon pinion sits on the centre arbor and carries the minute hand; it turns a minute wheel off to one side; and the minute wheel's own pinion turns the hour wheel, whose pipe rides on the cannon and carries the hour hand, once in twelve hours or once in twenty-four.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `cannon_pinion` | Friction-tight on the centre arbor, with the seat of the minute hand on top |
| `minute_wheel` | The wheel off to one side, with its own pinion |
| `hour_wheel` | The wheel whose pipe carries the hour hand |

The frame: millimetres, every part on its own axis, all at the heights they work at: z = 0 is the lower face of the cannon pinion and of the minute wheel. In both wheels a tooth stands on +x, and in both pinions a leaf.

## How the parts go together

The cannon pinion and the hour wheel share the centre; the minute wheel stands `module * cannon_leaves * (1 + first) / 2` away, where `first` is 3 on a twelve-hour dial and 4 on a twenty-four. The second pair must span the same distance with other counts, so its module is not a round number: `family.py` works it out.

Three times four is twelve: the minute wheel turns a third as fast as the minute hand, and the hour wheel a quarter as fast as that. On a 24-hour dial it is four times six.

The cannon pinion only grips its arbor by friction. That is how a clock is set: turn the minute hand and all three parts follow, while the train behind keeps its time. The seat of the minute hand has two flats, so that it goes on one way only.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `dial_hours` | 12 | 12–24 | Hours on the dial: one turn of the hour hand |
| `module` | 1.2 | 0.5–3 mm | Module: size of the cannon pinion's teeth |
| `cannon_leaves` | 12 | 10–16 | Cannon pinion leaves: the minute wheel has three times as many, or four on a 24-hour dial |
| `minute_leaves` | 10 | 8–14 | Minute pinion leaves: the hour wheel has four times as many, or six on a 24-hour dial |
| `thickness` | 2.5 | 1–6 mm | Wheel thickness: of both wheels |
| `arbor_dia` | 4 | 1–12 mm | Centre arbor: the cannon pinion grips it |
| `post_dia` | 3 | 1–10 mm | Post: the minute wheel turns on it |
| `wall` | 1.2 | 0.8–4 mm | Pipe walls: of the cannon and of the hour pipe |
| `play` | 0.2 | 0.1–0.6 mm | Running play: between parts that turn on each other |
| `hour_pipe` | 8 | 3–30 mm | Hour pipe: height above its wheel |
| `minute_seat` | 4 | 2–15 mm | Minute hand seat: part of the cannon that stands above the hour pipe |

## Reproduction

```sh
y4d-spec check ./motion-work --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

Las tres piezas pequeñas detrás de toda carátula que hacen que un solo eje mueva dos manecillas. El piñón de cañón va sobre el eje central y lleva el minutero; mueve una rueda de minutos que está a un lado; y el piñón de esa rueda mueve la rueda de horas, cuyo tubo gira sobre el cañón y lleva la manecilla de las horas, una vuelta cada doce horas o cada veinticuatro.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `cannon_pinion` | A fricción sobre el eje central, con el asiento del minutero arriba |
| `minute_wheel` | La rueda que va a un lado, con su propio piñón |
| `hour_wheel` | La rueda cuyo tubo lleva la manecilla de las horas |

El marco: milímetros, cada pieza en su propio eje y todas a la altura a la que trabajan: z = 0 es la cara inferior del piñón de cañón y de la rueda de minutos. En las dos ruedas hay un diente sobre +x, y en los dos piñones una hoja.

### Cómo van juntas las piezas

El piñón de cañón y la rueda de horas comparten el centro; la rueda de minutos está a `module * cannon_leaves * (1 + primera) / 2`, donde `primera` es 3 en una carátula de doce horas y 4 en una de veinticuatro. El segundo par debe cubrir la misma distancia con otros números, así que su módulo no es redondo: `family.py` lo calcula.

Tres por cuatro son doce: la rueda de minutos gira a un tercio de la velocidad del minutero, y la de horas a un cuarto de esa. En una carátula de 24 horas son cuatro por seis.

El piñón de cañón sólo aprieta su eje por fricción. Así se pone en hora un reloj: gira el minutero y las tres piezas lo siguen, mientras el rodaje de atrás conserva su marcha. El asiento del minutero tiene dos caras planas, para que entre de una sola manera.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `dial_hours` | 12 | 12–24 | Horas de la carátula: una vuelta de la manecilla de las horas |
| `module` | 1.2 | 0.5–3 mm | Módulo: tamaño de los dientes del piñón de cañón |
| `cannon_leaves` | 12 | 10–16 | Hojas del piñón de cañón: la rueda de minutos tiene tres veces más, o cuatro en carátula de 24 horas |
| `minute_leaves` | 10 | 8–14 | Hojas del piñón de minutos: la rueda de horas tiene cuatro veces más, o seis en carátula de 24 horas |
| `thickness` | 2.5 | 1–6 mm | Espesor de las ruedas: de las dos ruedas |
| `arbor_dia` | 4 | 1–12 mm | Eje central: el piñón de cañón lo aprieta |
| `post_dia` | 3 | 1–10 mm | Poste: la rueda de minutos gira sobre él |
| `wall` | 1.2 | 0.8–4 mm | Paredes de los tubos: del cañón y del tubo de las horas |
| `play` | 0.2 | 0.1–0.6 mm | Juego: entre piezas que giran una sobre otra |
| `hour_pipe` | 8 | 3–30 mm | Tubo de las horas: altura sobre su rueda |
| `minute_seat` | 4 | 2–15 mm | Asiento del minutero: parte del cañón que sale sobre el tubo de las horas |
