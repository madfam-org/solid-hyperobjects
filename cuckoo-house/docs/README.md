# Cuckoo clock house

The little house of a cuckoo clock: a front with a gable, a door for the bird and a hole for the hands, two roof boards that meet in a mitre, a crest of leaves, a ring of hours, and the two things that hang below, a pine-cone weight and a pendulum with a leaf.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `house` | Front, sides and floor in one piece |
| `roof_board` | Two alike, turned round |
| `back_board` | With a hole to hang it and openings for the sound |
| `leaf_crest` | Over the front end of the ridge |
| `hour_ring` | Raised figures on a wooden ring |
| `cone_weight` | Weight; hollow, to be filled |
| `leaf_pendulum` | Its hook goes over the crutch |

The frame: millimetres, +y up and +z toward the viewer, the hands' axis at the origin and the front of the house at z = 0. The left roof board is drawn; the pine cone and the pendulum have their eye and their hook at the origin

## How the parts go together

**What goes inside.** The movement stands behind the hour ring with its arbor through the round hole. The frame of `cuckoo-works` is set into the square opening, flush with the front, and glued by its edge, its bird looking out, its pipes toward the holes of the back board. The defaults fit its defaults.

**The roof.** The two boards are the same piece: turn one round to make the other. They meet in a mitre on the ridge and stand out at the front. The crest of leaves is glued over their front ends and hides the joint.

**What hangs.** The chains come down through the two round holes of the floor, the pendulum through the long one. Fill the cone with sand or shot until the clock runs, and close it with a plug. The leaf slides on its rod with friction: lower for slower, higher for faster.

**Ornament.** The leaves here are our own plain ones. Carve or print others on the same pegless back; nothing leans on them.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `wide` | 150 | 80–400 mm | Width: between the outer walls |
| `deep` | 90 | 40–240 mm | Depth: from front to back |
| `board` | 5 | 2.5–14 mm | Boards: thickness |
| `dial_dia` | 70 | 36–200 mm | Hour ring: diameter |
| `door_wide` | 52 | 16–110 mm | Bird's door: width |
| `door_high` | 52 | 16–110 mm | Door height: of the opening |
| `cone_dia` | 30 | 14–80 mm | Pine cone: diameter |
| `cone_high` | 84 | 40–220 mm | Its length: without the eye |
| `rod` | 160 | 60–500 mm | Pendulum: from hook to leaf |
| `leaf` | 44 | 20–120 mm | Leaf: length |
| `play` | 0.3 | 0.1–0.8 mm | Play: between pieces |

## Reproduction

```sh
y4d-spec check ./cuckoo-house --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`, `clock_marks`, `clock_bars`, `clock_cases`).

## En español

La casita de un reloj cucú: un frente con hastial, una puerta para el pájaro y un orificio para las manecillas, dos tablas de techo que se unen a inglete, una cresta de hojas, un anillo de horas y las dos cosas que cuelgan: una pesa de piña y un péndulo con una hoja.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `house` | Frente, lados y piso en una pieza |
| `roof_board` | Dos iguales, giradas |
| `back_board` | Con un orificio para colgarla y aberturas para el sonido |
| `leaf_crest` | Sobre el frente de la cumbrera |
| `hour_ring` | Números en relieve sobre un anillo de madera |
| `cone_weight` | Pesa; hueca, para llenarla |
| `leaf_pendulum` | Su gancho va sobre la horquilla |

El marco: milímetros, +y hacia arriba y +z hacia quien mira, el eje de las manecillas en el origen y el frente de la casita en z = 0. Se dibuja la tabla izquierda del techo; la piña y el péndulo tienen su ojo y su gancho en el origen

### Cómo van juntas las piezas

**Lo que va adentro.** La máquina se para detrás del anillo de horas con su eje por el orificio redondo. El marco de `cuckoo-works` entra en la abertura cuadrada, al ras del frente, y se pega por su orilla, con el pájaro hacia afuera y los tubos hacia los orificios del fondo. Las medidas de aquí corresponden a las suyas.

**El techo.** Las dos tablas son la misma pieza: gira una para hacer la otra. Se unen a inglete en la cumbrera y salen al frente. La cresta de hojas se pega sobre sus puntas y esconde la unión.

**Lo que cuelga.** Las cadenas bajan por los dos orificios redondos del piso, el péndulo por el largo. Llena la piña de arena o munición hasta que el reloj ande, y ciérrala con un tapón. La hoja se desliza en su varilla con fricción: más abajo atrasa, más arriba adelanta.

**Adorno.** Las hojas de aquí son nuestras, sencillas. Talla o imprime otras con la misma cara plana; nada se apoya en ellas.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `wide` | 150 | 80–400 mm | Ancho: entre las paredes de afuera |
| `deep` | 90 | 40–240 mm | Fondo: del frente al fondo |
| `board` | 5 | 2.5–14 mm | Tablas: espesor |
| `dial_dia` | 70 | 36–200 mm | Anillo de horas: diámetro |
| `door_wide` | 52 | 16–110 mm | Puerta del pájaro: ancho |
| `door_high` | 52 | 16–110 mm | Alto de la puerta: de la abertura |
| `cone_dia` | 30 | 14–80 mm | Piña: diámetro |
| `cone_high` | 84 | 40–220 mm | Su largo: sin el ojo |
| `rod` | 160 | 60–500 mm | Péndulo: del gancho a la hoja |
| `leaf` | 44 | 20–120 mm | Hoja: largo |
| `play` | 0.3 | 0.1–0.8 mm | Juego: entre piezas |
