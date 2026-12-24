# Retrograde Hand

A hand that sweeps along an arc, reaches the last mark, and flies back to the first. A snail turns once while the hand crosses its scale. A lever rides on the snail's edge, and its toothed arc turns the hand's pinion. At the end of the edge the lever falls and the hand goes home.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `retro_snail` | Its edge rises for the whole turn, then drops |
| `retro_lever` | A round finger below, a toothed arc above |
| `retro_pinion` | Carries the hand |
| `retro_spring` | Presses the finger on the snail |
| `retro_scale` | An arc of marks round the hand's axis |

The frame: millimetres, +z toward the viewer, every part where it works, with the hand at the first mark: the snail's axis at the origin, the lever's pivot to the left of it, the hand's axis straight above that pivot. All the moving parts lie on z = 0.

## How the parts go together

The five parts share one frame, so they go together as they come. The snail turns clockwise, once for each crossing of the hand.

**The edge is computed, not drawn.** For every place of the hand the part asks where the finger's middle has to stand, and the edge follows from that. So the hand moves by equal steps for equal parts of the turn.

**The last moment.** A round finger cannot reach into the corner of the drop. The hand is right until it is almost at the last mark, falls back a little early, and waits at the first mark for its time to come. With a thinner finger the wait is shorter.

**The spring** pulls the hand home and presses the finger on the edge. It must be soft: the snail lifts it for the whole turn.

The pinion's collar takes a hand from the hands family. Snail, rack and pinion can turn a scale of minutes, of hours, of days of the week or of the month: only the wheel that turns the snail changes.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `span` | 120 | 60–180° | Arc of the hand: from the first mark to the last |
| `divisions` | 30 | 5–62 | Divisions: of the scale: 60 minutes, 30 days, 6 week days |
| `long_every` | 5 | 1–15 | Long mark every: divisions between two long marks |
| `scale_dia` | 130 | 40–300 mm | Scale: diameter of the arc of marks |
| `relief` | 0.8 | 0.3–2 mm | Relief: of the marks |
| `module` | 1.5 | 0.5–4 mm | Module: size of the teeth |
| `pinion_teeth` | 12 | 8–20 | Pinion: teeth |
| `rack_teeth` | 72 | 40–160 | Rack circle: teeth it would have if it went all the way round |
| `arm` | 40 | 15–120 mm | Lever arm: from its pivot to its finger |
| `low_dia` | 26 | 8–90 mm | Snail at its lowest: diameter where the hand is at the first mark |
| `nose` | 3 | 1–10 mm | Finger: diameter of the round finger |
| `thickness` | 2.5 | 1–6 mm | Thickness: of every flat part |
| `bore` | 5 | 1.5–14 mm | Bores: of snail, lever and pinion |
| `blade` | 1.2 | 0.6–3 mm | Blade: thickness of the spring |
| `screw_dia` | 3 | 1.5–6 mm | Screws: of spring and scale |

## Reproduction

```sh
y4d-spec check ./retrograde-display --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`, `clock_cams`, `clock_marks`).

## En español

Una manecilla que recorre un arco, llega a la última marca y vuelve de golpe a la primera. Un caracol da una vuelta mientras la manecilla cruza su escala. Una palanca se apoya en el borde del caracol y su arco dentado gira el piñón de la manecilla. Donde el borde termina, la palanca cae y la manecilla vuelve a su lugar.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `retro_snail` | Su borde sube toda la vuelta y luego cae |
| `retro_lever` | Un dedo redondo abajo, un arco dentado arriba |
| `retro_pinion` | Lleva la manecilla |
| `retro_spring` | Aprieta el dedo contra el caracol |
| `retro_scale` | Un arco de marcas alrededor del eje de la manecilla |

El marco: milímetros, +z hacia quien mira, cada pieza donde trabaja, con la manecilla en la primera marca: el eje del caracol en el origen, el pivote de la palanca a su izquierda, el eje de la manecilla derecho arriba de ese pivote. Las piezas que se mueven descansan en z = 0.

### Cómo van juntas las piezas

Las cinco piezas comparten un marco, así que van juntas tal como salen. El caracol gira en el sentido de las manecillas, una vuelta por cada recorrido de la manecilla.

**El borde se calcula, no se dibuja.** Para cada lugar de la manecilla la pieza pregunta dónde tiene que estar el centro del dedo, y de ahí sale el borde. Así la manecilla avanza pasos iguales en partes iguales de la vuelta.

**El último momento.** Un dedo redondo no alcanza a entrar en la esquina de la caída. La manecilla va bien hasta casi la última marca, se regresa un poco antes de tiempo y espera en la primera marca a que llegue su hora. Con un dedo más delgado la espera es más corta.

**El resorte** regresa la manecilla y aprieta el dedo contra el borde. Debe ser suave: el caracol lo levanta durante toda la vuelta.

El collar del piñón recibe una manecilla de la familia de manecillas. Con caracol, cremallera y piñón se mueve una escala de minutos, de horas, de días de la semana o del mes: sólo cambia la rueda que gira el caracol.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `span` | 120 | 60–180° | Arco de la manecilla: de la primera marca a la última |
| `divisions` | 30 | 5–62 | Divisiones: de la escala: 60 minutos, 30 días, 6 días de la semana |
| `long_every` | 5 | 1–15 | Marca larga cada: divisiones entre dos marcas largas |
| `scale_dia` | 130 | 40–300 mm | Escala: diámetro del arco de marcas |
| `relief` | 0.8 | 0.3–2 mm | Relieve: de las marcas |
| `module` | 1.5 | 0.5–4 mm | Módulo: tamaño de los dientes |
| `pinion_teeth` | 12 | 8–20 | Piñón: dientes |
| `rack_teeth` | 72 | 40–160 | Círculo de la cremallera: dientes que tendría si diera toda la vuelta |
| `arm` | 40 | 15–120 mm | Brazo de la palanca: de su pivote a su dedo |
| `low_dia` | 26 | 8–90 mm | Caracol en lo más bajo: diámetro donde la manecilla está en la primera marca |
| `nose` | 3 | 1–10 mm | Dedo: diámetro del dedo redondo |
| `thickness` | 2.5 | 1–6 mm | Espesor: de cada pieza plana |
| `bore` | 5 | 1.5–14 mm | Orificios: del caracol, la palanca y el piñón |
| `blade` | 1.2 | 0.6–3 mm | Hoja: grueso del resorte |
| `screw_dia` | 3 | 1.5–6 mm | Tornillos: del resorte y de la escala |
