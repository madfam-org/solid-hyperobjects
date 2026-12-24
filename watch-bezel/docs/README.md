# Watch Bezel

The ring round the glass that the wearer turns. It snaps over the case and clicks from place to place on a spring, one way only or both ways. Four scales go with it: minutes already spent under water, speed over a measured distance, and the two halves of a slide rule that multiplies and divides.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `bezel_ring` | Turns on the case; a ring of teeth inside its foot |
| `click_spring` | Two long blades with a nose at each end |
| `case_seat` | What the bezel snaps on to |
| `dive_insert` | A mark to set, and the minutes since |
| `speed_insert` | Seconds for one kilometre read as kilometres an hour |
| `rule_insert` | Goes in the bezel |
| `rule_scale` | Goes on the case, inside the other |

The frame: millimetres, +z toward the viewer, twelve o'clock toward +y. Every part lies where it works, on one axis: the case's face is z = 0, the spring lies on it, the bezel turns over both and carries its scale level with its top.

## How the parts go together

Lay the spring round the seat with its key in the slot, and press the bezel down until it snaps. One of the three scales goes in the bezel. For the slide rule, glue the fixed half on the seat as well.

**Why it turns one way.** A diver sets the mark at the minute hand and reads the minutes under water. If a knock could turn the bezel forward, the dive would look shorter than it was. Backward it only looks longer, and that is safe.

**Reading a speed.** Start timing at one end of a measured kilometre. At the other end the seconds hand points at the kilometres an hour. It works for anything counted per hour.

**The slide rule.** Turn the 10 of the outer half to the first number on the inner half. Over the second number on the outer half stands the product, on the inner one. The place of the decimal point is yours to keep.

**Not for diving.** This is a model. Do not trust your life to it.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `bezel_dia` | 160 | 80–320 mm | Outside: of the bezel |
| `height` | 14 | 8–40 mm | Height: of the bezel |
| `grips` | 40 | 16–90 | Notches: on the edge, for the fingers |
| `clicks` | 120 | 48–180 | Clicks: in one turn |
| `one_way` | 1 | 0–1 | One way only: 1 turns anticlockwise only, 0 turns both ways |
| `insert_width` | 18 | 8–40 mm | Width: of the ring that carries the scale |
| `insert_thick` | 2.4 | 1.2–5 mm | Thickness: of the scales |
| `figure_size` | 7 | 2.5–16 mm | Figures: their height |
| `engraving` | 0.6 | 0.3–1.5 mm | Engraving: depth of marks and figures |
| `blade` | 1.6 | 0.8–3 mm | Blade: thickness of the spring |
| `spring_high` | 3 | 1.5–8 mm | Spring height: along the axis |
| `play` | 0.25 | 0.1–0.6 mm | Play: between the bezel and its seat |

## Reproduction

```sh
y4d-spec check ./watch-bezel --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`, `clock_marks`).

## En español

El aro alrededor del cristal que gira quien usa el reloj. Entra a presión en la caja y avanza de clic en clic sobre un muelle, en un solo sentido o en los dos. Lleva cuatro escalas: los minutos que ya pasaron bajo el agua, la velocidad en una distancia medida, y las dos mitades de una regla de cálculo que multiplica y divide.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `bezel_ring` | Gira sobre la caja; lleva un aro de dientes en su base |
| `click_spring` | Dos hojas largas con una nariz en cada punta |
| `case_seat` | Donde entra a presión el bisel |
| `dive_insert` | Una marca para fijar, y los minutos desde entonces |
| `speed_insert` | Los segundos de un kilómetro leídos en kilómetros por hora |
| `rule_insert` | Va en el bisel |
| `rule_scale` | Va en la caja, dentro de la otra |

El marco: milímetros, +z hacia quien mira, las doce hacia +y. Cada pieza está donde trabaja, en un solo eje: la cara de la caja es z = 0, el muelle descansa en ella, y el bisel gira sobre los dos y lleva su escala al ras de su borde.

### Cómo van juntas las piezas

Pon el muelle alrededor del asiento con su llave en la ranura y aprieta el bisel hasta que entre. En el bisel va una de las tres escalas. Para la regla de cálculo, pega también la mitad fija en el asiento.

**Por qué gira en un solo sentido.** Quien bucea pone la marca en la manecilla de los minutos y lee los minutos bajo el agua. Si un golpe pudiera girar el bisel hacia adelante, la inmersión parecería más corta de lo que fue. Hacia atrás sólo parece más larga, y eso es seguro.

**Leer una velocidad.** Empieza a medir en un extremo de un kilómetro conocido. En el otro extremo la manecilla de los segundos señala los kilómetros por hora. Sirve para todo lo que se cuenta por hora.

**La regla de cálculo.** Lleva el 10 de la mitad de afuera al primer número de la mitad de adentro. Frente al segundo número de la mitad de afuera queda el producto, en la de adentro. El lugar del punto decimal lo llevas tú.

**No es para bucear.** Es un modelo. No le confíes tu vida.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `bezel_dia` | 160 | 80–320 mm | Diámetro exterior: del bisel |
| `height` | 14 | 8–40 mm | Altura: del bisel |
| `grips` | 40 | 16–90 | Muescas: en el borde, para los dedos |
| `clicks` | 120 | 48–180 | Clics: en una vuelta |
| `one_way` | 1 | 0–1 | Un solo sentido: 1 gira sólo al revés de las manecillas, 0 en los dos sentidos |
| `insert_width` | 18 | 8–40 mm | Ancho: del aro que lleva la escala |
| `insert_thick` | 2.4 | 1.2–5 mm | Espesor: de las escalas |
| `figure_size` | 7 | 2.5–16 mm | Números: su altura |
| `engraving` | 0.6 | 0.3–1.5 mm | Grabado: profundidad de marcas y números |
| `blade` | 1.6 | 0.8–3 mm | Hoja: grueso del muelle |
| `spring_high` | 3 | 1.5–8 mm | Altura del muelle: a lo largo del eje |
| `play` | 0.25 | 0.1–0.6 mm | Juego: entre el bisel y su asiento |
