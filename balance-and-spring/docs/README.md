# Balance and Hairspring

What keeps the beat in a watch: a wheel that swings back and forth, and the flat spiral spring that always brings it back to the middle. The family holds the plain balance, the cut balance of two metals that corrects for heat, the staff they turn on, the flat spring with its collet and stud, the tall spring of a marine chronometer, and the index whose two pins shorten the spring to make the watch go faster.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `balance` | A closed rim with its timing screws |
| `cut_balance` | A rim of two metals, cut in two places, that curls inward in the heat |
| `staff` | The arbor of the balance, with a seat for every part on it |
| `hairspring` | The flat spring, with its collet and its stud |
| `tall_spring` | The cylindrical spring of a marine chronometer |
| `index` | The lever with two pins that sets how much of the spring works |

The frame: millimetres, every part on the balance's axis: z = 0 is the lower face of the balance, which is the top of the staff's flange. The spring's stud lies on +x. The flat spring stands on its own lower face.

## How the parts go together

The balance is pressed on the staff down to the flange. The collet goes on above it, half the rim's height up, and grips a seat of `0.8 * staff_dia`. The index stands above the spring on the same axis, and its two pins hang down on either side of the outer coil, just before the stud. The roller of a `lever-escapement` goes on the staff below the flange, on a seat of `0.6 * staff_dia`.

A balance beats evenly because its spring pushes back in proportion to how far it has turned. A heavier or wider rim beats slower; a stiffer or shorter spring, faster. Turning the index moves the pins along the coil, which shortens or lengthens the part that works.

Heat makes a steel spring weaker, so a plain balance loses time in summer. The cut balance answers with two metals, the outer of which grows more: its loose ends curl in, the rim gets smaller, and it beats faster by about as much as the spring lost.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `rim_dia` | 70 | 30–160 mm | Diameter: outside the rim, without the screws |
| `rim_width` | 4 | 1.5–12 mm | Rim width: toward the staff |
| `rim_height` | 4 | 1.5–12 mm | Rim height: along the staff |
| `arms` | 2 | 2–4 | Arms: of the plain balance; the cut balance always has two |
| `screws` | 12 | 0–24 | Screws: around the rim, for poise and timing |
| `screw_dia` | 3 | 1.5–6 mm | Screw heads: diameter |
| `hub_dia` | 12 | 6–30 mm | Hub: round the staff |
| `staff_dia` | 5 | 2–12 mm | Balance seat: where the balance is pressed on |
| `pivot_dia` | 1.2 | 0.6–4 mm | Pivots: at both ends |
| `staff_length` | 44 | 20–100 mm | Length: from pivot to pivot |
| `collet_dia` | 9 | 5–24 mm | Collet: split ring that holds the inner end |
| `coils` | 8 | 3–14 | Coils: turns of the spring |
| `coil_pitch` | 2.4 | 1.4–6 mm | Coil spacing: from one turn to the next |
| `strip` | 0.6 | 0.4–2 mm | Strip thickness: of the spring |
| `strip_height` | 2 | 0.8–8 mm | Strip height: along the staff |
| `tall_dia` | 22 | 12–60 mm | Tall spring: its diameter |

## Reproduction

```sh
y4d-spec check ./balance-and-spring --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`, `clock_springs`).

## En español

Lo que marca el compás en un reloj: una rueda que oscila de ida y vuelta, y el resorte plano en espiral que siempre la regresa al centro. La familia tiene el volante liso, el volante cortado de dos metales que corrige el calor, el eje sobre el que giran, la espiral plana con su virola y su pitón, el resorte alto del cronómetro marino, y la raqueta cuyos dos pasadores acortan la espiral para adelantar el reloj.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `balance` | Un aro cerrado con sus tornillos de ajuste |
| `cut_balance` | Un aro de dos metales, cortado en dos lugares, que se cierra con el calor |
| `staff` | El eje del volante, con un asiento para cada pieza |
| `hairspring` | La espiral plana, con su virola y su pitón |
| `tall_spring` | El resorte cilíndrico de un cronómetro marino |
| `index` | La palanca con dos pasadores que fija cuánto resorte trabaja |

El marco: milímetros, todas las piezas en el eje del volante: z = 0 es la cara inferior del volante, que es la cara superior de la brida del eje. El pitón de la espiral queda sobre +x. La espiral plana se apoya en su propia cara inferior.

### Cómo van juntas las piezas

El volante va prensado en el eje hasta la brida. Encima va la virola, a media altura del aro, y aprieta un asiento de `0.8 * staff_dia`. La raqueta va sobre el resorte, en el mismo eje, y sus dos pasadores bajan a los lados de la espira exterior, justo antes del pitón. El platillo de un `lever-escapement` va en el eje debajo de la brida, en un asiento de `0.6 * staff_dia`.

Un volante oscila parejo porque su resorte empuja en proporción a cuánto ha girado. Un aro más pesado o más ancho va más lento; un resorte más rígido o más corto, más rápido. Al mover la raqueta, los pasadores recorren la espira y acortan o alargan la parte que trabaja.

El calor debilita un resorte de acero, y por eso un volante liso se atrasa en verano. El volante cortado responde con dos metales, y el de afuera crece más: sus extremos libres se cierran, el aro se hace menor y va más rápido, más o menos lo que el resorte perdió.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `rim_dia` | 70 | 30–160 mm | Diámetro: por fuera del aro, sin los tornillos |
| `rim_width` | 4 | 1.5–12 mm | Ancho del aro: hacia el eje |
| `rim_height` | 4 | 1.5–12 mm | Altura del aro: a lo largo del eje |
| `arms` | 2 | 2–4 | Brazos: del volante liso; el cortado siempre tiene dos |
| `screws` | 12 | 0–24 | Tornillos: alrededor del aro, para equilibrar y ajustar |
| `screw_dia` | 3 | 1.5–6 mm | Cabezas de los tornillos: diámetro |
| `hub_dia` | 12 | 6–30 mm | Cubo: alrededor del eje |
| `staff_dia` | 5 | 2–12 mm | Asiento del volante: donde va prensado el volante |
| `pivot_dia` | 1.2 | 0.6–4 mm | Pivotes: en los dos extremos |
| `staff_length` | 44 | 20–100 mm | Largo: de pivote a pivote |
| `collet_dia` | 9 | 5–24 mm | Virola: aro partido que sujeta el extremo interior |
| `coils` | 8 | 3–14 | Espiras: vueltas del resorte |
| `coil_pitch` | 2.4 | 1.4–6 mm | Separación: de una vuelta a la siguiente |
| `strip` | 0.6 | 0.4–2 mm | Espesor de la cinta: del resorte |
| `strip_height` | 2 | 0.8–8 mm | Altura de la cinta: a lo largo del eje |
| `tall_dia` | 22 | 12–60 mm | Resorte alto: su diámetro |
