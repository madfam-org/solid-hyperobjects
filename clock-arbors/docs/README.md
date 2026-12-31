# Clock arbors and click

What the wheels of a movement turn on, and what keeps its mainspring wound: arbors with a pivot at each end and a collar for the wheel, a long one that passes through the plate to carry a hand, the post of the minute wheel, and the ratchet wheel with its click and spring.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `train_arbor` | Between the plates, a pivot at each end |
| `long_arbor` | Its lower pivot passes through the plate and carries a hand |
| `minute_post` | Pressed in the plate; the minute wheel turns on it |
| `ratchet_wheel` | On the square of the barrel's arbor |
| `click` | Lets the wheel turn one way only |
| `click_spring` | A blade that keeps the click in the teeth |
| `click_post` | Pressed in the bridge |

The frame: millimetres, +z toward the back of the watch. The arbors stand on the lower plate's upper face, z = 0. The post hangs under its plate, from z = 0 down. Ratchet wheel, click, spring and click post share one frame: the barrel's axis at the origin and their lower faces at z = 0, the click's nose on +x

## How the parts go together

**Arbors.** Press or glue the wheel down to the collar and the pinion where the next wheel needs it; both have the bore `arbor_dia`. Change `collar_at` for each arbor: no two wheels of a train can lie at the same height where they cross. Drill the plates a little larger than the pivots.

**The long arbor** is the centre wheel's: its lower pivot passes through the plate and the cannon pinion of `motion-work` grips it, tight enough to drive the hands and loose enough to let them be set. A fourth wheel on another one carries the seconds hand.

**The click.** The ratchet wheel sits on the square of the barrel's arbor over the bridge. Winding turns it clockwise, seen from above, as `mainspring-barrel` needs, and each tooth lifts the click. For a spring wound the other way, turn the click and its spring over. Let go, the spring of the barrel pushes the wheel back, the tooth meets the straight side of the nose and pulls it deeper in. The click's post stands outside the line of that push; put it inside and the click would slip.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `between` | 26 | 6–160 mm | Between plates: free height |
| `arbor_dia` | 3 | 1.2–16 mm | Arbor: fits the bore of wheel and pinion |
| `pivot_dia` | 1.8 | 0.6–12 mm | Pivots: at both ends |
| `pivot_long` | 5 | 1–20 mm | Pivot length: into the plate |
| `collar_at` | 8 | 0–150 mm | Collar: height at which the wheel rests |
| `play` | 0.2 | 0.05–0.8 mm | Play: along the arbor, and in every hole |
| `through` | 24 | 2–90 mm | Through the plate: how far the long pivot goes down |
| `post_dia` | 3 | 1–12 mm | Post: for the minute wheel |
| `post_long` | 9 | 2–50 mm | Post length: outside the plate |
| `ratchet_teeth` | 36 | 20–80 | Teeth: they mesh with the crown wheel |
| `module` | 1.4 | 0.5–4 mm | Module: pitch diameter over teeth |
| `square` | 4.5 | 1.5–16 mm | Square: of the barrel's arbor |
| `thickness` | 3 | 1–10 mm | Thickness: of wheel, click and spring |

## Reproduction

```sh
y4d-spec check ./clock-arbors --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

Lo que sostiene a las ruedas de una máquina y lo que mantiene su cuerda dada: ejes con un pivote en cada punta y un collar para la rueda, uno largo que atraviesa la platina para llevar una manecilla, el poste de la rueda de minutos, y el rochete con su trinquete y su muelle.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `train_arbor` | Entre las platinas, con un pivote en cada punta |
| `long_arbor` | Su pivote de abajo atraviesa la platina y lleva una manecilla |
| `minute_post` | Va a presión en la platina; en él gira la rueda de minutos |
| `ratchet_wheel` | En el cuadrado del árbol del barrilete |
| `click` | Deja girar la rueda hacia un solo lado |
| `click_spring` | Una hoja que mantiene el trinquete entre los dientes |
| `click_post` | Va a presión en el puente |

El marco: milímetros, +z hacia el fondo del reloj. Los ejes se paran sobre la cara superior de la platina inferior, z = 0. El poste cuelga debajo de su platina, de z = 0 hacia abajo. El rochete, el trinquete, su muelle y su poste comparten un marco: el eje del barrilete en el origen y sus caras inferiores en z = 0, la punta del trinquete sobre +x

### Cómo van juntas las piezas

**Ejes.** Mete a presión o pega la rueda hasta el collar, y el piñón donde lo necesite la rueda siguiente; los dos llevan el barreno `arbor_dia`. Cambia `collar_at` en cada eje: dos ruedas de un rodaje no pueden ir a la misma altura donde se cruzan. Barrena las platinas un poco más grandes que los pivotes.

**El eje largo** es el de la rueda de centro: su pivote de abajo atraviesa la platina y lo aprieta el piñón de cañón de `motion-work`, lo bastante firme para mover las manecillas y lo bastante suelto para ponerlas en hora. En otro igual, la rueda cuarta lleva el segundero.

**El trinquete.** El rochete va en el cuadrado del árbol del barrilete, encima del puente. Al dar cuerda gira en el sentido del reloj, visto desde arriba, como lo pide `mainspring-barrel`, y cada diente levanta el trinquete. Si el muelle se enrolla al revés, voltea el trinquete y su muelle. Al soltar, el muelle del barrilete empuja la rueda de regreso, el diente topa con el lado recto de la punta y la jala hacia adentro. El poste del trinquete queda por fuera de la línea de ese empuje; por dentro, el trinquete se zafaría.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `between` | 26 | 6–160 mm | Entre platinas: altura libre |
| `arbor_dia` | 3 | 1.2–16 mm | Eje: entra en el barreno de la rueda y del piñón |
| `pivot_dia` | 1.8 | 0.6–12 mm | Pivotes: en las dos puntas |
| `pivot_long` | 5 | 1–20 mm | Largo del pivote: dentro de la platina |
| `collar_at` | 8 | 0–150 mm | Collar: altura a la que descansa la rueda |
| `play` | 0.2 | 0.05–0.8 mm | Juego: a lo largo del eje y en cada orificio |
| `through` | 24 | 2–90 mm | A través de la platina: cuánto baja el pivote largo |
| `post_dia` | 3 | 1–12 mm | Poste: para la rueda de minutos |
| `post_long` | 9 | 2–50 mm | Largo del poste: fuera de la platina |
| `ratchet_teeth` | 36 | 20–80 | Dientes: engranan con la rueda de corona |
| `module` | 1.4 | 0.5–4 mm | Módulo: diámetro primitivo entre dientes |
| `square` | 4.5 | 1.5–16 mm | Cuadrado: del árbol del barrilete |
| `thickness` | 3 | 1–10 mm | Espesor: de rueda, trinquete y muelle |
