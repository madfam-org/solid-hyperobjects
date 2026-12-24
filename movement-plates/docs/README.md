# Movement Plates

What holds a movement together and every arbor at its true distance from the next. For a watch, a round main plate with a train bridge and a balance cock; for a clock, two upright plates held apart by pillars. The holes are not placed by hand: each one follows from the teeth and the module of the wheels it must keep in mesh.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `main_plate` | Round, for a watch: barrel, four wheels, lever and balance |
| `train_bridge` | Holds the upper pivots, from the barrel to the escape wheel |
| `balance_cock` | One foot, one arm, one jewel: the balance hangs under it |
| `lever_bridge` | The small bridge over the lever |
| `clock_plate` | Upright, for a clock: great wheel at the bottom, escape wheel at the top |
| `pillar` | Keeps the two clock plates apart |

The frame: millimetres, +z toward the viewer. The watch's parts share one frame: the centre wheel's arbor at the origin, the main plate's upper face on z = 0 and the bridges over it, where they work. The clock's parts share another: the centre arbor at the origin, the first wheel straight below and the train straight up; the plate and the pillar both stand on z = 0.

## How the parts go together

**Where the holes are.** Two wheels in mesh stand `module * (teeth + leaves) / 2` apart. That gives the four distances of the train; `lever_distance` and `balance_distance` are the two that `lever-escapement` states in its own README. The angles are found each time: the part folds the train into the smallest circle round the centre wheel in which no wheel covers another's arbor and the balance swings clear of the barrel. Change a wheel and the layout may turn over; it is the same layout for the same numbers.

With eighty teeth driving ten leaves, seventy-five driving ten, and eighty driving eight, the centre turns once an hour, the fourth wheel sixty times and the escape wheel six hundred. A fifteen-tooth escape wheel then lets 18,000 beats an hour pass.

**The watch.** The train bridge's feet and the cock's foot stand on the main plate and take two screws each; two steady pins would keep them from shifting. The jewels are `jewel-bearing`, pressed in.

**The clock.** Use the clock plate twice, the second one turned to face the first, with four pillars at the corners. In a clock the escape wheel stands at the top and the pallets go over it.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `module` | 1 | 0.5–3 mm | Module: pitch diameter over teeth |
| `barrel_teeth` | 80 | 70–96 | First wheel: barrel or great wheel |
| `centre_leaves` | 10 | 8–14 | Its pinion: on the centre wheel's arbor |
| `centre_teeth` | 80 | 60–90 | Centre wheel: turns once an hour |
| `third_leaves` | 10 | 8–14 | Third pinion: driven by the centre wheel |
| `third_teeth` | 75 | 60–90 | Third wheel: between centre and seconds |
| `fourth_leaves` | 10 | 8–14 | Fourth pinion: driven by the third wheel |
| `fourth_teeth` | 80 | 60–90 | Fourth wheel: turns once a minute |
| `escape_leaves` | 8 | 6–12 | Escape pinion: driven by the fourth wheel |
| `lever_distance` | 46.2 | 20–100 mm | Escape to lever: from the drawing of the escapement |
| `balance_distance` | 66 | 30–160 mm | Lever to balance: from the drawing of the escapement |
| `balance_dia` | 74 | 30–170 mm | Room for the balance: with its screws |
| `thickness` | 5 | 2–14 mm | Plate thickness: main plate and clock plates |
| `bridge` | 4 | 2–12 mm | Bridge thickness: bridges and cock |
| `between` | 26 | 12–90 mm | Between plates: room for the wheels |
| `pivot_dia` | 2 | 0.8–8 mm | Pivot holes: for the train |
| `jewel_dia` | 10 | 4–30 mm | Jewel seats: for the escapement and the balance |
| `screw_dia` | 3.5 | 1.5–10 mm | Screws: they hold bridges and pillars |

## Reproduction

```sh
y4d-spec check ./movement-plates --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

Lo que mantiene unida una máquina y a cada eje a su distancia exacta del siguiente. Para un reloj de pulso, una platina redonda con su puente de rodaje y su puente de volante; para uno de péndulo, dos platinas verticales separadas por pilares. Los orificios no se ponen a mano: cada uno sale de los dientes y el módulo de las ruedas que debe mantener engranadas.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `main_plate` | Redonda, para reloj de pulso: barrilete, cuatro ruedas, áncora y volante |
| `train_bridge` | Sostiene los pivotes de arriba, del barrilete a la rueda de escape |
| `balance_cock` | Un pie, un brazo, un rubí: debajo cuelga el volante |
| `lever_bridge` | El puente pequeño sobre el áncora |
| `clock_plate` | Vertical, para reloj de péndulo: la rueda mayor abajo, la de escape arriba |
| `pillar` | Separa las dos platinas del reloj de péndulo |

El marco: milímetros, +z hacia quien mira. Las piezas del reloj de pulso comparten un marco: el eje de la rueda de centro en el origen, la cara superior de la platina en z = 0 y los puentes encima, donde trabajan. Las del reloj de péndulo comparten otro: el eje del centro en el origen, la primera rueda derecho abajo y el rodaje derecho arriba; la platina y el pilar descansan en z = 0.

### Cómo van juntas las piezas

**Dónde van los orificios.** Dos ruedas engranadas quedan a `module * (dientes + hojas del piñón) / 2`. Eso da las cuatro distancias del rodaje; `lever_distance` y `balance_distance` son las dos que `lever-escapement` da en su propio README. Los ángulos se buscan cada vez: la pieza dobla el rodaje en el círculo más pequeño alrededor de la rueda de centro en el que ninguna rueda tapa el eje de otra y el volante gira sin tocar el barrilete. Si cambias una rueda, el acomodo puede voltearse; con los mismos números siempre es el mismo.

Con ochenta dientes que mueven diez, setenta y cinco que mueven diez, y ochenta que mueven ocho, el centro da una vuelta por hora, la rueda cuarta sesenta y la de escape seiscientas. Una rueda de escape de quince dientes deja pasar entonces 18 000 golpes por hora.

**El reloj de pulso.** Los pies del puente de rodaje y el del volante descansan en la platina y llevan dos tornillos cada uno; dos pernos de posición evitarían que se muevan. Los rubíes son `jewel-bearing`, a presión.

**El reloj de péndulo.** Usa la platina vertical dos veces, la segunda volteada hacia la primera, con cuatro pilares en las esquinas. En un reloj de péndulo la rueda de escape queda arriba y las paletas van encima.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `module` | 1 | 0.5–3 mm | Módulo: diámetro primitivo entre dientes |
| `barrel_teeth` | 80 | 70–96 | Primera rueda: barrilete o rueda mayor |
| `centre_leaves` | 10 | 8–14 | Su piñón: en el eje de la rueda de centro |
| `centre_teeth` | 80 | 60–90 | Rueda de centro: da una vuelta por hora |
| `third_leaves` | 10 | 8–14 | Piñón tercero: lo mueve la rueda de centro |
| `third_teeth` | 75 | 60–90 | Rueda tercera: entre el centro y los segundos |
| `fourth_leaves` | 10 | 8–14 | Piñón cuarto: lo mueve la rueda tercera |
| `fourth_teeth` | 80 | 60–90 | Rueda cuarta: da una vuelta por minuto |
| `escape_leaves` | 8 | 6–12 | Piñón de escape: lo mueve la rueda cuarta |
| `lever_distance` | 46.2 | 20–100 mm | Escape a áncora: sale del dibujo del escape |
| `balance_distance` | 66 | 30–160 mm | Áncora a volante: sale del dibujo del escape |
| `balance_dia` | 74 | 30–170 mm | Lugar del volante: con sus tornillos |
| `thickness` | 5 | 2–14 mm | Espesor de las platinas: platina y platinas verticales |
| `bridge` | 4 | 2–12 mm | Espesor de los puentes: puentes de rodaje, áncora y volante |
| `between` | 26 | 12–90 mm | Entre platinas: lugar para las ruedas |
| `pivot_dia` | 2 | 0.8–8 mm | Orificios de pivote: del rodaje |
| `jewel_dia` | 10 | 4–30 mm | Asientos de rubí: del escape y del volante |
| `screw_dia` | 3.5 | 1.5–10 mm | Tornillos: sujetan puentes y pilares |
