# Escapement pallets

The part of an escapement that stops the escape wheel and lets it go: two pallets on one arbor, rocked by the pendulum. Both anchors here work with `escape-wheel`.

| Mode | What it is |
| --- | --- |
| `anchor` | The **dead-beat** anchor: while a tooth rests on it, the wheel stands still |
| `recoil_anchor` | The **recoil** anchor, the older one, of long-case and wall clocks: the wheel is driven back a little at the end of each swing |

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

The frame: millimetres, the origin on the pallet arbor's axis on the lower face, +z toward the viewer. The wheel's axis is on −y, at `(outer_dia / 2) / cos(half the embraced angle)`; at the defaults that is 56.569 mm. Seen from +z the wheel turns **clockwise** and the entry pallet is on −x. The anchor is drawn at the middle of its swing.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `teeth` | 30 | 24–60 | Wheel teeth: tooth count of the escape wheel |
| `outer_dia` | 80 | 40–160 mm | Wheel diameter: across the tips of the wheel's teeth |
| `span` | 7 | 4–15 | Teeth embraced: the pallets embrace this many teeth and a half |
| `impulse` | 2 | 1–3° | Impulse: angle the anchor turns while a tooth pushes it |
| `lock` | 0.75 | 0.25–1.25° | Lock: how far past the corner a tooth lands, as an angle of the anchor |
| `drop` | 1.5 | 1–3° | Drop: angle the wheel turns free between two pallets |
| `recoil` | 0.45 | 0.2–0.8 | Recoil, of `recoil_anchor` only: degrees the wheel goes back for each degree the anchor swings on |
| `nib_length` | 16 | 10–24° | Pallet length: length of the locking arcs, as an angle about the arbor |
| `arm_width` | 7 | 2.5–14 mm | Arm width: width of the arms |
| `hub_dia` | 16 | 5–40 mm | Hub diameter: the disc around the arbor |
| `bore` | 3 | 1–12 mm | Bore: hole for the pallet arbor |
| `thickness` | 4 | 1–10 mm | Thickness: a little more than the wheel's |

`teeth` and `outer_dia` must be the wheel's own. The constraints of the two manifests are written together: any wheel and any anchor they accept, for the same teeth and diameter, turn without touching where they should not, for a swing of up to three degrees each side.

## How the faces are computed

1. The pallets embrace `span` teeth and a half. The arbor sits where the tangents to the tooth circle meet, so a tooth pushes each pallet square to its arm.
2. Each pallet is as wide as half a tooth space, less the drop.
3. The **locking faces** are arcs about the arbor. While a tooth rests on one, the anchor can swing on and the wheel does not move. That is the "dead" in dead beat; in the older recoil anchor the wheel is pushed back (step 5).
4. The **impulse face** joins the two corners of a pallet. Each corner is put exactly where a tooth's tip is when the anchor begins and ends its impulse, so the push lasts `impulse` degrees, and the next tooth lands `lock` degrees past the corner of the other pallet.
5. In the **recoil anchor** the face does not turn into an arc at that corner. Each further point is put where a tooth's tip would be if the wheel had gone back `recoil` degrees for every degree the anchor has turned on. With `recoil` at zero it would be the dead-beat anchor. It is easier to make and keeps a short pendulum going when the push is uneven, but any change in that push changes the rate.

## Checking it against the wheel

`tools/escapement/verify_deadbeat.py` builds the wheel and the anchor from their own sources, turns both through a whole period by the contact law above and measures the overlap of their outlines at every step. It also makes deliberate mistakes, a wheel or an anchor turned one degree too far, and requires them to be caught. Then it draws random pairs that both manifests accept and checks those too. CI runs it on every pull request. It is a check of shape, not of friction, wear or timekeeping. It covers `anchor`; `recoil_anchor` is not in it yet.

## Reproduction

```sh
y4d-spec check ./escapement-pallets --render --require-openscad --parity --openscad-path libs --openscad-path .
```

## En español

La parte del escape que detiene la rueda y la deja ir: dos paletas en un mismo eje, que el péndulo balancea. Las dos áncoras de aquí trabajan con `escape-wheel`.

| Modo | Qué es |
| --- | --- |
| `anchor` | El áncora **de reposo**: mientras un diente descansa en ella, la rueda queda quieta |
| `recoil_anchor` | El áncora **de retroceso**, la más antigua, de los relojes de caja larga y de pared: la rueda retrocede un poco al final de cada oscilación |

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada aquí afirma su exactitud.

El marco: milímetros, con el origen en el eje del áncora sobre la cara inferior y +z hacia quien mira. El eje de la rueda está en −y, a `(outer_dia / 2) / cos(mitad del ángulo abrazado)`. Vista desde +z, la rueda gira **en el sentido de las agujas del reloj** y la paleta de entrada está en −x. El áncora se dibuja a la mitad de su recorrido.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `teeth` | 30 | 24–60 | Dientes de la rueda: número de dientes de la rueda de escape |
| `outer_dia` | 80 | 40–160 mm | Diámetro de la rueda: entre las puntas de los dientes de la rueda |
| `span` | 7 | 4–15 | Dientes abrazados: las paletas abrazan este número de dientes y medio |
| `impulse` | 2 | 1–3° | Impulso: ángulo que gira el áncora mientras un diente la empuja |
| `lock` | 0.75 | 0.25–1.25° | Reposo: cuánto más allá de la esquina cae un diente, como ángulo del áncora |
| `drop` | 1.5 | 1–3° | Caída: ángulo que la rueda gira libre entre dos paletas |
| `recoil` | 0.45 | 0.2–0.8 | Retroceso, sólo de `recoil_anchor`: grados que retrocede la rueda por cada grado que el áncora sigue girando |
| `nib_length` | 16 | 10–24° | Largo de las paletas: largo de los arcos de reposo, como ángulo alrededor del eje |
| `arm_width` | 7 | 2.5–14 mm | Ancho de los brazos: ancho de los brazos |
| `hub_dia` | 16 | 5–40 mm | Diámetro del cubo: el disco alrededor del eje |
| `bore` | 3 | 1–12 mm | Barreno: orificio para el eje del áncora |
| `thickness` | 4 | 1–10 mm | Espesor: un poco más que el de la rueda |

`teeth` y `outer_dia` deben ser los de la rueda. Las restricciones de los dos manifiestos se escribieron juntas: cualquier rueda y cualquier áncora que acepten, con los mismos dientes y diámetro, giran sin tocarse donde no deben, con una oscilación de hasta tres grados por lado.

1. Las paletas abrazan `span` dientes y medio. El eje va donde se cruzan las tangentes al círculo de los dientes, así cada diente empuja a escuadra con el brazo.
2. Cada paleta mide medio paso de diente, menos la caída.
3. Las **caras de reposo** son arcos alrededor del eje: mientras un diente descansa en una, el áncora sigue y la rueda no se mueve. En el áncora de retroceso, más antigua, la rueda es empujada hacia atrás.
4. La **cara de impulso** une las dos esquinas de la paleta. Cada esquina queda justo donde está la punta del diente cuando el impulso empieza y termina.
5. En el **áncora de retroceso** la cara no se vuelve arco en esa esquina. Cada punto que sigue queda donde estaría la punta de un diente si la rueda hubiera retrocedido `recoil` grados por cada grado que el áncora siguió girando. Con `recoil` en cero sería el áncora de reposo. Es más fácil de hacer y mantiene andando un péndulo corto aunque el empuje no sea parejo, pero cualquier cambio en ese empuje cambia la marcha.

`tools/escapement/verify_deadbeat.py` construye las dos piezas desde sus propias fuentes, las gira un periodo completo y mide si se enciman en cada paso; también comete errores a propósito y exige detectarlos. Después toma pares al azar que ambos manifiestos aceptan y los comprueba igual. Comprueba la forma, no la fricción, el desgaste ni la marcha. Cubre `anchor`; `recoil_anchor` todavía no está incluida.
