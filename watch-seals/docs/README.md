# Crown, buttons and valve

Everything that passes through the wall of a watch case without letting water in: a crown that screws down on its tube, a button that springs back, and the one-way valve that lets helium out after a dive in a pressure chamber. Each with its gaskets, springs and clips.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how much water it keeps out.

| Mode | What it is |
| --- | --- |
| `case_tube` | Pressed into the case, threaded outside |
| `screw_crown` | Turned down, it shuts the tube |
| `crown_seal` | Between the crown and the end of its tube |
| `stem_ring` | Seals the stem even with the crown pulled out |
| `push_button` | Its cap hides the spring |
| `button_ring` | Slides in the hole with the button |
| `button_spring` | Pushes it out again |
| `snap_clip` | Keeps it from coming out |
| `valve_sleeve` | Pressed into the case |
| `valve_plunger` | Water pushes it shut, gas from inside pushes it open |
| `valve_seal` | Under the plunger's head |
| `valve_spring` | Sets the pressure at which it opens |
| `valve_clip` | Holds the spring on the plunger |

The frame: millimetres; each of the three groups stands on its own axis along z, +z away from the watch, with the flat of the case in the plane z = 0 and the inside of the wall at z = -wall. The crown is drawn screwed down, the button out, the valve shut.

## How the parts go together

**Crown.** Press the tube into the case with a drop of adhesive. Lay the ring in the groove inside the tube, push the stem of `keyless-works` through, and screw the stem's end into the crown. Turned clockwise the crown squeezes its gasket on the end of the tube.

**Button.** Slip the spring over the shaft, lay the ring in its groove, push the shaft through the wall and snap the clip on from inside. The lever it presses belongs to `chronograph-works` or to a contact.

**Helium valve.** Divers who live for days in a chamber breathe helium, whose atoms are small enough to creep past the gaskets. Coming up, the gas inside must get out before it lifts the glass. The plunger's head is outside: water pushes it shut, gas from inside pushes it open against the spring. Two flats along the stem let the gas by.

**Assembling the valve.** Press the sleeve in, set the gasket on it, put the plunger through from outside, slide the spring on from inside and close with the clip. A stiffer spring opens later.

**This is a model** at about ten times life size and is not for diving.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `wall` | 16 | 8–70 mm | Wall: of the case, from the flat to the inside |
| `stem_dia` | 7 | 2–16 mm | Stem: its diameter |
| `tube_dia` | 14 | 5–36 mm | Tube: hole in the case |
| `crown_dia` | 32 | 12–80 mm | Crown: diameter |
| `crown_long` | 20 | 9–60 mm | Crown length: outward |
| `pitch` | 3 | 1.5–8 mm | Thread: advance in one turn |
| `button_dia` | 8 | 4–24 mm | Shaft: hole in the case |
| `travel` | 5 | 2–16 mm | Travel: how far it goes in |
| `valve_dia` | 14 | 9–36 mm | Valve: hole in the case |
| `lift` | 2.5 | 1–8 mm | Lift: how far it opens |
| `seal` | 1.6 | 0.8–4 mm | Gaskets: thickness |
| `play` | 0.25 | 0.1–0.5 mm | Play: between parts that slide or turn |

## Reproduction

```sh
y4d-spec check ./watch-seals --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`, `clock_drives`, `clock_bars`, `clock_cases`).

## En español

Todo lo que atraviesa la pared de una caja de reloj sin dejar entrar el agua: una corona que se enrosca en su tubo, un pulsador que regresa solo y la válvula de un solo sentido que deja salir el helio después de un buceo en cámara de presión. Cada uno con sus juntas, resortes y seguros.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre cuánta agua detiene.

| Modo | Qué es |
| --- | --- |
| `case_tube` | Va a presión en la caja, con rosca por fuera |
| `screw_crown` | Al enroscarse cierra el tubo |
| `crown_seal` | Entre la corona y el extremo de su tubo |
| `stem_ring` | Sella la tija aun con la corona afuera |
| `push_button` | Su tapa esconde el resorte |
| `button_ring` | Se desliza en el orificio con el pulsador |
| `button_spring` | Lo regresa hacia afuera |
| `snap_clip` | Impide que se salga |
| `valve_sleeve` | Va a presión en la caja |
| `valve_plunger` | El agua lo cierra, el gas de adentro lo abre |
| `valve_seal` | Bajo la cabeza del émbolo |
| `valve_spring` | Fija la presión a la que se abre |
| `valve_clip` | Detiene el resorte en el émbolo |

El marco: milímetros; cada uno de los tres grupos está en su propio eje a lo largo de z, +z alejándose del reloj, con el plano de la caja en z = 0 y el interior de la pared en z = -wall. La corona está enroscada, el pulsador afuera y la válvula cerrada.

### Cómo van juntas las piezas

**Corona.** Mete el tubo a presión en la caja con una gota de adhesivo. Pon el aro en la ranura dentro del tubo, pasa la tija de `keyless-works` y enrosca su extremo en la corona. Al girarla como las manecillas, la corona aprieta su junta contra el extremo del tubo.

**Pulsador.** Pon el resorte en el vástago y el aro en su ranura, mete el vástago por la pared y coloca el seguro desde adentro. La palanca que empuja es de `chronograph-works` o de un contacto.

**Válvula de helio.** Los buzos que viven días en una cámara respiran helio, cuyos átomos son tan pequeños que se cuelan por las juntas. Al subir, el gas de adentro tiene que salir antes de botar el cristal. La cabeza del émbolo está afuera: el agua la cierra, y el gas de adentro la abre venciendo al resorte. Dos caras planas a lo largo del vástago dejan pasar el gas.

**Para armar la válvula.** Mete el casquillo a presión, pon la junta encima, pasa el émbolo desde afuera, desliza el resorte desde adentro y ciérralo con el seguro. Un resorte más duro abre más tarde.

**Es un modelo** de unas diez veces el tamaño real y no sirve para bucear.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `wall` | 16 | 8–70 mm | Pared: de la caja, del plano al interior |
| `stem_dia` | 7 | 2–16 mm | Tija: su diámetro |
| `tube_dia` | 14 | 5–36 mm | Tubo: orificio en la caja |
| `crown_dia` | 32 | 12–80 mm | Corona: diámetro |
| `crown_long` | 20 | 9–60 mm | Largo de la corona: hacia afuera |
| `pitch` | 3 | 1.5–8 mm | Rosca: avance en una vuelta |
| `button_dia` | 8 | 4–24 mm | Vástago: orificio en la caja |
| `travel` | 5 | 2–16 mm | Recorrido: cuánto entra |
| `valve_dia` | 14 | 9–36 mm | Válvula: orificio en la caja |
| `lift` | 2.5 | 1–8 mm | Apertura: cuánto abre |
| `seal` | 1.6 | 0.8–4 mm | Juntas: espesor |
| `play` | 0.25 | 0.1–0.5 mm | Juego: entre piezas que deslizan o giran |
