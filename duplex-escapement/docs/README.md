# Duplex Escapement

The escapement of fine English pocket watches, and later of the cheapest American ones. The wheel has two sets of teeth: long thin ones that rest on a slender roller, and upright ones on its face that push. Once in every full swing the notch of the roller lets a long tooth through, the wheel jumps, and an upright tooth strikes the finger of the balance. On the way back nothing happens but a small nudge.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `wheel` | Long resting teeth round the edge, upright pushing teeth on the face |
| `staff` | The balance's staff with its notched roller and its finger |

The frame: millimetres, +z toward the viewer, both parts at the height they work at, the wheel standing on z = 0. The wheel is drawn at rest, with the staff on +y, and turns clockwise seen from +z. The staff is drawn with its notch toward the wheel, the middle of its swing.

## How the parts go together

With the wheel at the origin the staff stands on +y at `CENTRE`, worked out in `family.py`: a little less than the radius of the long teeth plus that of the roller, so that a tooth cannot pass without the notch.

A long tooth rests on the side of the roller while the balance swings. When the notch comes round, the tooth drops into it, is carried through and leaves. The wheel jumps until an upright tooth meets the finger, pushes it for some forty degrees and lets it go, and the next long tooth lands on the roller.

On the way back the notch passes the resting tooth, which dips into it and is pushed out again. The finger goes back through the gap between two upright teeth without touching. All of it depends on a roller a few tenths of a millimetre thick in a real watch, and a little wear is enough to spoil it.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `teeth` | 15 | 11–20 | Teeth: of each set |
| `outer_dia` | 100 | 60–180 mm | Diameter: across the long teeth |
| `impulse_dia` | 78 | 40–160 mm | Upright teeth: diameter of the circle of their tips |
| `upright` | 5 | 3–14 mm | Height of the upright teeth: above the wheel's face |
| `roller_dia` | 7 | 3–16 mm | Roller: the long teeth rest on it |
| `notch` | 46 | 42–60° | Notch: its opening round the roller |
| `drop` | 1.5 | 0.8–3° | Drop: free turn of the wheel before and after the push |
| `finger_width` | 4 | 1.5–10 mm | Finger: width of the finger that takes the push |
| `pivot_dia` | 1.6 | 0.6–5 mm | Pivots: of the staff |
| `staff_length` | 40 | 24–100 mm | Staff length: from pivot to pivot |
| `rim_width` | 5 | 2–14 mm | Rim width: of the wheel |
| `hub_dia` | 14 | 5–40 mm | Hub diameter: of the wheel |
| `bore` | 3 | 1–12 mm | Bore: hole for the wheel's arbor |
| `thickness` | 2.5 | 1.2–8 mm | Thickness: of the wheel |

## Reproduction

```sh
y4d-spec check ./duplex-escapement --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

El escape de los relojes de bolsillo ingleses finos, y después de los estadounidenses más baratos. La rueda tiene dos juegos de dientes: unos largos y delgados que descansan en un rodillo esbelto, y otros parados sobre su cara, que empujan. Una vez por oscilación completa la muesca del rodillo deja pasar un diente largo, la rueda salta y un diente parado golpea el dedo del volante. De regreso no pasa nada, salvo un pequeño empujón.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `wheel` | Dientes largos de reposo en la orilla y dientes de empuje parados en la cara |
| `staff` | El eje del volante con su rodillo de muesca y su dedo |

El marco: milímetros, +z hacia quien mira, las dos piezas a la altura a la que trabajan y la rueda sobre z = 0. La rueda está dibujada en reposo, con el eje del volante sobre +y, y gira en el sentido del reloj vista desde +z. El eje está dibujado con la muesca hacia la rueda, a la mitad de su oscilación.

### Cómo van juntas las piezas

Con la rueda en el origen, el eje del volante está sobre +y a `CENTRE`, que calcula `family.py`: un poco menos que el radio de los dientes largos más el del rodillo, para que un diente no pueda pasar sin la muesca.

Un diente largo descansa al costado del rodillo mientras el volante oscila. Cuando llega la muesca, el diente cae en ella, pasa y sale. La rueda salta hasta que un diente parado encuentra el dedo, lo empuja unos cuarenta grados y lo suelta, y el siguiente diente largo cae en el rodillo.

De regreso la muesca pasa frente al diente en reposo, que se asoma a ella y es empujado hacia afuera. El dedo regresa por el hueco entre dos dientes parados sin tocarlos. Todo depende de un rodillo de unas décimas de milímetro en un reloj real, y un poco de desgaste basta para arruinarlo.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `teeth` | 15 | 11–20 | Dientes: de cada juego |
| `outer_dia` | 100 | 60–180 mm | Diámetro: entre las puntas de los dientes largos |
| `impulse_dia` | 78 | 40–160 mm | Dientes parados: diámetro del círculo de sus puntas |
| `upright` | 5 | 3–14 mm | Altura de los dientes parados: sobre la cara de la rueda |
| `roller_dia` | 7 | 3–16 mm | Rodillo: los dientes largos descansan en él |
| `notch` | 46 | 42–60° | Muesca: su abertura alrededor del rodillo |
| `drop` | 1.5 | 0.8–3° | Caída: giro libre de la rueda antes y después del empuje |
| `finger_width` | 4 | 1.5–10 mm | Dedo: ancho del dedo que recibe el empuje |
| `pivot_dia` | 1.6 | 0.6–5 mm | Pivotes: del eje |
| `staff_length` | 40 | 24–100 mm | Largo del eje: de pivote a pivote |
| `rim_width` | 5 | 2–14 mm | Ancho del aro: de la rueda |
| `hub_dia` | 14 | 5–40 mm | Diámetro del cubo: de la rueda |
| `bore` | 3 | 1–12 mm | Barreno: orificio para el eje de la rueda |
| `thickness` | 2.5 | 1.2–8 mm | Espesor: de la rueda |
