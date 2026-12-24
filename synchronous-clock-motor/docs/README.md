# Synchronous Clock Motor

The motor of the clock that is plugged into the wall and keeps no time of its own. The mains swing 50 or 60 times a second; a ring-shaped coil turns that into two rows of iron fingers that change poles together, and a magnet with the same number of poles walks from one finger to the next. It cannot go faster or slower than the mains, so the power station keeps the hour.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `claw_plate` | Two of them face each other, with their fingers in between |
| `coil_bobbin` | A ring of wire between the two plates |
| `pole_rotor` | A magnet with many poles, its shaft and its pinion |
| `motor_cup` | It carries the magnetism back round the outside, and holds one end of the shaft |
| `motor_lid` | It holds the other end of the shaft |
| `start_knob` | The first ones had to be given a spin by hand |

The frame: millimetres, every part on the shaft's axis and at the height it works at: z = 0 is the underside of the lower plate. The plate is drawn as the lower one; the upper one is the same part turned over, half a finger step round.

## How the parts go together

**Going together.** Into the cup go one plate with its fingers up, the coil, and the second plate with its fingers down between the others. The rotor goes in the middle and the lid closes it. The pinion comes out through the lid.

**Its speed.** Each swing of the current carries the rotor two poles on. Turns a minute are 120 times the swings a second, divided by the number of poles: 24 poles give 300 at 60 per second and 250 at 50 per second. A clock made for one mains runs wrong on the other, and that is the reason.

**Starting.** A motor like this can start either way round. Later ones have a small click that turns it back; the first ones waited for a hand on the knob, which also told the owner that the power had failed.

**What it is not.** A model of the parts. Do not connect a printed or home-wound one to the mains.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `poles` | 24 | 8–60 | Poles: half of them on each plate |
| `rotor_dia` | 40 | 16–120 mm | Rotor: its diameter |
| `gap` | 0.8 | 0.3–2 mm | Gap: between the magnet and the fingers |
| `finger` | 1.6 | 0.8–5 mm | Iron: thickness of plates and fingers |
| `height` | 16 | 8–60 mm | Height: between the two plates |
| `winding` | 9 | 4–40 mm | Winding: from inside to outside |
| `wall` | 2 | 1–6 mm | Wall: of cup and lid |
| `shaft_dia` | 3 | 1.5–10 mm | Shaft: its diameter |
| `leaves` | 8 | 6–14 | Pinion leaves: they drive the first wheel of the train |
| `module` | 1 | 0.5–3 mm | Module: size of the pinion's leaves |
| `play` | 0.2 | 0.1–0.5 mm | Play: where one part goes into another |

## Reproduction

```sh
y4d-spec check ./synchronous-clock-motor --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_drives`, `clock_teeth`, `clock_wheels`).

## En español

El motor del reloj que se conecta a la pared y no lleva la hora por sí mismo. La red eléctrica oscila 50 o 60 veces por segundo; una bobina en forma de aro lo convierte en dos hileras de dedos de hierro que cambian de polo juntas, y un imán con el mismo número de polos camina de un dedo al siguiente. No puede ir más rápido ni más lento que la red, así que la hora la lleva la central eléctrica.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `claw_plate` | Dos van de frente, con los dedos entre sí |
| `coil_bobbin` | Un aro de alambre entre las dos placas |
| `pole_rotor` | Un imán de muchos polos, su eje y su piñón |
| `motor_cup` | Lleva el magnetismo de regreso por fuera, y sostiene un extremo del eje |
| `motor_lid` | Sostiene el otro extremo del eje |
| `start_knob` | A los primeros había que darles una vuelta con la mano |

El marco: milímetros, todas las piezas en el eje y a la altura a la que trabajan: z = 0 es la cara de abajo de la placa inferior. La placa está dibujada como la inferior; la superior es la misma pieza volteada y girada medio paso de dedos.

### Cómo van juntas las piezas

**Cómo van juntas.** En la copa entran una placa con los dedos hacia arriba, la bobina, y la segunda placa con los dedos hacia abajo entre los otros. El rotor va en el centro y la tapa lo cierra. El piñón sale por la tapa.

**Su velocidad.** Cada oscilación de la corriente lleva al rotor dos polos adelante. Las vueltas por minuto son 120 veces las oscilaciones por segundo, entre el número de polos: 24 polos dan 300 con 60 por segundo y 250 con 50 por segundo. Un reloj hecho para una red camina mal en la otra, y ésa es la razón.

**El arranque.** Un motor así puede arrancar hacia cualquiera de los dos lados. Los más nuevos tienen un trinquete chico que lo regresa; los primeros esperaban una mano en la perilla, que de paso avisaba que se había ido la luz.

**Lo que no es.** Un modelo de las piezas. No conectes a la red uno impreso o embobinado en casa.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `poles` | 24 | 8–60 | Polos: la mitad en cada placa |
| `rotor_dia` | 40 | 16–120 mm | Rotor: su diámetro |
| `gap` | 0.8 | 0.3–2 mm | Entrehierro: entre el imán y los dedos |
| `finger` | 1.6 | 0.8–5 mm | Hierro: espesor de placas y dedos |
| `height` | 16 | 8–60 mm | Altura: entre las dos placas |
| `winding` | 9 | 4–40 mm | Bobinado: de adentro hacia afuera |
| `wall` | 2 | 1–6 mm | Pared: de la copa y la tapa |
| `shaft_dia` | 3 | 1.5–10 mm | Eje: su diámetro |
| `leaves` | 8 | 6–14 | Hojas del piñón: mueven la primera rueda del rodaje |
| `module` | 1 | 0.5–3 mm | Módulo: tamaño de las hojas del piñón |
| `play` | 0.2 | 0.1–0.5 mm | Juego: donde una pieza entra en otra |
