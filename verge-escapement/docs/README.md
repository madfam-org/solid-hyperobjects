# Verge Escapement

The first mechanical escapement, the one that drove clocks for four centuries: a crown wheel whose teeth stand up like a saw's, and a staff, the verge, with two flags that catch them in turn on opposite sides of the wheel. It carries a foliot, a bar with a weight at each end that is moved along its notches to make the clock run faster or slower. The length of the flags is computed from the wheel, the angle between them and the drop.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `crown_wheel` | The escape wheel, with its teeth standing along the axis |
| `verge` | The staff with its two flags, and a square on which the foliot sits |
| `foliot` | The bar, notched along the top, with its square hole |
| `weight` | One of the two weights that hang from the notches |

The frame: millimetres. The crown wheel's axis is z, its floor stands on z = 0 and its teeth point to +z. The verge's axis is z too, with the middle of the lower flag at z = 0, that flag pointing to +x and the foliot's square at the top. The foliot lies flat on z = 0 with its hole at the origin and its bar along x; the weight hangs along -z from its hook.

## How the parts go together

The verge lies across the crown wheel, square to its axis and through it, `staff_dia / 2 + 0.4` above the tips of the teeth. One flag meets the teeth on one side and the other on the opposite side, `wheel_dia - wall` away along the staff.

The two sides of a turning wheel move in opposite directions. So when a tooth pushes one flag aside, the staff turns and brings the other flag down in front of a tooth across the wheel, which is pushed back a little before it can push in its turn. That step back is the recoil.

The foliot sits on the square at the end of the staff. Moving both weights out one notch makes every swing slower.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `teeth` | 13 | 9–31 | Teeth: always an odd number, so that a tooth on one side faces a gap on the other |
| `wheel_dia` | 70 | 40–160 mm | Diameter: outside the ring of teeth |
| `wall` | 3 | 1.5–8 mm | Wall: thickness of the ring the teeth are cut in |
| `tooth_height` | 10 | 4–24 mm | Tooth height: from the ring up to the tip |
| `band` | 5 | 2–20 mm | Band: height of the ring under the teeth |
| `staff_dia` | 4 | 2–12 mm | Staff: diameter of the verge |
| `flag_angle` | 100 | 85–115° | Angle between the flags: a right angle or a little more |
| `drop` | 0.6 | 0.3–2 mm | Drop: free run of a tooth before the other flag stops it |
| `flag_width` | 8 | 4–24 mm | Flag width: along the staff |
| `bar_length` | 130 | 60–320 mm | Bar length: from end to end |
| `notches` | 7 | 3–12 | Notches: on each side; a weight further out makes the clock slower |
| `weight_dia` | 14 | 8–40 mm | Weight: diameter of each weight |
| `hub_dia` | 12 | 5–40 mm | Hub diameter: of the crown wheel |
| `bore` | 4 | 1–12 mm | Bore: hole for the wheel's arbor |
| `thickness` | 3 | 1.5–8 mm | Thickness: of the wheel's floor, the flags and the bar |

## Reproduction

```sh
y4d-spec check ./verge-escapement --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

El primer escape mecánico, el que movió los relojes durante cuatro siglos: una rueda catalina con los dientes de pie como los de una sierra, y un eje, la verga, con dos paletas que los detienen por turno en lados opuestos de la rueda. Lleva un foliot, una barra con una pesa en cada extremo que se mueve por sus muescas para que el reloj ande más rápido o más lento. El largo de las paletas se calcula a partir de la rueda, el ángulo entre ellas y la caída.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `crown_wheel` | La rueda de escape, con los dientes de pie a lo largo del eje |
| `verge` | El eje con sus dos paletas, y un cuadrado donde asienta el foliot |
| `foliot` | La barra, con muescas arriba, y su orificio cuadrado |
| `weight` | Una de las dos pesas que cuelgan de las muescas |

El marco: milímetros. El eje de la rueda catalina es z, su fondo asienta en z = 0 y sus dientes apuntan a +z. El eje de la verga también es z, con el centro de la paleta inferior en z = 0, esa paleta hacia +x y el cuadrado del foliot arriba. El foliot está acostado en z = 0, con su orificio en el origen y la barra a lo largo de x; la pesa cuelga hacia -z desde su gancho.

### Cómo van juntas las piezas

La verga se acuesta sobre la rueda catalina, a escuadra con su eje y pasando por él, `staff_dia / 2 + 0.4` por encima de las puntas de los dientes. Una paleta encuentra los dientes de un lado y la otra los del lado opuesto, a `wheel_dia - wall` a lo largo del eje.

Los dos lados de una rueda que gira se mueven en sentidos contrarios. Por eso, cuando un diente aparta una paleta, el eje gira y baja la otra frente a un diente del lado opuesto, que retrocede un poco antes de poder empujar a su vez. Ese paso atrás es el retroceso.

El foliot asienta en el cuadrado al extremo del eje. Mover las dos pesas una muesca hacia afuera hace más lenta cada oscilación.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `teeth` | 13 | 9–31 | Dientes: siempre un número impar, para que un diente de un lado quede frente a un hueco del otro |
| `wheel_dia` | 70 | 40–160 mm | Diámetro: por fuera del anillo de dientes |
| `wall` | 3 | 1.5–8 mm | Pared: espesor del anillo donde se cortan los dientes |
| `tooth_height` | 10 | 4–24 mm | Altura del diente: del anillo a la punta |
| `band` | 5 | 2–20 mm | Banda: altura del anillo debajo de los dientes |
| `staff_dia` | 4 | 2–12 mm | Eje: diámetro de la verga |
| `flag_angle` | 100 | 85–115° | Ángulo entre las paletas: un ángulo recto o un poco más |
| `drop` | 0.6 | 0.3–2 mm | Caída: recorrido libre de un diente antes de que lo detenga la otra paleta |
| `flag_width` | 8 | 4–24 mm | Ancho de las paletas: a lo largo del eje |
| `bar_length` | 130 | 60–320 mm | Largo de la barra: de punta a punta |
| `notches` | 7 | 3–12 | Muescas: de cada lado; una pesa más afuera hace más lento el reloj |
| `weight_dia` | 14 | 8–40 mm | Pesa: diámetro de cada pesa |
| `hub_dia` | 12 | 5–40 mm | Diámetro del cubo: de la rueda catalina |
| `bore` | 4 | 1–12 mm | Barreno: orificio para el eje de la rueda |
| `thickness` | 3 | 1.5–8 mm | Espesor: del fondo de la rueda, de las paletas y de la barra |
