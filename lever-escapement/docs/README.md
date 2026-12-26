# Lever Escapement

The escapement in nearly every mechanical watch: a wheel with club-shaped teeth, a lever with two pallets, and the roller on the balance that the lever drives. The wheel and the pallets share the push between them, the locking faces lean so that the wheel itself holds the lever still, and for most of its swing the balance touches nothing. The pallets are computed from the wheel, the lift, the lock, the drop and the draw, and the fork from the balance's own angle of lift. It is drawn about ten times the size of a watch's.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `wheel` | The wheel, with club teeth |
| `lever` | The lever: two pallets, the fork and the guard finger |
| `roller` | The roller on the balance staff, with its impulse pin |

The frame: millimetres, +z toward the viewer, every part on its own arbor: the wheel's origin is on its axis on the lower face, the lever's on the pallet arbor on the lower face with the fork toward +y, the roller's on the balance staff at the level of the lever's lower face with the pin toward -y. The wheel turns clockwise seen from +z.

## How the parts go together

With the wheel at the origin, the lever's arbor stands on +y at `D = (outer_dia / 2) / cos(half)`, where `half = 2.5 * 180 / teeth` degrees is half the angle the pallets embrace. The staff stands further along +y, at `D + fork_length * (cos(swing / 2) + sin(swing / 2) / tan(balance_lift / 2))`.

One full swing of the balance lets one tooth past, in two beats of half a tooth each: `180 / teeth = tooth face + pallet + drop`. The pallets take what the tooth and the drop leave.

- **Lock.** A tooth's corner rests on a pallet's long face. The face leans by the draw, so the wheel's own push holds the lever against its stop.
- **Impulse.** The pin turns the lever until the corner slips onto the short face. First the corner climbs the pallet, then the pallet's edge climbs the tooth. With much more lift on the tooth than the default, the tooth's heel slides on the pallet instead.
- **Drop.** The tooth leaves, the wheel turns free for an instant and another tooth lands on the other pallet: the tick.

Two stops, which are part of the plate and not of this cartridge, keep the lever to `swing`.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `teeth` | 15 | 12–20 | Teeth: fifteen is the usual number in a watch |
| `outer_dia` | 80 | 50–160 mm | Diameter: across the locking corners of the teeth |
| `tooth_width` | 4 | 2.5–6° | Tooth face: angle the end of a tooth takes up on the wheel |
| `tooth_height` | 11 | 5–24 mm | Tooth height: from the rim to the locking corner |
| `rim_width` | 4 | 2–10 mm | Rim width: thickness of the ring the teeth stand on |
| `swing` | 10 | 8–14° | Lever swing: whole angle the lever turns from one rest to the other |
| `lock` | 1.75 | 1–3° | Lock: part of that swing in which the wheel is still held |
| `tooth_lift` | 2.25 | 1.5–5° | Lift on the tooth: part of the push that the slope of the tooth gives; the pallet gives the rest |
| `drop` | 1.5 | 1–3° | Drop: free turn of the wheel between one pallet and the other |
| `draw` | 13 | 8–18° | Draw: lean of the locking faces, which pulls the pallets toward the wheel |
| `balance_lift` | 52 | 38–60° | Balance lift: angle of the balance while the pin is in the fork |
| `stone_length` | 14 | 8–28 mm | Pallet length: from the push face back into the lever |
| `fork_length` | 56 | 36–120 mm | Fork length: from the lever's arbor to the pin as it enters |
| `arm_width` | 6 | 3–14 mm | Arm width: of the two arms that carry the pallets |
| `pin_dia` | 4 | 2–8 mm | Impulse pin: diameter of the pin before its flat is cut |
| `play` | 0.4 | 0.2–0.8 mm | Clearance: between parts that must pass without touching |
| `hub_dia` | 8 | 4–24 mm | Hub diameter: of the wheel and of the lever |
| `bore` | 3 | 1–10 mm | Bore: hole for each arbor |
| `thickness` | 3 | 1.5–8 mm | Thickness: of the wheel, the lever and the roller table |

## Reproduction

```sh
y4d-spec check ./lever-escapement --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_levers`).

The three parts are turned together by `tools/escapement/verify_lever.py`, on every pull request. It moves them through one whole period of the balance by the laws above, on the real solids, and measures that nothing overlaps, that the wheel and the lever never part, that the balance is free while the lever rests, and that one tooth passes. It does the same for sets of parameters drawn at random from those the manifest accepts. It is a check of shape, not of friction or of timekeeping.

The fork and the roller are turned together by `tools/escapement/verify_fork.py`, on every pull request, for the defaults, the presets and a hundred sets of parameters drawn at random from those the manifest accepts. Nothing may overlap: not the guard finger, not the pin as it leaves the slot, not the middle of the roller. It is a check of shape, on flat cuts of the cartridge's own geometry.

## En español

El escape de casi todos los relojes mecánicos de pulsera: una rueda con dientes en forma de palo, un áncora con dos paletas y el platillo del volante que el áncora empuja. La rueda y las paletas se reparten el impulso, las caras de reposo están inclinadas para que la propia rueda sujete el áncora, y durante casi todo su giro el volante no toca nada. Las paletas se calculan a partir de la rueda, el levante, el reposo, la caída y el tiro, y la horquilla a partir del ángulo de levante del volante. Está dibujado unas diez veces más grande que el de un reloj de pulsera.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `wheel` | La rueda, con dientes en forma de palo |
| `lever` | El áncora: dos paletas, la horquilla y el dardo |
| `roller` | El platillo del eje del volante, con su elipse |

El marco: milímetros, +z hacia quien mira, cada pieza sobre su propio eje: el origen de la rueda está en su eje, en la cara inferior; el del áncora, en su eje, en la cara inferior, con la horquilla hacia +y; el del platillo, en el eje del volante, a la altura de la cara inferior del áncora, con la elipse hacia -y. La rueda gira en el sentido del reloj vista desde +z.

### Cómo van juntas las piezas

Con la rueda en el origen, el eje del áncora está sobre +y a `D = (outer_dia / 2) / cos(half)`, donde `half = 2.5 * 180 / teeth` grados es la mitad del ángulo que abrazan las paletas. El eje del volante está más lejos sobre +y, a `D + fork_length * (cos(swing / 2) + sin(swing / 2) / tan(balance_lift / 2))`.

Una oscilación completa del volante deja pasar un diente, en dos golpes de medio diente: `180 / teeth = cara del diente + paleta + caída`. Las paletas ocupan lo que dejan el diente y la caída.

- **Reposo.** La esquina de un diente descansa en la cara larga de una paleta. La cara está inclinada por el tiro, así que el empuje de la propia rueda sujeta el áncora contra su tope.
- **Impulso.** La elipse gira el áncora hasta que la esquina pasa a la cara corta. Primero la esquina sube por la paleta; después el borde de la paleta sube por el diente. Con mucho más levante en el diente que el valor inicial, lo que se desliza por la paleta es el talón del diente.
- **Caída.** El diente sale, la rueda gira libre un instante y otro diente cae en la otra paleta: el tictac.

Dos topes, que son parte de la platina y no de este cartucho, limitan el áncora a `swing`.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `teeth` | 15 | 12–20 | Dientes: quince es el número usual en un reloj de pulsera |
| `outer_dia` | 80 | 50–160 mm | Diámetro: entre las esquinas de reposo de los dientes |
| `tooth_width` | 4 | 2.5–6° | Cara del diente: ángulo que ocupa la punta de un diente en la rueda |
| `tooth_height` | 11 | 5–24 mm | Altura del diente: del aro a la esquina de reposo |
| `rim_width` | 4 | 2–10 mm | Ancho del aro: espesor del anillo que lleva los dientes |
| `swing` | 10 | 8–14° | Giro del áncora: ángulo completo que gira el áncora de un reposo al otro |
| `lock` | 1.75 | 1–3° | Reposo: parte de ese giro en que la rueda sigue detenida |
| `tooth_lift` | 2.25 | 1.5–5° | Levante en el diente: parte del impulso que da la pendiente del diente; la paleta da el resto |
| `drop` | 1.5 | 1–3° | Caída: giro libre de la rueda entre una paleta y la otra |
| `draw` | 13 | 8–18° | Tiro: inclinación de las caras de reposo, que jala las paletas hacia la rueda |
| `balance_lift` | 52 | 38–60° | Levante del volante: ángulo del volante mientras la elipse está en la horquilla |
| `stone_length` | 14 | 8–28 mm | Largo de las paletas: de la cara de impulso hacia el áncora |
| `fork_length` | 56 | 36–120 mm | Largo de la horquilla: del eje del áncora a la elipse cuando entra |
| `arm_width` | 6 | 3–14 mm | Ancho de los brazos: de los dos brazos que llevan las paletas |
| `pin_dia` | 4 | 2–8 mm | Elipse: diámetro de la elipse antes de cortarle la cara plana |
| `play` | 0.4 | 0.2–0.8 mm | Holgura: entre piezas que deben pasar sin tocarse |
| `hub_dia` | 8 | 4–24 mm | Diámetro del cubo: de la rueda y del áncora |
| `bore` | 3 | 1–10 mm | Barreno: orificio para cada eje |
| `thickness` | 3 | 1.5–8 mm | Espesor: de la rueda, del áncora y de la mesa del platillo |
