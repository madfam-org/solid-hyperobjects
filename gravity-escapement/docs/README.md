# Gravity Escapement

The escapement of the great tower clocks since the middle of the nineteenth century, the double three-legged gravity escapement devised by Edmund Beckett Denison. The train never touches the pendulum. It only lifts two light arms, one after the other, always to the same height; the pendulum is pushed by the weight of an arm coming down, so wind on the hands or cold oil in the wheels cannot reach it.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `wheel` | Two sets of three legs with three lifting pins between them |
| `right_arm` | Its block stops the front legs; the pendulum moves it out as it swings right |
| `left_arm` | Its block stops the back legs |
| `fly` | A vane on the wheel's arbor that softens every stop |

The frame: millimetres, +z toward the viewer, every part where it works, both arms raised: the wheel's axis at the origin, the arms' pivots up on +y, the back legs on z = 0. The wheel turns clockwise seen from +z. The fly has its own drawing, its hub on z = 0.

## How the parts go together

All three moving parts share the wheel's frame, so they go together as they come. The arms hang from two arbors at `(±apart / 2, drop_height)`, one on each side of the pendulum's spring, in the layer between the two sets of legs.

Follow one swing to the right. The pendulum reaches the right arm and moves it a little further out; a front leg slips off its block; the wheel turns sixty degrees, and on the way one of its pins raises the left arm and a back leg stops on the left block. The pendulum comes back with the right arm resting on it, and the arm follows it down past the height from which it was picked up. That extra fall is the push. Then the same on the left.

A leg presses its block straight toward the arm's own pivot, so it neither lifts the arm nor lets it drop. The fly turns with the wheel and drags through the air: without it the legs would strike hard enough to bounce.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `drop_height` | 130 | 80–260 mm | Arms' pivots: height above the wheel's axis |
| `leg_length` | 86 | 44–180 mm | Legs: from the axis to the tip |
| `lift` | 3 | 2–5° | Lift: height an arm is raised, as an angle |
| `lock` | 1.5 | 0.6–4 mm | Lock: how deep a leg rests on a block |
| `pin_dia` | 3 | 1.5–8 mm | Lifting pins: between the two sets of legs |
| `apart` | 9 | 4–24 mm | Between the pivots: distance between the two arms' arbors |
| `leg_width` | 8 | 3–20 mm | Leg width: at the hub; they taper to the tip |
| `arm_width` | 5 | 2–14 mm | Arm width: lighter arms push less and need less power |
| `bore` | 3 | 1–10 mm | Bores: holes for the three arbors |
| `thickness` | 3 | 1.5–8 mm | Thickness: of each layer |
| `fly_length` | 120 | 60–260 mm | Fly: from end to end |
| `fly_height` | 24 | 10–70 mm | Height of the fly: of its vanes |

## Reproduction

```sh
y4d-spec check ./gravity-escapement --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

El escape de los grandes relojes de torre desde mediados del siglo XIX, el escape de gravedad doble de tres patas ideado por Edmund Beckett Denison. El rodaje nunca toca el péndulo. Sólo levanta dos brazos ligeros, uno tras otro, siempre a la misma altura; al péndulo lo empuja el peso de un brazo que baja, y por eso ni el viento en las manecillas ni el aceite frío en las ruedas pueden alcanzarlo.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `wheel` | Dos juegos de tres patas con tres clavijas de levante entre ellos |
| `right_arm` | Su tope detiene las patas de adelante; el péndulo lo aparta al ir a la derecha |
| `left_arm` | Su tope detiene las patas de atrás |
| `fly` | Una paleta en el eje de la rueda que suaviza cada parada |

El marco: milímetros, +z hacia quien mira, cada pieza donde trabaja, con los dos brazos arriba: el eje de la rueda en el origen, los pivotes de los brazos arriba sobre +y, las patas de atrás en z = 0. La rueda gira en el sentido del reloj vista desde +z. El volante de aire tiene su propio dibujo, con el cubo en z = 0.

### Cómo van juntas las piezas

Las tres piezas que se mueven comparten el marco de la rueda, así que van juntas tal como salen. Los brazos cuelgan de dos ejes en `(±apart / 2, drop_height)`, uno a cada lado del resorte del péndulo, en la capa que queda entre los dos juegos de patas.

Sigue una oscilación a la derecha. El péndulo llega al brazo derecho y lo aparta un poco más; una pata de adelante se suelta de su tope; la rueda gira sesenta grados, y en el camino una de sus clavijas levanta el brazo izquierdo y una pata de atrás se detiene en el tope izquierdo. El péndulo regresa con el brazo derecho apoyado en él, y el brazo lo acompaña más abajo de donde fue recogido. Esa caída de más es el empuje. Después, lo mismo a la izquierda.

La pata aprieta su tope justo hacia el pivote del brazo, así que ni lo levanta ni lo deja caer. El volante de aire gira con la rueda y se arrastra en el aire: sin él las patas golpearían tan fuerte que rebotarían.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `drop_height` | 130 | 80–260 mm | Pivotes de los brazos: altura sobre el eje de la rueda |
| `leg_length` | 86 | 44–180 mm | Patas: del eje a la punta |
| `lift` | 3 | 2–5° | Levante: cuánto sube un brazo, como ángulo |
| `lock` | 1.5 | 0.6–4 mm | Reposo: cuánto descansa una pata en un tope |
| `pin_dia` | 3 | 1.5–8 mm | Clavijas de levante: entre los dos juegos de patas |
| `apart` | 9 | 4–24 mm | Entre los pivotes: distancia entre los ejes de los dos brazos |
| `leg_width` | 8 | 3–20 mm | Ancho de las patas: junto al cubo; se adelgazan hacia la punta |
| `arm_width` | 5 | 2–14 mm | Ancho de los brazos: los brazos ligeros empujan menos y piden menos fuerza |
| `bore` | 3 | 1–10 mm | Barrenos: orificios para los tres ejes |
| `thickness` | 3 | 1.5–8 mm | Espesor: de cada capa |
| `fly_length` | 120 | 60–260 mm | Volante de aire: de punta a punta |
| `fly_height` | 24 | 10–70 mm | Altura del volante de aire: de sus paletas |
