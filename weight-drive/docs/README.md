# Weight Drive

The oldest and steadiest power a clock can have: a weight on a cord, wound on a drum, that pulls just as hard on the last day as on the first. The family holds the grooved drum that takes the cord, the weight with its hook, and the pulley and its stirrup, which let the weight fall half as far for the same running time.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `drum` | Grooved for the cord, with a flange at each end and a hole for the knot |
| `weight` | A cased weight with an eye on top |
| `pulley` | The wheel the cord runs under |
| `stirrup` | The fork that holds the pulley, with the hook for the weight |

The frame: millimetres. The drum and the pulley stand on their axis, lower face at z = 0. The stirrup shares the pulley's frame, its hook toward -y. The weight hangs below the origin, which is the middle of its eye.

## How the parts go together

The cord starts at the hole in the drum's lower flange, fills the groove, goes down to the pulley, under it, and back up to a fixed point. The weight's eye hangs on the stirrup's hook.

A drum of `turns` turns lets out `3.1416 * drum_dia * turns` of cord; through the pulley the weight falls half of that. With ten turns of a 40 mm drum the weight falls about 63 cm, and if the great wheel turns once in twelve hours that is five days.

The drum turns on the great wheel's arbor with a `ratchet-pawl` between them, so that it can be wound back without the train.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `cord_dia` | 2.5 | 1–8 mm | Cord: its thickness |
| `turns` | 10 | 3–18 | Turns on the drum: one turn of the great wheel each |
| `drum_dia` | 40 | 15–120 mm | Drum diameter: at the middle of the cord |
| `arbor_dia` | 8 | 2–25 mm | Arbor: hole through the drum |
| `flange` | 2.5 | 1–10 mm | Flanges: thickness of each |
| `weight_dia` | 45 | 20–120 mm | Weight diameter: of its case |
| `weight_height` | 110 | 30–300 mm | Weight height: of its case, without the eye |
| `pulley_dia` | 40 | 16–100 mm | Pulley diameter: at the bottom of its groove |
| `pin_dia` | 4 | 2–12 mm | Pulley pin: it turns on this |
| `strap` | 2.5 | 1.5–8 mm | Strap: thickness of the stirrup and of the hook |
| `play` | 0.3 | 0.2–1 mm | Play: between moving parts |

## Reproduction

```sh
y4d-spec check ./weight-drive --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`).

## En español

La fuerza más antigua y más constante que puede tener un reloj: una pesa colgada de una cuerda, enrollada en un tambor, que jala igual el último día que el primero. La familia tiene el tambor con surco que recibe la cuerda, la pesa con su gancho, y la polea con su estribo, que dejan que la pesa baje la mitad para el mismo tiempo de marcha.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `drum` | Con surco para la cuerda, una brida en cada extremo y un orificio para el nudo |
| `weight` | Una pesa con camisa y un ojo arriba |
| `pulley` | La rueda por la que pasa la cuerda |
| `stirrup` | La horquilla que sostiene la polea, con el gancho para la pesa |

El marco: milímetros. El tambor y la polea están sobre su eje, con la cara inferior en z = 0. El estribo comparte el marco de la polea, con el gancho hacia -y. La pesa cuelga debajo del origen, que es el centro de su ojo.

### Cómo van juntas las piezas

La cuerda empieza en el orificio de la brida inferior del tambor, llena el surco, baja a la polea, pasa por debajo y vuelve a subir a un punto fijo. El ojo de la pesa cuelga del gancho del estribo.

Un tambor de `turns` vueltas suelta `3.1416 * drum_dia * turns` de cuerda; con la polea, la pesa baja la mitad de eso. Con diez vueltas de un tambor de 40 mm la pesa baja unos 63 cm, y si la rueda mayor da una vuelta cada doce horas, son cinco días.

El tambor gira sobre el eje de la rueda mayor con un `ratchet-pawl` entre los dos, para poder regresarlo sin mover el rodaje.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `cord_dia` | 2.5 | 1–8 mm | Cuerda: su grueso |
| `turns` | 10 | 3–18 | Vueltas en el tambor: una por cada vuelta de la rueda mayor |
| `drum_dia` | 40 | 15–120 mm | Diámetro del tambor: al centro de la cuerda |
| `arbor_dia` | 8 | 2–25 mm | Eje: orificio a través del tambor |
| `flange` | 2.5 | 1–10 mm | Bridas: espesor de cada una |
| `weight_dia` | 45 | 20–120 mm | Diámetro de la pesa: de su camisa |
| `weight_height` | 110 | 30–300 mm | Altura de la pesa: de su camisa, sin el ojo |
| `pulley_dia` | 40 | 16–100 mm | Diámetro de la polea: en el fondo de su surco |
| `pin_dia` | 4 | 2–12 mm | Pasador de la polea: gira sobre él |
| `strap` | 2.5 | 1.5–8 mm | Fleje: espesor del estribo y del gancho |
| `play` | 0.3 | 0.2–1 mm | Juego: entre piezas que se mueven |
