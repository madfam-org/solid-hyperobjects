# Torsion Pendulum

The pendulum of the clocks that run a year on one winding. Four balls hang from a thin ribbon and turn slowly one way and back: it is the twist of the ribbon that returns them, not gravity. A fork near the top of the ribbon tells the escapement when to let a tooth go. Turning the balls inward makes it quicker.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `ball_pendulum` | A hub with its arms and balls |
| `ribbon` | The thin strip that twists, with a block at each end |
| `ribbon_fork` | It clips on the ribbon and holds the pin of the pallets between its tines |
| `ribbon_hanger` | It holds the top block, and turns on its screw to set the beat |

The frame: millimetres, every part hanging where it works on the z axis, z up: the middle of the balls lies on z = 0. The ribbon's flat side faces ±y, and the fork reaches along +x.

## How the parts go together

**Hanging it.** The ribbon's lower block drops into the slot on top of the hub and a pin goes through both. The upper block hangs from a pin in the hanger. The fork slides onto the ribbon from the side, a little under the upper block, and a screw closes it.

**Setting it.** Turn the hanger until the ticks on both sides come after the same turn of the balls. Raising the fork gives the pallets a longer swing.

**The time it takes.** Slower with heavy balls far from the axis, quicker with a short, thick ribbon. The thickness counts by its cube, so a ribbon is thinned by a hair to regulate the clock.

**Heat.** A steel ribbon grows softer when it warms and the clock loses. That is why later ones use an alloy whose stiffness hardly changes.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `balls` | 4 | 3–6 | Balls: how many |
| `ball_dia` | 22 | 6–60 mm | Ball: diameter of each |
| `swing_dia` | 58 | 20–200 mm | Circle of the balls: through the middle of all of them: smaller is quicker |
| `strip_long` | 120 | 30–300 mm | Ribbon length: between its two blocks |
| `strip_wide` | 3 | 1–12 mm | Ribbon width: real ones measure less than a millimetre |
| `strip` | 0.6 | 0.2–2 mm | Ribbon thickness: half as thick is eight times softer |
| `pin_dia` | 1.6 | 0.6–5 mm | Pin: of the pallets, and those that hold the blocks |
| `tine` | 14 | 5–40 mm | Tines: how far they reach from the ribbon |
| `play` | 0.2 | 0.1–0.6 mm | Play: round pins and blocks |

## Reproduction

```sh
y4d-spec check ./torsion-pendulum --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`).

## En español

El péndulo de los relojes que caminan un año con una sola cuerda. Cuatro bolas cuelgan de una cinta delgada y giran despacio de un lado al otro: lo que las regresa es la torsión de la cinta, no la gravedad. Una horquilla cerca de lo alto de la cinta le avisa al escape cuándo soltar un diente. Acercar las bolas al centro lo hace más rápido.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `ball_pendulum` | Un centro con sus brazos y sus bolas |
| `ribbon` | La tira delgada que se tuerce, con un bloque en cada extremo |
| `ribbon_fork` | Se prende de la cinta y lleva el perno de las paletas entre sus puntas |
| `ribbon_hanger` | Sostiene el bloque de arriba, y gira en su tornillo para ajustar el latido |

El marco: milímetros, cada pieza colgada donde trabaja sobre el eje z, z hacia arriba: el centro de las bolas queda en z = 0. La cara plana de la cinta mira hacia ±y, y la horquilla sale por +x.

### Cómo van juntas las piezas

**Cómo se cuelga.** El bloque de abajo de la cinta entra en la ranura de arriba del centro y un perno atraviesa los dos. El bloque de arriba cuelga de un perno en el colgante. La horquilla entra en la cinta de lado, un poco debajo del bloque de arriba, y un tornillo la cierra.

**Cómo se ajusta.** Gira el colgante hasta que el tic de cada lado llegue después de la misma vuelta de las bolas. Subir la horquilla da más recorrido a las paletas.

**Cuánto tarda.** Más despacio con bolas pesadas y lejos del eje, más rápido con una cinta corta y gruesa. El espesor cuenta por su cubo, así que la cinta se adelgaza un pelo para regular el reloj.

**El calor.** Una cinta de acero se ablanda cuando se calienta y el reloj se atrasa. Por eso las más nuevas son de una aleación cuya rigidez casi no cambia.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `balls` | 4 | 3–6 | Bolas: cuántas |
| `ball_dia` | 22 | 6–60 mm | Bola: diámetro de cada una |
| `swing_dia` | 58 | 20–200 mm | Círculo de las bolas: por el centro de todas: más chico es más rápido |
| `strip_long` | 120 | 30–300 mm | Largo de la cinta: entre sus dos bloques |
| `strip_wide` | 3 | 1–12 mm | Ancho de la cinta: las de verdad miden menos de un milímetro |
| `strip` | 0.6 | 0.2–2 mm | Espesor de la cinta: con la mitad de espesor es ocho veces más suave |
| `pin_dia` | 1.6 | 0.6–5 mm | Perno: de las paletas, y los que sujetan los bloques |
| `tine` | 14 | 5–40 mm | Puntas: cuánto salen de la cinta |
| `play` | 0.2 | 0.1–0.6 mm | Juego: alrededor de pernos y bloques |
