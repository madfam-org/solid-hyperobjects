# Co-axial Escapement

The most successful new escapement of the last century, invented by the English watchmaker George Daniels in the 1970s. Two wheels on one arbor share the work: the large one pushes the balance directly on one beat, and the small one pushes the lever on the next, while two stones on the lever only stop the wheel and never slide under a push. It takes most of the rubbing, and most of the oil, out of the lever escapement.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `wheel` | Two sets of teeth, one above the other, on one arbor |
| `lever` | Two stopping stones, one pushing pallet, the fork and its guard finger |
| `roller` | The balance's roller: a pin for the fork and a notch for the large wheel |

The frame: millimetres, +z toward the viewer, every part on its own axis and at the height it works at, the large wheel standing on z = 0. The wheel is drawn with the balance's staff on +y and turns clockwise seen from +z. The lever is drawn at the middle of its swing with its fork toward +y; the roller, with its pin toward -y.

## How the parts go together

With the wheel at the origin the balance's staff stands on +y at `CENTRE`. The lever's arbor stands two teeth further on, `720 / teeth` degrees clockwise round the wheel, at `ARBOR` from its axis; its fork points at the staff. `family.py` works out both distances, and `TILT`, the angle the lever is turned from its own drawing.

The balance turns anticlockwise: its pin moves the lever, one stone lets the large wheel go, and a large tooth drives the notch of the roller. Before that push is over the lever is across and the other stone is waiting. The balance comes back: the lever is moved again, the second stone lets go, and now a small tooth pushes the lever's own pallet, and the lever pushes the pin.

Each push crosses the line of centres, so the parts roll on each other more than they slide. That is what the invention is for.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `teeth` | 12 | 10–14 | Teeth: on each level |
| `outer_dia` | 100 | 60–180 mm | Diameter: of the large wheel |
| `drop` | 1.6 | 1–2.5° | Drop: free turn of the wheel at each step |
| `swing` | 10 | 8–12° | Lever swing: from side to side |
| `lock` | 2 | 1.4–3° | Lock: turn of the lever that frees a tooth |
| `arm_width` | 5 | 2–12 mm | Arms: of the lever |
| `pin_dia` | 4 | 2–10 mm | Impulse pin: on the roller |
| `roller_dia` | 34 | 18–70 mm | Notched roller: the large wheel pushes it directly |
| `balance_lift` | 46 | 40–56° | Balance lift: turn of the balance while the pin is in the fork |
| `play` | 0.4 | 0.2–0.8 mm | Clearance: between parts that must pass |
| `hub_dia` | 12 | 5–30 mm | Hubs: of the wheel and of the lever |
| `bore` | 3 | 1–10 mm | Bores: holes for the three arbors |
| `thickness` | 3 | 1.5–8 mm | Thickness: of each level |

## Reproduction

```sh
y4d-spec check ./coaxial-escapement --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`, `clock_levers`).

The fork and the roller are turned together by `tools/escapement/verify_fork.py`, on every pull request, for the defaults, the presets and a hundred sets of parameters drawn at random from those the manifest accepts. Nothing may overlap: not the guard finger, not the pin as it leaves the slot, not the middle of the roller. It is a check of shape, on flat cuts of the cartridge's own geometry. The wheel is not part of it.

## En español

El escape nuevo con más éxito del siglo pasado, inventado por el relojero inglés George Daniels en los años setenta. Dos ruedas en un mismo eje se reparten el trabajo: la grande empuja el volante directamente en un golpe y la pequeña empuja el áncora en el siguiente, mientras dos piedras del áncora sólo detienen la rueda y nunca resbalan bajo un empuje. Le quita al escape de áncora casi todo el roce y casi todo el aceite.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `wheel` | Dos juegos de dientes, uno sobre el otro, en un mismo eje |
| `lever` | Dos piedras de reposo, una paleta de empuje, la horquilla y su dardo |
| `roller` | El platillo del volante: una elipse para la horquilla y una muesca para la rueda grande |

El marco: milímetros, +z hacia quien mira, cada pieza en su propio eje y a la altura a la que trabaja, con la rueda grande sobre z = 0. La rueda se dibuja con el eje del volante sobre +y y gira en el sentido del reloj vista desde +z. El áncora se dibuja a la mitad de su giro con la horquilla hacia +y; el platillo, con la elipse hacia -y.

### Cómo van juntas las piezas

Con la rueda en el origen, el eje del volante está sobre +y a `CENTRE`. El eje del áncora está dos dientes más adelante, a `720 / teeth` grados alrededor de la rueda en el sentido del reloj, a `ARBOR` de su eje; la horquilla apunta al eje del volante. `family.py` calcula las dos distancias, y `TILT`, el ángulo que se gira el áncora desde su dibujo.

El volante gira en sentido contrario al reloj: su elipse mueve el áncora, una piedra suelta la rueda grande y un diente grande empuja la muesca del platillo. Antes de que termine ese empuje el áncora ya cruzó y la otra piedra espera. El volante regresa: el áncora se mueve otra vez, la segunda piedra suelta, y ahora un diente pequeño empuja la paleta del áncora, y el áncora empuja la elipse.

Cada empuje cruza la línea de centros, así que las piezas ruedan una sobre otra más de lo que resbalan. Para eso se inventó.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `teeth` | 12 | 10–14 | Dientes: en cada nivel |
| `outer_dia` | 100 | 60–180 mm | Diámetro: de la rueda grande |
| `drop` | 1.6 | 1–2.5° | Caída: giro libre de la rueda en cada paso |
| `swing` | 10 | 8–12° | Giro del áncora: de lado a lado |
| `lock` | 2 | 1.4–3° | Reposo: giro del áncora que suelta un diente |
| `arm_width` | 5 | 2–12 mm | Brazos: del áncora |
| `pin_dia` | 4 | 2–10 mm | Elipse: en el platillo |
| `roller_dia` | 34 | 18–70 mm | Platillo de muesca: la rueda grande lo empuja directamente |
| `balance_lift` | 46 | 40–56° | Levante del volante: giro del volante mientras la elipse está en la horquilla |
| `play` | 0.4 | 0.2–0.8 mm | Holgura: entre piezas que deben pasar |
| `hub_dia` | 12 | 5–30 mm | Cubos: de la rueda y del áncora |
| `bore` | 3 | 1–10 mm | Barrenos: orificios para los tres ejes |
| `thickness` | 3 | 1.5–8 mm | Espesor: de cada nivel |
