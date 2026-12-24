# Chronometer Detent Escapement

The escapement of the marine chronometer, the clock that gave ships their longitude. The wheel is held by a stone on a thin spring, the detent. Once in each full swing a small pallet on the balance pushes the detent aside, the wheel jumps, and one tooth drives the balance directly, with no lever between them and no oil. On the way back the small pallet slips past a light spring and the wheel does not move.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `wheel` | Pointed teeth, their front faces leaning back |
| `staff` | The large roller that takes the push and the small one that lets the wheel go |
| `detent` | Foot, spring, locking stone and horn in one piece |
| `passing_spring` | The light strip that lets the small pallet back |

The frame: millimetres, +z toward the viewer, every part where it works while the wheel is at rest: the wheel at the origin on z = 0, turning clockwise seen from +z, the staff on +y and the detent on the right. The staff's own drawing has its axis at the origin and is turned to where the small pallet meets the detent.

## How the parts go together

With the wheel at the origin the staff stands on +y at `CENTRE`, worked out in `family.py` so that the large roller just turns between two teeth. The detent and the passing spring come out in place; the passing spring is fastened along the wheel's side of the bar and reaches a little past its end.

The staff turns anticlockwise to release. The small pallet lifts the passing spring against the bar and the bar with it; the stone leaves the tooth; the wheel jumps and its next tooth meets the face in the notch of the large roller, and drives it until the roller carries the notch away. By then the detent has sprung back and the stone catches the following tooth.

Turning back, the small pallet pushes the passing spring away from the bar, and nothing else moves. The balance is pushed once for every two beats and runs free the rest of the time, which is why this escapement keeps such an even rate, and why a sharp jolt can stop it.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `teeth` | 15 | 13–18 | Teeth: fifteen in most box chronometers |
| `outer_dia` | 100 | 60–180 mm | Diameter: across the tips of the teeth |
| `drop` | 1.5 | 0.8–3° | Drop: free turn of the wheel before and after the push |
| `roller_dia` | 46 | 24–100 mm | Large roller: it turns between two teeth and takes the push |
| `small_dia` | 20 | 8–50 mm | Small roller: across the tip of its pallet, twice over |
| `staff_dia` | 6 | 2–16 mm | Staff: through both rollers |
| `pivot_dia` | 1.6 | 0.6–5 mm | Pivots: of the staff |
| `lock` | 1.2 | 0.5–3 mm | Lock: how deep the stone holds a tooth |
| `bar` | 3 | 1.5–8 mm | Bar: thickness of the stiff part |
| `blade` | 0.6 | 0.4–1.5 mm | Spring: thickness of the part that bends |
| `strip` | 0.5 | 0.4–1.2 mm | Passing spring: its thickness |
| `rim_width` | 5 | 2–14 mm | Rim width: of the wheel |
| `hub_dia` | 14 | 5–40 mm | Hub diameter: of the wheel |
| `bore` | 3 | 1–12 mm | Bore: hole for the wheel's arbor |
| `thickness` | 3 | 1.5–8 mm | Thickness: of the wheel and of the detent |

## Reproduction

```sh
y4d-spec check ./detent-escapement --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

El escape del cronómetro marino, el reloj que dio a los barcos su longitud. La rueda está detenida por una piedra sobre un resorte delgado, el muelle de reposo. Una vez por oscilación completa una paleta pequeña del volante aparta el muelle, la rueda salta y un diente empuja el volante directamente, sin palanca entre los dos y sin aceite. De regreso la paleta pequeña pasa doblando un resorte ligero y la rueda no se mueve.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `wheel` | Dientes en punta, con la cara delantera inclinada hacia atrás |
| `staff` | El platillo grande que recibe el empuje y el pequeño que suelta la rueda |
| `detent` | Pie, resorte, piedra de reposo y cuerno en una pieza |
| `passing_spring` | La tira ligera que deja regresar a la paleta pequeña |

El marco: milímetros, +z hacia quien mira, cada pieza donde trabaja mientras la rueda está en reposo: la rueda en el origen sobre z = 0, girando en el sentido del reloj vista desde +z, el eje sobre +y y el muelle a la derecha. El eje se dibuja con su propio eje en el origen, girado hasta donde la paleta pequeña encuentra el muelle.

### Cómo van juntas las piezas

Con la rueda en el origen, el eje del volante está sobre +y a `CENTRE`, que calcula `family.py` para que el platillo grande gire justo entre dos dientes. El muelle y el resorte de paso salen en su lugar; el resorte de paso va sujeto a la barra, del lado de la rueda, y sobresale un poco de su extremo.

El eje gira en sentido contrario al reloj para soltar. La paleta pequeña levanta el resorte de paso contra la barra, y con él la barra; la piedra deja el diente; la rueda salta y el diente siguiente encuentra la cara de la muesca del platillo grande y lo empuja hasta que el platillo se lleva la muesca. Para entonces el muelle ya regresó y la piedra detiene el diente que sigue.

De regreso, la paleta pequeña aparta de la barra el resorte de paso, y nada más se mueve. El volante recibe un empuje cada dos golpes y el resto del tiempo va libre: por eso este escape lleva una marcha tan pareja, y por eso un golpe seco puede detenerlo.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `teeth` | 15 | 13–18 | Dientes: quince en casi todos los cronómetros de caja |
| `outer_dia` | 100 | 60–180 mm | Diámetro: entre las puntas de los dientes |
| `drop` | 1.5 | 0.8–3° | Caída: giro libre de la rueda antes y después del empuje |
| `roller_dia` | 46 | 24–100 mm | Platillo grande: gira entre dos dientes y recibe el empuje |
| `small_dia` | 20 | 8–50 mm | Platillo pequeño: dos veces de su centro a la punta de su paleta |
| `staff_dia` | 6 | 2–16 mm | Eje: a través de los dos platillos |
| `pivot_dia` | 1.6 | 0.6–5 mm | Pivotes: del eje |
| `lock` | 1.2 | 0.5–3 mm | Reposo: cuánto entra la piedra para detener un diente |
| `bar` | 3 | 1.5–8 mm | Barra: grueso de la parte rígida |
| `blade` | 0.6 | 0.4–1.5 mm | Resorte: grueso de la parte que se dobla |
| `strip` | 0.5 | 0.4–1.2 mm | Resorte de paso: su grueso |
| `rim_width` | 5 | 2–14 mm | Ancho del aro: de la rueda |
| `hub_dia` | 14 | 5–40 mm | Diámetro del cubo: de la rueda |
| `bore` | 3 | 1–12 mm | Barreno: orificio para el eje de la rueda |
| `thickness` | 3 | 1.5–8 mm | Espesor: de la rueda y del muelle |
