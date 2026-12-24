# Grasshopper Escapement

The escapement John Harrison devised around 1722 so that a clock would need no oil. Two hinged legs take turns: each one hooks the tip of a tooth, moves with it without sliding, and leaps clear the moment the other takes over. The kick of the leaving leg gave it its name.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `wheel` | Leaning teeth whose tips the legs hook |
| `frame` | Rocks with the pendulum and carries the hinge |
| `entry_leg` | The tooth pushes it toward the hinge |
| `exit_leg` | The tooth pulls it away from the hinge |
| `entry_rest` | A light weight that brings the leg back to its place |
| `exit_rest` | The same for the other leg |

The frame: millimetres, +z toward the viewer, every part where it works, the frame in the middle of its swing, the pushed leg on its tooth and the pulled leg waiting: the wheel's axis at the origin, its back face on z = 0. The wheel turns clockwise seen from +z.

## How the parts go together

All six parts share the wheel's frame, so they go together as they come. From the back: the wheel, the pushed leg, the pulled leg, their two rests, the frame. The hinge pin is part of the frame and carries the four parts in between.

Watch the pushed leg first. A tooth sits in its notch and pushes it toward the hinge, and the frame turns with it. Nothing slides: leg and tooth move together. At the end of the swing the other leg's notch meets a tooth. The pendulum still has a little way to go, and in going it drives the wheel back by a hair. That frees the first leg, whose heavy tail throws it clear until its rest stops it.

Each rest is a small weight on the same hinge. It lies on a pin of the frame, and there it holds the waiting leg at the height where it will meet its tooth. When a tooth lifts the leg past that height the rest simply rides up with it, so the leg is never trapped.

The two lines of push pass at the same distance on either side of the frame's arbor, so both legs push equally.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `outer_dia` | 120 | 60–240 mm | Wheel diameter: over the tips of the teeth |
| `teeth` | 30 | 24–60 | Teeth: thirty with a seconds pendulum turn once a minute |
| `span` | 7 | 4–16 | Teeth embraced: plus one half, between the two legs |
| `swing` | 16 | 7–26° | Swing: turn of the frame while one leg pushes; the pendulum must go a little beyond |
| `arm_width` | 5 | 2–12 mm | Arm width: of the legs and the frame |
| `hinge_dia` | 3 | 1.2–8 mm | Hinge pin: both legs turn on it |
| `play` | 0.3 | 0.1–0.6 mm | Clearance: around the hinge pin |
| `bore` | 4 | 1–12 mm | Bores: holes for the wheel's and the frame's arbors |
| `thickness` | 2.5 | 1–6 mm | Thickness: of each of the six layers |

## Reproduction

```sh
y4d-spec check ./grasshopper-escapement --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

El escape que John Harrison ideó hacia 1722 para que un reloj no necesitara aceite. Dos patas con bisagra se turnan: cada una engancha la punta de un diente, se mueve con él sin resbalar y salta en cuanto la otra la releva. La patada de la que se va le dio el nombre.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `wheel` | Dientes inclinados cuyas puntas enganchan las patas |
| `frame` | Oscila con el péndulo y lleva la bisagra |
| `entry_leg` | El diente la empuja hacia la bisagra |
| `exit_leg` | El diente la jala desde la bisagra |
| `entry_rest` | Un peso ligero que regresa la pata a su lugar |
| `exit_rest` | Lo mismo para la otra pata |

El marco: milímetros, +z hacia quien mira, cada pieza donde trabaja, con el marco a media oscilación, la pata que empuja en su diente y la que jala en espera: el eje de la rueda en el origen, su cara de atrás en z = 0. La rueda gira en el sentido del reloj vista desde +z.

### Cómo van juntas las piezas

Las seis piezas comparten el marco de la rueda, así que van juntas tal como salen. De atrás hacia adelante: la rueda, la pata que empuja, la pata que jala, sus dos descansos y el marco. El perno de la bisagra es parte del marco y lleva las cuatro piezas de en medio.

Mira primero la pata que empuja. Un diente se asienta en su muesca y la empuja hacia la bisagra, y el marco gira con ella. Nada resbala: pata y diente se mueven juntos. Al final de la oscilación, la muesca de la otra pata encuentra un diente. Al péndulo todavía le falta un poco de camino, y al recorrerlo hace retroceder la rueda un pelo. Eso suelta a la primera pata, y su cola pesada la lanza lejos hasta que su descanso la detiene.

Cada descanso es un peso pequeño en la misma bisagra. Se apoya en una clavija del marco, y ahí sostiene la pata en espera a la altura en que encontrará su diente. Cuando un diente levanta la pata más allá, el descanso sube con ella, así que la pata nunca queda atrapada.

Las dos líneas de empuje pasan a la misma distancia a cada lado del eje del marco, así que las dos patas empujan igual.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `outer_dia` | 120 | 60–240 mm | Diámetro de la rueda: sobre las puntas de los dientes |
| `teeth` | 30 | 24–60 | Dientes: treinta con un péndulo de segundos dan una vuelta por minuto |
| `span` | 7 | 4–16 | Dientes que abraza: más uno y medio espacio entre las dos patas |
| `swing` | 16 | 7–26° | Oscilación: giro del marco mientras empuja una pata; el péndulo debe pasar un poco más allá |
| `arm_width` | 5 | 2–12 mm | Ancho de los brazos: de las patas y del marco |
| `hinge_dia` | 3 | 1.2–8 mm | Perno de la bisagra: las dos patas giran en él |
| `play` | 0.3 | 0.1–0.6 mm | Holgura: alrededor del perno de la bisagra |
| `bore` | 4 | 1–12 mm | Barrenos: orificios para los ejes de la rueda y del marco |
| `thickness` | 2.5 | 1–6 mm | Espesor: de cada una de las seis capas |
