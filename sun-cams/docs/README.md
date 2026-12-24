# Sun Cams

Three cams that turn once a year and tell about the sun. One shows how far a sundial runs ahead of a clock or behind it, up to a quarter of an hour. The other two show when the sun rises and sets at a chosen latitude. One lever reads them all and points at a scale of minutes or of hours.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `equation_cam` | Sun time less clock time, through the year |
| `sunrise_cam` | When the sun rises, through the year |
| `sunset_cam` | When the sun sets, through the year |
| `sun_lever` | A finger on one side, a pointer on the other |
| `minute_scale` | From a quarter of an hour behind to a little more ahead |
| `hour_scale` | Marks every quarter of an hour, for sunrise or sunset |

The frame: millimetres, +z toward the viewer, every part where it works, on the first of January: the cams' axis at the origin, the lever's pivot to the left of it, the scale farther to the left. Each cam lies on z = 0, and only one is in place at a time.

## How the parts go together

One lever serves the three cams. Put one cam on an arbor that turns clockwise once a year, let the finger ride on its edge, and set the scale that goes with it behind the pointer. For all three at once, make three levers.

**The pointer moves against the finger.** When the finger rises, the pointer falls. The scales take that into account.

**Equation of time.** The minute scale runs from 16 minutes behind to 18 ahead, with a longer mark every five and the longest at zero. Upward is "the sun is ahead of the clock". The largest values come in early November, 16 minutes ahead, and in the middle of February, 14 behind. The formula agrees with the almanac to within about half a minute.

**Sunrise and sunset.** The times are for the middle of a time zone, with the usual correction for the air's bending of light. A place to the east of that middle line sees both earlier, four minutes for each degree. The longest mark on the hour scale is six o'clock, in the morning or in the evening, and there is a mark for every quarter of an hour. Later is upward.

The twelve marks near the cam's bore show where each month begins, and the long one is January. On the first of January it stands under the finger.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `latitude` | 20 | -60–60° | Latitude: north is positive: Mexico City 19, Madrid 40, Buenos Aires -35 |
| `hour_span` | 4 | 2–14 mm | Hours on the scale: of sunrise or sunset: more for a place far from the equator |
| `low_dia` | 44 | 20–200 mm | Smallest diameter: of every cam, where the lever is lowest |
| `thickness` | 3 | 1–8 mm | Thickness: of cams, lever and scales |
| `bore` | 6 | 1.5–16 mm | Bores: of cams and lever |
| `months` | 0.8 | 0.3–2 mm | Month marks: height of the marks on the cams |
| `arm` | 60 | 25–160 mm | Finger arm: from the pivot to the finger |
| `pointer` | 90 | 30–260 mm | Pointer: from the pivot to the tip of the pointer |
| `swing` | 18 | 8–30° | Swing: of the lever over a whole scale |
| `nose` | 4 | 1.5–12 mm | Finger: diameter of the round finger |
| `screw_dia` | 3 | 1.5–6 mm | Screws: of the scales |

## Reproduction

```sh
y4d-spec check ./sun-cams --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`, `clock_cams`, `clock_marks`).

## En español

Tres levas que dan una vuelta al año y cuentan del sol. Una muestra cuánto se adelanta o se atrasa un reloj de sol frente a uno de manecillas: hasta un cuarto de hora. Las otras dos muestran a qué hora sale y se pone el sol en la latitud elegida. Una sola palanca las lee todas y señala una escala de minutos o de horas.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `equation_cam` | Hora del sol menos hora del reloj, a lo largo del año |
| `sunrise_cam` | A qué hora sale el sol, a lo largo del año |
| `sunset_cam` | A qué hora se pone el sol, a lo largo del año |
| `sun_lever` | Un dedo de un lado, un índice del otro |
| `minute_scale` | De un cuarto de hora de atraso a un poco más de adelanto |
| `hour_scale` | Marcas cada cuarto de hora, para la salida o la puesta |

El marco: milímetros, +z hacia quien mira, cada pieza donde trabaja, el primero de enero: el eje de las levas en el origen, el pivote de la palanca a su izquierda, la escala más a la izquierda. Cada leva descansa en z = 0, y sólo una está puesta a la vez.

### Cómo van juntas las piezas

Una sola palanca sirve a las tres levas. Pon una leva en un eje que dé una vuelta al año en el sentido de las manecillas, deja que el dedo se apoye en su borde y coloca detrás del índice la escala que le toca. Para las tres a la vez, haz tres palancas.

**El índice se mueve al revés que el dedo.** Cuando el dedo sube, el índice baja. Las escalas ya lo toman en cuenta.

**Ecuación del tiempo.** La escala de minutos va de 16 minutos de atraso a 18 de adelanto, con una marca más larga cada cinco y la más larga en cero. Hacia arriba es «el sol va adelante del reloj». Los valores más grandes llegan a principios de noviembre, 16 minutos adelante, y a mediados de febrero, 14 atrás. La fórmula coincide con el almanaque a cosa de medio minuto.

**Salida y puesta del sol.** Las horas son para el centro de un huso horario, con la corrección usual por cómo el aire dobla la luz. Un lugar al este de esa línea ve las dos más temprano, cuatro minutos por cada grado. La marca más larga de la escala de horas son las seis, de la mañana o de la tarde, y hay una marca cada cuarto de hora. Más tarde es hacia arriba.

Las doce marcas cerca del orificio de la leva muestran dónde empieza cada mes, y la larga es enero. El primero de enero queda debajo del dedo.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `latitude` | 20 | -60–60° | Latitud: norte es positivo: Ciudad de México 19, Madrid 40, Buenos Aires -35 |
| `hour_span` | 4 | 2–14 mm | Horas en la escala: de salida o puesta: más para un lugar lejos del ecuador |
| `low_dia` | 44 | 20–200 mm | Diámetro menor: de cada leva, donde la palanca está más baja |
| `thickness` | 3 | 1–8 mm | Espesor: de levas, palanca y escalas |
| `bore` | 6 | 1.5–16 mm | Orificios: de levas y palanca |
| `months` | 0.8 | 0.3–2 mm | Marcas de los meses: altura de las marcas en las levas |
| `arm` | 60 | 25–160 mm | Brazo del dedo: del pivote al dedo |
| `pointer` | 90 | 30–260 mm | Índice: del pivote a la punta del índice |
| `swing` | 18 | 8–30° | Giro: de la palanca sobre toda la escala |
| `nose` | 4 | 1.5–12 mm | Dedo: diámetro del dedo redondo |
| `screw_dia` | 3 | 1.5–6 mm | Tornillos: de las escalas |
