# Automatic Winding

A watch that winds itself from the movement of the arm. A half-round weight swings on its hub. Under the hub sits an eccentric, and a lever with two claws rides on it: one claw pushes a toothed wheel, the other pulls it, so the wheel advances whichever way the weight turns. A one-way wheel shows the other way to do it.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `winding_rotor` | The weight, with the eccentric under its hub |
| `pawl_lever` | One claw pushes, one pulls |
| `pawl_wheel` | Fine slanted teeth; its arbor winds the mainspring |
| `oneway_rim` | Slanted teeth inside, a plain outside for a gear |
| `oneway_hub` | Three springy arms that catch the rim one way and slip the other |

The frame: millimetres, +z toward the back of the watch, every part where it works: the rotor's axis at the origin, the pawl wheel on +x, lever and wheel on z = 0 and the rotor over them. The one-way wheel stands alone, with both its parts on z = 0 round the origin.

## How the parts go together

Rotor, lever and wheel share one frame, so they go together as they come. They are drawn with the eccentric at the far end of its stroke: the upper claw is about to push, the lower one has just finished pulling.

**What a turn gives.** The lever goes forward and back once for each turn of the rotor, and each claw takes one tooth or more every time. With 48 teeth, that is about twenty-four turns of the rotor for one of the wheel. The train after it must be slow: a mainspring asks for hundreds of turns of the rotor.

**The claws are springs.** On their way back they climb over the slanted sides of the teeth, so they must bend. Print them flat, in a plastic that bends without breaking, and make them thinner if they feel stiff.

**The wheel needs a click** to keep it from running back: use the ratchet pawl of the Commons on the winding arbor.

**The one-way wheel** goes inside a gear of the gears family. Two of them, meshing with each other, do the work of the lever: whichever way the rotor turns, one catches while the other slips.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `rotor_dia` | 150 | 40–300 mm | Rotor: diameter of the circle it sweeps |
| `rim_height` | 6 | 1.5–16 mm | Weight: height of the heavy rim |
| `bore` | 5 | 1.5–14 mm | Bores: of rotor, wheel and one-way hub |
| `eccentric_dia` | 13 | 5–40 mm | Eccentric: diameter |
| `throw` | 2.4 | 0.6–8 mm | Throw: from the hub's axis to the eccentric's |
| `teeth` | 48 | 24–100 | Teeth: of the pawl wheel |
| `wheel_dia` | 56 | 16–140 mm | Wheel: over its teeth |
| `centre` | 62 | 24–160 mm | Centre distance: from the rotor's axis to the wheel's |
| `arm_wide` | 2 | 0.8–6 mm | Claws: width of the lever's two arms, which must bend a little |
| `thickness` | 2.5 | 1–6 mm | Thickness: of lever, wheels and rotor plate |
| `ring_dia` | 44 | 18–120 mm | Rim: diameter outside |
| `ring_teeth` | 24 | 12–60 | Rim teeth: inside, a multiple of three |

## Reproduction

```sh
y4d-spec check ./automatic-winding --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

Un reloj que se da cuerda con el movimiento del brazo. Una pesa de medio círculo gira en su cubo. Bajo el cubo hay una excéntrica, y sobre ella monta una palanca con dos garras: una empuja una rueda dentada y la otra la jala, así que la rueda avanza gire hacia donde gire la pesa. Una rueda de un solo sentido muestra la otra manera de lograrlo.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `winding_rotor` | La pesa, con la excéntrica bajo su cubo |
| `pawl_lever` | Una garra empuja, la otra jala |
| `pawl_wheel` | Dientes finos inclinados; su eje da cuerda al muelle real |
| `oneway_rim` | Dientes inclinados por dentro, liso por fuera para un engrane |
| `oneway_hub` | Tres brazos flexibles que atoran el aro en un sentido y resbalan en el otro |

El marco: milímetros, +z hacia la tapa del reloj, cada pieza donde trabaja: el eje del rotor en el origen, la rueda de las garras en +x, palanca y rueda en z = 0 y el rotor encima. La rueda de un solo sentido va aparte, con sus dos piezas en z = 0 alrededor del origen.

### Cómo van juntas las piezas

Rotor, palanca y rueda comparten un marco, así que van juntas tal como salen. Están dibujadas con la excéntrica al final de su carrera: la garra de arriba está por empujar y la de abajo acaba de jalar.

**Qué da una vuelta.** La palanca va y viene una vez por cada vuelta del rotor, y cada garra toma un diente o más cada vez. Con 48 dientes son unas veinticuatro vueltas del rotor por una de la rueda. El tren que sigue debe ser lento: un muelle real pide cientos de vueltas del rotor.

**Las garras son resortes.** De regreso se suben por el lado inclinado de los dientes, así que deben doblarse. Imprímelas acostadas, en un plástico que se doble sin romperse, y hazlas más delgadas si se sienten duras.

**La rueda necesita un trinquete** que no la deje regresar: usa el trinquete del Commons en el eje de la cuerda.

**La rueda de un solo sentido** va dentro de un engrane de la familia de engranes. Dos de ellas, engranadas entre sí, hacen el trabajo de la palanca: gire hacia donde gire el rotor, una atora mientras la otra resbala.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `rotor_dia` | 150 | 40–300 mm | Rotor: diámetro del círculo que barre |
| `rim_height` | 6 | 1.5–16 mm | Pesa: altura de la orilla pesada |
| `bore` | 5 | 1.5–14 mm | Orificios: del rotor, la rueda y el cubo de un solo sentido |
| `eccentric_dia` | 13 | 5–40 mm | Excéntrica: diámetro |
| `throw` | 2.4 | 0.6–8 mm | Desplazamiento: del eje del cubo al de la excéntrica |
| `teeth` | 48 | 24–100 | Dientes: de la rueda de las garras |
| `wheel_dia` | 56 | 16–140 mm | Rueda: sobre sus dientes |
| `centre` | 62 | 24–160 mm | Distancia entre ejes: del eje del rotor al de la rueda |
| `arm_wide` | 2 | 0.8–6 mm | Garras: ancho de los dos brazos de la palanca, que deben doblarse un poco |
| `thickness` | 2.5 | 1–6 mm | Espesor: de la palanca, las ruedas y la placa del rotor |
| `ring_dia` | 44 | 18–120 mm | Aro: diámetro por fuera |
| `ring_teeth` | 24 | 12–60 | Dientes del aro: por dentro, múltiplo de tres |
