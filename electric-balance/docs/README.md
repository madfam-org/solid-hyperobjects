# Electric Balance

The first electric watches turned the old order round. Here the train does not push the balance: the balance pushes the train. A coil on its rim passes between magnets, a contact lets the battery's current through for an instant at each swing, and the balance is kicked on its way. Its pin rocks a lever whose two pallets push a saw-toothed wheel half a tooth with each swing.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `coil_balance` | A rim with a flat coil on one side and a weight on the other |
| `drive_roller` | Its pin rocks the lever at each swing |
| `index_lever` | A fork at one end and two pushing pallets at the other |
| `index_wheel` | The first wheel of the train: one tooth for each full beat |
| `field_yoke` | Two pairs of poles on an iron clamp, with room for the coil |
| `contact_spring` | A pin under the balance touches it once in each swing |

The frame: millimetres, +z toward the viewer, every part where it works and at its height: the lever's axis at the origin with the fork along +y, the index wheel below it, the balance above it with its coil at rest between the magnets. The lever is drawn in the middle of its swing.

## How the parts go together

**How it goes.** The balance swings on its hairspring, from the balance and spring family. Near the middle of each swing its pin enters the fork and carries the lever across. One pallet leaves the wheel; the other comes down on the long slope of a tooth, half a step from its foot, and pushes the wheel until it reaches the bottom. The next swing does the same on the other side: one tooth for each beat there and back, always the same way.

**Between two pushes** both pallets are out of the wheel, so it needs a light friction spring on its arbor to stay where it was left.

**The kick.** The current goes in through the hairspring and out through the contact spring. The pin under the balance touches that spring just as the coil enters the magnets, and the coil is pushed out of them. The contact was the weak part of these watches: it wore, and it burned. The transistor, and then the tuning fork and the quartz crystal, took its place.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `teeth` | 30 | 18–60 | Teeth: of the index wheel |
| `wheel_dia` | 46 | 20–120 mm | Index wheel: over its points |
| `swing` | 13 | 8–20° | Lever swing: from side to side |
| `fork_length` | 38 | 14–100 mm | Fork: from the lever's axis to the balance pin |
| `lift` | 54 | 36–76° | Lift: how far the balance turns while it holds the lever |
| `pin_dia` | 3.6 | 1.5–9 mm | Balance pin: its diameter |
| `play` | 0.25 | 0.1–0.6 mm | Play: wherever something passes |
| `thickness` | 2.4 | 1–6 mm | Thickness: of lever and wheel |
| `balance_dia` | 84 | 40–220 mm | Balance: outside of the rim |
| `rim` | 4 | 1.5–12 mm | Rim: its width and its height |
| `gap` | 1 | 0.4–3 mm | Gap: between the coil and each magnet |
| `bore` | 3 | 1–10 mm | Bores: of lever, wheel and roller |

## Reproduction

```sh
y4d-spec check ./electric-balance --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_levers`, `clock_wheels`).

The fork and the roller are turned together by `tools/escapement/verify_fork.py`, on every pull request, for the defaults, the presets and a hundred sets of parameters drawn at random from those the manifest accepts. Nothing may overlap: not the guard finger, not the pin as it leaves the slot, not the middle of the roller. It is a check of shape, on flat cuts of the cartridge's own geometry. The index wheel is not part of it.

## En español

Los primeros relojes eléctricos de pulsera voltearon el orden de siempre. Aquí el rodaje no empuja al volante: el volante empuja al rodaje. Una bobina en su aro pasa entre imanes, un contacto deja pasar la corriente de la pila un instante en cada oscilación, y el volante recibe un empujón. Su perno mece una palanca cuyas dos paletas empujan media diente por oscilación a una rueda de dientes de sierra.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `coil_balance` | Un aro con una bobina plana de un lado y un peso del otro |
| `drive_roller` | Su perno mece la palanca en cada oscilación |
| `index_lever` | Una horquilla en un extremo y dos paletas que empujan en el otro |
| `index_wheel` | La primera rueda del rodaje: un diente por cada latido completo |
| `field_yoke` | Dos pares de polos en una abrazadera de hierro, con lugar para la bobina |
| `contact_spring` | Un perno bajo el volante lo toca una vez en cada oscilación |

El marco: milímetros, +z hacia quien mira, cada pieza donde trabaja y a su altura: el eje de la palanca en el origen con la horquilla hacia +y, la rueda de avance debajo, el volante arriba con su bobina en reposo entre los imanes. La palanca está dibujada a la mitad de su giro.

### Cómo van juntas las piezas

**Cómo camina.** El volante oscila con su espiral, de la familia del volante y espiral. Cerca de la mitad de cada oscilación su perno entra en la horquilla y lleva la palanca al otro lado. Una paleta sale de la rueda; la otra baja sobre la pendiente larga de un diente, a medio paso de su pie, y empuja la rueda hasta llegar al fondo. La siguiente oscilación hace lo mismo del otro lado: un diente por cada ida y vuelta, siempre hacia el mismo lado.

**Entre dos empujes** las dos paletas están fuera de la rueda, así que su eje necesita un resorte de fricción ligero para quedarse donde la dejaron.

**El empujón.** La corriente entra por la espiral y sale por el resorte de contacto. El perno bajo el volante toca ese resorte justo cuando la bobina entra entre los imanes, y la bobina sale empujada. El contacto era la parte débil de estos relojes: se gastaba y se quemaba. El transistor, y después el diapasón y el cristal de cuarzo, tomaron su lugar.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `teeth` | 30 | 18–60 | Dientes: de la rueda de avance |
| `wheel_dia` | 46 | 20–120 mm | Rueda de avance: sobre sus puntas |
| `swing` | 13 | 8–20° | Giro de la palanca: de lado a lado |
| `fork_length` | 38 | 14–100 mm | Horquilla: del eje de la palanca al perno del volante |
| `lift` | 54 | 36–76° | Levantamiento: cuánto gira el volante mientras mueve la palanca |
| `pin_dia` | 3.6 | 1.5–9 mm | Perno del volante: su diámetro |
| `play` | 0.25 | 0.1–0.6 mm | Juego: donde algo pasa |
| `thickness` | 2.4 | 1–6 mm | Espesor: de la palanca y la rueda |
| `balance_dia` | 84 | 40–220 mm | Volante: por fuera del aro |
| `rim` | 4 | 1.5–12 mm | Aro: su ancho y su altura |
| `gap` | 1 | 0.4–3 mm | Entrehierro: entre la bobina y cada imán |
| `bore` | 3 | 1–10 mm | Orificios: de la palanca, la rueda y el platillo |
