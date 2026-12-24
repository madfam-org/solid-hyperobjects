# Cylinder Escapement

The escapement that made the thin pocket watch possible: the balance turns on a hollow cylinder with one side cut away, and the wheel's teeth, small wedges raised on stalks, pass through it one at a time. A tooth rests on the outside of the cylinder, pushes one lip aside as it goes in, rests on the inside, and pushes the other lip as it leaves. The cylinder is computed from the wheel, so that a tooth just fits inside it and it just fits between two teeth.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `wheel` | The wheel, with its wedge teeth raised on stalks |
| `cylinder` | The hollow staff of the balance, cut away where the teeth pass |

The frame: millimetres, +z toward the viewer: the wheel's origin is on its axis on the lower face, with its teeth above; the cylinder's is on its own axis at that same level, its opening toward -y. The wheel turns clockwise seen from +z.

## How the parts go together

With the wheel at the origin, the cylinder stands on +y at `outer_dia / 2 + rise / 2`, where `rise` is how much higher the back of a tooth is than its front: `rise = 2 * r * sin(lift / 2)` and `r` is the middle of the cylinder's wall.

One pitch must hold a tooth inside the cylinder and the whole cylinder between two teeth, both measured on the slant. That fixes the cylinder's size, and `family.py` solves for it.

Each swing of the balance passes half a tooth. The tooth goes in under one lip and pushes it; the point lands on the inner wall and rests; the balance comes back; the tooth goes out under the other lip and pushes it; the next tooth lands on the outer wall. While a tooth rests it rubs on the cylinder, which is why this escapement gave way to the lever.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `teeth` | 15 | 12–18 | Teeth: fifteen is the usual number |
| `outer_dia` | 90 | 60–180 mm | Diameter: across the low, leading ends of the teeth |
| `tooth_depth` | 2.6 | 1.5–6 mm | Tooth depth: of the wedge, toward the axis |
| `rim_width` | 4 | 2–10 mm | Rim width: of the wheel under the teeth |
| `lift` | 26 | 16–36° | Lift: turn a tooth gives the cylinder at each lip |
| `shell` | 196 | 188–204° | Shell: arc of the cylinder left where the teeth pass |
| `play` | 0.3 | 0.2–0.8 mm | Drop: free run of a tooth between one rest and the other |
| `wall` | 1.4 | 0.8–3 mm | Wall: of the cylinder |
| `tooth_level` | 4 | 2–10 mm | Tooth thickness: height of the wedges along the axis |
| `stalk` | 6 | 3–16 mm | Stalk height: from the wheel up to the teeth |
| `pivot_dia` | 2 | 0.8–4 mm | Pivots: at both ends of the cylinder |
| `hub_dia` | 12 | 5–30 mm | Hub diameter: of the wheel |
| `bore` | 3 | 1–10 mm | Bore: hole for the wheel's arbor |
| `thickness` | 3 | 1.5–8 mm | Thickness: of the wheel |

## Reproduction

```sh
y4d-spec check ./cylinder-escapement --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

El escape que hizo posible el reloj de bolsillo delgado: el volante gira sobre un cilindro hueco con un lado abierto, y los dientes de la rueda, pequeñas cuñas levantadas sobre patas, pasan por él uno a uno. Un diente descansa en el exterior del cilindro, aparta un labio al entrar, descansa en el interior y empuja el otro labio al salir. El cilindro se calcula a partir de la rueda, para que un diente quepa justo dentro de él y él quepa justo entre dos dientes.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `wheel` | La rueda, con sus dientes de cuña levantados sobre patas |
| `cylinder` | El eje hueco del volante, abierto donde pasan los dientes |

El marco: milímetros, +z hacia quien mira: el origen de la rueda está en su eje, en la cara inferior, con los dientes arriba; el del cilindro, en su propio eje, a ese mismo nivel, con la abertura hacia -y. La rueda gira en el sentido del reloj vista desde +z.

### Cómo van juntas las piezas

Con la rueda en el origen, el cilindro está sobre +y a `outer_dia / 2 + rise / 2`, donde `rise` es cuánto más alta es la parte trasera de un diente que la delantera: `rise = 2 * r * sin(lift / 2)`, y `r` es el centro de la pared del cilindro.

En un paso deben caber un diente dentro del cilindro y el cilindro completo entre dos dientes, ambos medidos en diagonal. Eso fija el tamaño del cilindro, y `family.py` lo resuelve.

Cada oscilación del volante deja pasar medio diente. El diente entra bajo un labio y lo empuja; la punta cae en la pared interior y descansa; el volante regresa; el diente sale bajo el otro labio y lo empuja; el diente siguiente cae en la pared exterior. Mientras un diente descansa, roza el cilindro, y por eso este escape cedió su lugar al de áncora.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `teeth` | 15 | 12–18 | Dientes: quince es el número usual |
| `outer_dia` | 90 | 60–180 mm | Diámetro: entre las puntas bajas, las delanteras, de los dientes |
| `tooth_depth` | 2.6 | 1.5–6 mm | Grueso del diente: de la cuña, hacia el eje |
| `rim_width` | 4 | 2–10 mm | Ancho del aro: de la rueda debajo de los dientes |
| `lift` | 26 | 16–36° | Levante: giro que un diente da al cilindro en cada labio |
| `shell` | 196 | 188–204° | Casco: arco del cilindro que queda donde pasan los dientes |
| `play` | 0.3 | 0.2–0.8 mm | Caída: recorrido libre de un diente entre un reposo y el otro |
| `wall` | 1.4 | 0.8–3 mm | Pared: del cilindro |
| `tooth_level` | 4 | 2–10 mm | Espesor de los dientes: altura de las cuñas a lo largo del eje |
| `stalk` | 6 | 3–16 mm | Altura de las patas: de la rueda a los dientes |
| `pivot_dia` | 2 | 0.8–4 mm | Pivotes: en los dos extremos del cilindro |
| `hub_dia` | 12 | 5–30 mm | Diámetro del cubo: de la rueda |
| `bore` | 3 | 1–10 mm | Barreno: orificio para el eje de la rueda |
| `thickness` | 3 | 1.5–8 mm | Espesor: de la rueda |
