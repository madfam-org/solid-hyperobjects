# Pinwheel Escapement

The escapement of many French tower clocks and regulators: instead of teeth the wheel has half-round pins standing on its face, and the pallets are two long arms that hang beside each other with the pins passing between them. A pin rests on one toe, slides off its slope and gives the push, and drops on the toe of the other arm. Both pushes point the same way along the arbor's side, so the clock's pivots carry less.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `wheel` | A crossed wheel with half-round pins on its face |
| `pallets` | Two arms on one arbor, each with its toe |

The frame: millimetres, +z toward the viewer. The wheel stands on z = 0 with its pins above it, and a pin at rest near +x. The pallets are drawn on their own arbor, at the height they work at and in the middle of their swing, hanging to -y. The wheel turns clockwise seen from +z.

## How the parts go together

With the wheel at the origin, the pallet arbor stands at `(pin_circle / 2, arm)`: straight above the place where the pins go straight down.

The arms run in front of the pins and only the toes reach back between them. The top of each toe is an arc about the pallet arbor, so a pin resting on it does not move the wheel: this is a dead-beat escapement. The slope under it is where the pin pushes.

One pin does both pushes. It leaves the toe of the left arm, drops onto the toe of the right arm half a pitch lower, pushes that one the other way, and the next pin lands on the left. Half of each pin is cut away because a whole one would have to fall twice as far.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `pins` | 30 | 16–60 | Pins: thirty make a seconds hand of the wheel, with a one-second pendulum |
| `pin_circle` | 100 | 50–240 mm | Pin circle: diameter through the middle of the pins |
| `pin_dia` | 3 | 1–10 mm | Pin: diameter, before half of it is cut away |
| `pin_height` | 8 | 3–24 mm | Pin height: above the wheel's face |
| `arm` | 80 | 35–220 mm | Arm length: from the pallet arbor down to the pins |
| `lift` | 3 | 1.5–6° | Lift: swing given by one pin on one toe |
| `lock` | 0.6 | 0.2–2° | Rest: how far a pin lands above the slope |
| `drop` | 0.8 | 0.3–2.5 mm | Drop: free fall of a pin from one toe to the other |
| `arm_width` | 7 | 2–24 mm | Arm width: of each arm |
| `toe_length` | 9 | 4–30 mm | Toe length: behind its slope |
| `pallet_hub` | 16 | 6–50 mm | Pallet hub: round their arbor |
| `pallet_bore` | 4 | 1–16 mm | Pallet bore: hole for their arbor |
| `rim_width` | 7 | 3–24 mm | Rim width: of the wheel under the pins |
| `hub_dia` | 16 | 6–50 mm | Hub diameter: of the wheel |
| `bore` | 4 | 1–16 mm | Bore: hole for the wheel's arbor |
| `thickness` | 3 | 1.5–12 mm | Thickness: of the wheel and of the arms |

## Reproduction

```sh
y4d-spec check ./pinwheel-escapement --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

El escape de muchos relojes de torre y reguladores franceses: en lugar de dientes la rueda tiene clavijas de media caña paradas sobre su cara, y las paletas son dos brazos largos que cuelgan uno junto al otro, con las clavijas pasando entre ellos. Una clavija descansa en una uña, resbala por su pendiente y da el empuje, y cae en la uña del otro brazo. Los dos empujes van del mismo lado del eje, así que los pivotes del reloj cargan menos.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `wheel` | Una rueda calada con clavijas de media caña en su cara |
| `pallets` | Dos brazos en un mismo eje, cada uno con su uña |

El marco: milímetros, +z hacia quien mira. La rueda asienta en z = 0 con las clavijas arriba, y una clavija cerca de +x. Las paletas están dibujadas en su propio eje, a la altura a la que trabajan y a la mitad de su oscilación, colgando hacia -y. La rueda gira en el sentido del reloj vista desde +z.

### Cómo van juntas las piezas

Con la rueda en el origen, el eje de las paletas está en `(pin_circle / 2, arm)`: justo encima del lugar donde las clavijas bajan derecho.

Los brazos corren por delante de las clavijas y sólo las uñas entran entre ellas. La parte de arriba de cada uña es un arco con centro en el eje de las paletas, así que una clavija que descansa ahí no mueve la rueda: es un escape de reposo. La pendiente de abajo es donde la clavija empuja.

Una sola clavija da los dos empujes. Deja la uña del brazo izquierdo, cae en la del derecho medio paso más abajo, la empuja hacia el otro lado, y la clavija siguiente cae en la izquierda. A cada clavija se le quita la mitad porque una entera tendría que caer el doble.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `pins` | 30 | 16–60 | Clavijas: treinta hacen de la rueda un segundero, con péndulo de un segundo |
| `pin_circle` | 100 | 50–240 mm | Círculo de clavijas: diámetro por el centro de las clavijas |
| `pin_dia` | 3 | 1–10 mm | Clavija: diámetro, antes de quitarle la mitad |
| `pin_height` | 8 | 3–24 mm | Altura de la clavija: sobre la cara de la rueda |
| `arm` | 80 | 35–220 mm | Largo de los brazos: del eje de las paletas a las clavijas |
| `lift` | 3 | 1.5–6° | Levante: giro que da una clavija en una uña |
| `lock` | 0.6 | 0.2–2° | Reposo: cuánto antes de la pendiente cae la clavija |
| `drop` | 0.8 | 0.3–2.5 mm | Caída: caída libre de una clavija de una uña a la otra |
| `arm_width` | 7 | 2–24 mm | Ancho de los brazos: de cada brazo |
| `toe_length` | 9 | 4–30 mm | Largo de la uña: detrás de su pendiente |
| `pallet_hub` | 16 | 6–50 mm | Cubo de las paletas: alrededor de su eje |
| `pallet_bore` | 4 | 1–16 mm | Barreno de las paletas: orificio para su eje |
| `rim_width` | 7 | 3–24 mm | Ancho del aro: de la rueda debajo de las clavijas |
| `hub_dia` | 16 | 6–50 mm | Diámetro del cubo: de la rueda |
| `bore` | 4 | 1–16 mm | Barreno: orificio para el eje de la rueda |
| `thickness` | 3 | 1.5–12 mm | Espesor: de la rueda y de los brazos |
