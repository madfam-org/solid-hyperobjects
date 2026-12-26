# Sundial

Two sundials for your own latitude: one that lies flat in a garden and one that hangs on a wall. Each is a plate with its hour lines cut in, and a style that points at the pole of the sky, so that its shadow falls on the same line at the same hour all year.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `flat_dial` | Lies level, its noon line toward the pole |
| `flat_style` | Rises at the angle of the latitude |
| `wall_dial` | Hangs plumb, facing the noon sun |
| `wall_style` | Leans out from the wall |

The frame: millimetres, the plate's face at z = 0 and its middle at the origin. On the flat dial noon lies toward +y, which must point to the pole in your half of the world; on the wall dial noon lies toward -y, straight down, and +z leaves the wall

## How the parts go together

**The style** is the slanted upper edge. It has to lie along the axis on which the Earth turns: on the flat dial it rises at your latitude, on the wall dial it leans out by what is left of a right angle. The base has two tabs that go through the plate; glue them from behind.

**The lines.** The sun turns 15 degrees an hour round the style. On the flat plate the shadow's angle from noon has a tangent of `sin(latitude)` times that of the sun's angle; on the wall it is `cos(latitude)`. Morning is read from one upper edge of the style and afternoon from the other, so the two halves of the dial stand apart by its thickness.

**Setting it up.** Lay the flat dial level, the wall dial plumb, and turn the noon line to true north or south, not to the compass needle. The wall dial is for a wall that faces the noon sun squarely.

**Between the tropics** the sun stands on the other side of the zenith for some weeks at midsummer. The flat dial still works; the wall dial then gets no sun at noon.

**Sun time and clock time.** With `east` at 0 the dial shows the sun's own time. Give the degrees between your place and your zone's meridian and the lines are shifted to clock time. What remains is the equation of time, up to 16 minutes, which `sun-cams` draws; and summer time where it is used.

**For another latitude** tilt the whole plate toward the pole by the difference. `sail-sundial` is the third kind, with its plate square to the style.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `latitude` | 19.5 | 8–70° | Latitude: north or south of the equator |
| `southern` | 0 | 0–1 | Southern half: 1 south of the equator: the hours run the other way |
| `east` | 0 | -20–20° | East of the meridian: of your time zone; 0 shows the sun's own time |
| `plate_dia` | 160 | 60–500 mm | Plate: diameter |
| `plate` | 6 | 2–30 mm | Thickness: of the plate |
| `depth` | 1 | 0.4–4 mm | Lines: depth of lines and figures |
| `halves` | 1 | 0–1 | Half hours: 1 marks them with short lines |
| `style_thick` | 4 | 1.5–20 mm | Style: thickness |
| `screw_dia` | 4 | 2–12 mm | Screws: holes in the plates |
| `play` | 0.2 | 0–0.6 mm | Play: of the style in its slots |

## Reproduction

```sh
y4d-spec check ./sundial --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`, `clock_marks`, `clock_cases`).

## En español

Dos relojes de sol para tu propia latitud: uno acostado en un jardín y otro colgado en un muro. Cada uno es una placa con sus líneas horarias grabadas y un estilo que apunta al polo del cielo, para que su sombra caiga en la misma línea a la misma hora todo el año.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `flat_dial` | Va a nivel, con la línea del mediodía hacia el polo |
| `flat_style` | Se levanta con el ángulo de la latitud |
| `wall_dial` | Va a plomo, de cara al sol del mediodía |
| `wall_style` | Sale del muro hacia abajo |

El marco: milímetros, la cara de la placa en z = 0 y su centro en el origen. En la carátula plana el mediodía queda hacia +y, que debe apuntar al polo de tu hemisferio; en la de muro queda hacia -y, derecho hacia abajo, y +z sale del muro

### Cómo van juntas las piezas

**El estilo** es la orilla inclinada de arriba. Debe quedar a lo largo del eje en que gira la Tierra: en la carátula plana sube con tu latitud, en la de muro sale con lo que falta para un ángulo recto. La base tiene dos lengüetas que atraviesan la placa; pégalas por atrás.

**Las líneas.** El sol gira 15 grados por hora alrededor del estilo. En la placa plana, la tangente del ángulo de la sombra desde el mediodía es `sin(latitud)` por la del ángulo del sol; en el muro es `cos(latitud)`. La mañana se lee con una orilla de arriba del estilo y la tarde con la otra, así que las dos mitades de la carátula quedan separadas por su espesor.

**Para colocarlo.** Pon la carátula plana a nivel, la de muro a plomo, y dirige la línea del mediodía al norte o sur verdadero, no al de la brújula. La de muro es para un muro que mira de frente al sol del mediodía.

**Entre los trópicos** el sol pasa del otro lado del cenit durante algunas semanas a mediados del verano. La carátula plana sigue sirviendo; la de muro no recibe sol al mediodía en esas semanas.

**Hora del sol y hora del reloj.** Con `east` en 0 la carátula muestra la hora propia del sol. Escribe los grados entre tu lugar y el meridiano de tu huso y las líneas se recorren a la hora del reloj. Queda la ecuación del tiempo, hasta 16 minutos, que dibuja `sun-cams`; y el horario de verano donde se use.

**Para otra latitud** inclina toda la placa hacia el polo lo que haya de diferencia. `sail-sundial` es la tercera clase, con la placa en ángulo recto con el estilo.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `latitude` | 19.5 | 8–70° | Latitud: al norte o al sur del ecuador |
| `southern` | 0 | 0–1 | Hemisferio sur: 1 al sur del ecuador: las horas corren al revés |
| `east` | 0 | -20–20° | Al este del meridiano: de tu huso horario; 0 muestra la hora del sol |
| `plate_dia` | 160 | 60–500 mm | Placa: diámetro |
| `plate` | 6 | 2–30 mm | Espesor: de la placa |
| `depth` | 1 | 0.4–4 mm | Líneas: profundidad de líneas y números |
| `halves` | 1 | 0–1 | Medias horas: 1 las marca con líneas cortas |
| `style_thick` | 4 | 1.5–20 mm | Estilo: espesor |
| `screw_dia` | 4 | 2–12 mm | Tornillos: orificios en las placas |
| `play` | 0.2 | 0–0.6 mm | Juego: del estilo en sus ranuras |
