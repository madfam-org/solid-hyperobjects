# Pin-Pallet Escapement

The lever escapement of cheap alarm clocks and pocket watches: in place of shaped jewels the lever carries two plain round pins, and all the push comes from the slope of the wheel's teeth. It needs no jeweller, which is why it could be made by the million. The teeth are computed from the pins, the lift, the lock and the drop. It works with the double roller of the lever escapement of this commons, made for the same fork.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `wheel` | The wheel; the slopes of its teeth give all the push |
| `lever` | The lever: two pins, the fork and the guard finger |

The frame: millimetres, +z toward the viewer: the wheel's origin is on its axis on the lower face; the lever's is on its arbor on the lower face, with the fork toward +y and the two pins hanging below. The wheel turns clockwise seen from +z.

## How the parts go together

With the wheel at the origin, the lever's arbor stands on +y at `D = (outer_dia / 2) / cos(half)`, where `half = 2.5 * 180 / teeth` degrees. The lever lies above the wheel, `thickness + play` higher, so its arms never meet the teeth: only the pins reach down between them.

The roller is the `roller` mode of `lever-escapement`, with the same `fork_length`, `swing`, `balance_lift` and `play`, and with its `pin_dia` equal to `impulse_pin`. Its staff stands at `D + fork_length * (cos(swing / 2) + sin(swing / 2) / tan(balance_lift / 2))`.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `teeth` | 15 | 12–18 | Teeth: fifteen is the usual number |
| `outer_dia` | 80 | 50–160 mm | Diameter: across the front corners of the teeth |
| `tooth_height` | 11 | 6–24 mm | Tooth height: from the rim to the front corner |
| `rim_width` | 4 | 2–10 mm | Rim width: thickness of the ring the teeth stand on |
| `pallet_pin` | 2.6 | 1.5–6 mm | Pallet pins: diameter of the two pins that stop the wheel |
| `swing` | 12 | 9–15° | Lever swing: whole angle the lever turns from one rest to the other |
| `lock` | 2.5 | 1.5–4° | Lock: part of that swing in which the wheel is still held |
| `drop` | 2.5 | 1.75–4.5° | Drop: free turn of the wheel between one pin and the other |
| `draw` | 15 | 10–22° | Draw: lean of the front of the teeth, which pulls the pins toward the wheel |
| `balance_lift` | 60 | 42–70° | Balance lift: angle of the balance while its pin is in the fork |
| `fork_length` | 56 | 36–120 mm | Fork length: from the lever's arbor to the impulse pin as it enters |
| `arm_width` | 6 | 3–14 mm | Arm width: of the two arms that carry the pins |
| `impulse_pin` | 4 | 2–8 mm | Impulse pin: diameter of the pin on the balance that the fork takes |
| `play` | 0.4 | 0.2–0.8 mm | Clearance: between parts that must pass without touching |
| `hub_dia` | 9 | 4–24 mm | Hub diameter: of the wheel and of the lever |
| `bore` | 3 | 1–10 mm | Bore: hole for each arbor |
| `thickness` | 3 | 1.5–8 mm | Thickness: of the wheel and of the lever |

## Reproduction

```sh
y4d-spec check ./pin-pallet-escapement --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_levers`).

The fork and the roller are turned together by `tools/escapement/verify_fork.py`, on every pull request, for the defaults, the presets and a hundred sets of parameters drawn at random from those the manifest accepts. Nothing may overlap: not the guard finger, not the pin as it leaves the slot, not the middle of the roller. It is a check of shape, on flat cuts of the cartridge's own geometry. The wheel is not part of it.

## En español

El escape de áncora de los despertadores y relojes de bolsillo baratos: en lugar de piedras talladas, el áncora lleva dos clavijas redondas, y todo el impulso viene de la pendiente de los dientes de la rueda. No necesita joyero, y por eso pudo fabricarse por millones. Los dientes se calculan a partir de las clavijas, el levante, el reposo y la caída. Trabaja con el platillo doble del escape de áncora suiza de estos comunes, hecho para la misma horquilla.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `wheel` | La rueda; las pendientes de sus dientes dan todo el impulso |
| `lever` | El áncora: dos clavijas, la horquilla y el dardo |

El marco: milímetros, +z hacia quien mira: el origen de la rueda está en su eje, en la cara inferior; el del áncora, en su eje, en la cara inferior, con la horquilla hacia +y y las dos clavijas colgando debajo. La rueda gira en el sentido del reloj vista desde +z.

### Cómo van juntas las piezas

Con la rueda en el origen, el eje del áncora está sobre +y a `D = (outer_dia / 2) / cos(half)`, donde `half = 2.5 * 180 / teeth` grados. El áncora va por encima de la rueda, `thickness + play` más arriba, así que sus brazos nunca encuentran los dientes: sólo las clavijas bajan entre ellos.

El platillo es el modo `roller` de `lever-escapement`, con los mismos `fork_length`, `swing`, `balance_lift` y `play`, y con su `pin_dia` igual a `impulse_pin`. Su eje está a `D + fork_length * (cos(swing / 2) + sin(swing / 2) / tan(balance_lift / 2))`.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `teeth` | 15 | 12–18 | Dientes: quince es el número usual |
| `outer_dia` | 80 | 50–160 mm | Diámetro: entre las esquinas delanteras de los dientes |
| `tooth_height` | 11 | 6–24 mm | Altura del diente: del aro a la esquina delantera |
| `rim_width` | 4 | 2–10 mm | Ancho del aro: espesor del anillo que lleva los dientes |
| `pallet_pin` | 2.6 | 1.5–6 mm | Clavijas: diámetro de las dos clavijas que detienen la rueda |
| `swing` | 12 | 9–15° | Giro del áncora: ángulo completo que gira el áncora de un reposo al otro |
| `lock` | 2.5 | 1.5–4° | Reposo: parte de ese giro en que la rueda sigue detenida |
| `drop` | 2.5 | 1.75–4.5° | Caída: giro libre de la rueda entre una clavija y la otra |
| `draw` | 15 | 10–22° | Tiro: inclinación del frente de los dientes, que jala las clavijas hacia la rueda |
| `balance_lift` | 60 | 42–70° | Levante del volante: ángulo del volante mientras su elipse está en la horquilla |
| `fork_length` | 56 | 36–120 mm | Largo de la horquilla: del eje del áncora a la elipse cuando entra |
| `arm_width` | 6 | 3–14 mm | Ancho de los brazos: de los dos brazos que llevan las clavijas |
| `impulse_pin` | 4 | 2–8 mm | Elipse: diámetro de la elipse del volante que recibe la horquilla |
| `play` | 0.4 | 0.2–0.8 mm | Holgura: entre piezas que deben pasar sin tocarse |
| `hub_dia` | 9 | 4–24 mm | Diámetro del cubo: de la rueda y del áncora |
| `bore` | 3 | 1–10 mm | Barreno: orificio para cada eje |
| `thickness` | 3 | 1.5–8 mm | Espesor: de la rueda y del áncora |
