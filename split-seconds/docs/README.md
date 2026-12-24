# Split-Seconds Works

A second stopwatch hand that can be stopped while the first one runs on, and then catches it up in one jump. Pincers seize its wheel by the edge. When they let go, a small roller slides down the side of a heart-shaped piece on the first hand's axis and brings the two hands together.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `split_wheel` | Carries the second hand; its thick rim is what the pincers hold |
| `heart_piece` | Turns with the first hand; a hollow in its foot holds the roller |
| `roller_lever` | Rides on the split wheel; its thin tail is its own spring |
| `left_clamp` | Lower arm: its tail stands at the right of the switch |
| `right_clamp` | Upper arm, the other way round |

The frame: millimetres, +z toward the viewer, the two hands' axis at the origin and the lower face of the split wheel on z = 0. Drawn with the hands together and the pincers closed. The pincers turn on one post below, and the switch stands below that.

## How the parts go together

The switch is a second `column_wheel` from `chronograph-works`, with its jumper, lever and pawl, printed with the same wheel, thickness, gap and posts. Its middle stands two and one twentieth radii of the wheel below the hands.

**Held.** The two tails fall into gaps on opposite sides of the switch, and a rubber band round the pincers closes them on the rim. The first hand goes on, and its heart turns under the roller.

**Let go.** One more step puts a column under each tail. The arms cross like scissors, so both pads leave the rim together. The roller slides down the heart to its hollow and turns the wheel until the hands agree.

**The price.** While the wheel is held, the roller rubs on the turning heart and slows the watch a little. Good makers add a part that lifts it off; this model leaves it.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `wheel_dia` | 90 | 70–200 mm | Wheel: outside of the split wheel. Make it equal to the seconds wheel of chronograph-works |
| `ridges` | 120 | 60–180 | Ridges: on the rim, for the grip |
| `roller` | 5 | 3–12 mm | Roller: its diameter |
| `spring` | 1 | 0.5–2.5 mm | Spring: thickness of the lever's tail |
| `thickness` | 3 | 1.6–8 mm | Thickness: of the levers |
| `gap` | 0.6 | 0.3–2 mm | Between levels: room between one part and the next |
| `post_dia` | 3 | 1.5–8 mm | Posts: what wheel and levers turn on |
| `play` | 0.2 | 0.1–0.5 mm | Play: of posts and faces |

## Reproduction

```sh
y4d-spec check ./split-seconds --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

Una segunda aguja de cronómetro que se detiene mientras la primera sigue, y luego la alcanza de un salto. Unas pinzas toman su rueda por el borde. Cuando la sueltan, un rodillo baja por el costado de una pieza en forma de corazón, puesta en el eje de la primera aguja, y vuelve a juntar las dos.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `split_wheel` | Lleva la segunda aguja; las pinzas toman su borde grueso |
| `heart_piece` | Gira con la primera aguja; un hueco en su pie recibe el rodillo |
| `roller_lever` | Va sobre la rueda; su cola delgada es su propio resorte |
| `left_clamp` | Brazo de abajo: su cola queda a la derecha del mando |
| `right_clamp` | Brazo de arriba, al revés |

El marco: milímetros, +z hacia quien mira, el eje de las dos agujas en el origen y la cara de abajo de la rueda en z = 0. Dibujado con las agujas juntas y las pinzas cerradas. Las pinzas giran en un mismo poste, abajo, y el mando queda más abajo.

### Cómo van juntas las piezas

El mando es una segunda `column_wheel` de `chronograph-works`, con su muelle, su palanca y su trinquete, impresa con la misma rueda, espesor, separación y postes. Su centro queda a dos radios y un vigésimo de la rueda por debajo de las agujas.

**Detenida.** Las dos colas caen en huecos opuestos del mando, y una liga alrededor de las pinzas las cierra sobre el borde. La primera aguja sigue, y su corazón gira bajo el rodillo.

**Suelta.** Un paso más pone un pilar bajo cada cola. Los brazos se cruzan como tijeras, así que las dos zapatas dejan el borde al mismo tiempo. El rodillo baja por el corazón hasta su hueco y gira la rueda hasta que las agujas coinciden.

**El precio.** Mientras la rueda está detenida, el rodillo roza el corazón que gira y atrasa un poco el reloj. Los buenos relojeros agregan una pieza que lo levanta; este modelo no la lleva.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `wheel_dia` | 90 | 70–200 mm | Rueda: diámetro exterior de la rueda. Hazlo igual a la rueda de los segundos de chronograph-works |
| `ridges` | 120 | 60–180 | Estrías: en el borde, para el agarre |
| `roller` | 5 | 3–12 mm | Rodillo: su diámetro |
| `spring` | 1 | 0.5–2.5 mm | Resorte: grueso de la cola de la palanca |
| `thickness` | 3 | 1.6–8 mm | Espesor: de las palancas |
| `gap` | 0.6 | 0.3–2 mm | Entre niveles: espacio entre una pieza y la siguiente |
| `post_dia` | 3 | 1.5–8 mm | Postes: donde giran la rueda y las palancas |
| `play` | 0.2 | 0.1–0.5 mm | Juego: de postes y caras |
