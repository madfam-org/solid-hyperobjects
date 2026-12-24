# Keyless Works

What the crown of a watch does. Pushed in, it winds: a pinion on the stem turns the crown wheel over the barrel. Pulled out, a lever and a yoke slide a second pinion along the square of the stem, away from the winding teeth and into a small wheel that turns the hands, and a third lever may stop the balance so that the seconds can be set too. Before it, every watch needed a separate key.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `crown` | The button outside the case |
| `stem` | Square where the sliding pinion rides, with a groove for the setting lever |
| `winding_pinion` | Turns the crown wheel; slanted teeth on its inner face |
| `sliding_pinion` | Turns with the stem and slides along it |
| `crown_wheel` | Passes the winding on to the barrel |
| `setting_wheel` | Passes the setting on to the hands |
| `setting_lever` | Its pin follows the stem's groove |
| `yoke` | Slides the pinion when the lever pushes it |
| `lever_spring` | Two notches: the clicks of the crown |
| `hack_lever` | The yoke swings it against the rim of the balance |

The frame: millimetres, +z toward the viewer (the back of the watch), every part where it works with the crown pushed in: the stem's axis along x, the crown on +x, the inner face of the winding pinion at x = 0. The levers lie under the stem, toward -z.

## How the parts go together

All ten parts share one frame, so they go together as they come.

**Winding.** The stem turns the sliding pinion by its square. The slanted teeth between the two pinions pass the turn on to the winding pinion, which is loose on the stem, and that turns the crown wheel over the barrel. Turned backward the slants ride over each other and click; nothing is unwound.

**Setting.** Pull the crown by `pull`. The groove takes the setting lever's pin with it, the lever turns on its screw, and its nose pushes the yoke. The yoke slides the pinion by `slide` along the square, out of the slanted teeth and into the setting wheel. The nose is computed so that it gives exactly that slide.

**The clicks.** The setting lever's second pin jumps from one notch of the spring to the other.

**Stopping the seconds.** The yoke's back edge pushes the stop lever, whose thin tip swings to the balance rim. Put its screw where your balance needs it.

The yoke needs a spring of its own to bring the pinion back: a strip pressing on its left side.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `stem_dia` | 7 | 4–18 mm | Stem: under the winding pinion |
| `crown_dia` | 34 | 16–80 mm | Crown: diameter |
| `stem_reach` | 44 | 24–120 mm | To the crown: from the winding pinion |
| `pull` | 5 | 2–12 mm | Pull: how far the crown comes out |
| `slide` | 5 | 3–12 mm | Slide: how far the sliding pinion moves |
| `module` | 1.4 | 0.8–3 mm | Module: pitch diameter over teeth |
| `winding_teeth` | 16 | 12–24 | Winding pinion: teeth that turn the crown wheel |
| `crown_wheel_teeth` | 32 | 20–60 | Crown wheel: teeth |
| `sliding_teeth` | 11 | 8–16 | Sliding pinion: teeth on its inner end |
| `setting_wheel_teeth` | 18 | 12–40 | Setting wheel: teeth |
| `lever_arm` | 16 | 8–40 mm | Setting lever: from its screw up to its pin |
| `yoke_arm` | 46 | 24–110 mm | Yoke: from its screw up to its fork |
| `lever_width` | 6 | 3–14 mm | Width: of the levers |
| `plate` | 2.5 | 1–6 mm | Thickness: of the levers and wheels |
| `screw_dia` | 3 | 1.5–8 mm | Screws: the levers turn on them |
| `play` | 0.3 | 0.1–0.8 mm | Clearance: between moving parts |

## Reproduction

```sh
y4d-spec check ./keyless-works --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`, `clock_drives`).

## En español

Lo que hace la corona de un reloj de pulso. Metida, da cuerda: un piñón en la tija gira la rueda de corona, sobre el barrilete. Jalada, una palanca y una báscula deslizan otro piñón sobre el cuadrado de la tija, lejos de los dientes de cuerda y hacia una rueda pequeña que mueve las manecillas, y una tercera palanca puede parar el volante para poner también los segundos. Antes, cada reloj necesitaba una llave aparte.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `crown` | El botón fuera de la caja |
| `stem` | Cuadrada donde corre el piñón corredizo, con una garganta para el tirete |
| `winding_pinion` | Gira la rueda de corona; dientes inclinados en su cara interior |
| `sliding_pinion` | Gira con la tija y se desliza sobre ella |
| `crown_wheel` | Pasa la cuerda al barrilete |
| `setting_wheel` | Pasa la puesta en hora a las manecillas |
| `setting_lever` | Su clavija sigue la garganta de la tija |
| `yoke` | Desliza el piñón cuando el tirete la empuja |
| `lever_spring` | Dos muescas: los clics de la corona |
| `hack_lever` | La báscula la mueve contra el aro del volante |

El marco: milímetros, +z hacia quien mira (el fondo del reloj), cada pieza donde trabaja con la corona metida: el eje de la tija a lo largo de x, la corona en +x, la cara interior del piñón de cuerda en x = 0. Las palancas están debajo de la tija, hacia -z.

### Cómo van juntas las piezas

Las diez piezas comparten un marco, así que van juntas tal como salen.

**Dar cuerda.** La tija gira el piñón corredizo por su cuadrado. Los dientes inclinados entre los dos piñones pasan el giro al piñón de cuerda, que va suelto en la tija, y éste gira la rueda de corona sobre el barrilete. Hacia atrás, las rampas se montan una en otra y suenan; no se suelta nada de cuerda.

**Poner en hora.** Jala la corona `pull`. La garganta se lleva la clavija del tirete, el tirete gira en su tornillo y su nariz empuja la báscula. La báscula desliza el piñón `slide` sobre el cuadrado, fuera de los dientes inclinados y hacia la rueda de puesta en hora. La nariz está calculada para dar exactamente ese recorrido.

**Los clics.** La segunda clavija del tirete salta de una muesca del muelle a la otra.

**Parar los segundos.** El borde de atrás de la báscula empuja la palanca de parada, cuya punta delgada llega al aro del volante. Pon su tornillo donde lo necesite tu volante.

La báscula necesita su propio resorte para regresar el piñón: una tira que la apriete por la izquierda.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `stem_dia` | 7 | 4–18 mm | Tija: debajo del piñón de cuerda |
| `crown_dia` | 34 | 16–80 mm | Corona: diámetro |
| `stem_reach` | 44 | 24–120 mm | A la corona: desde el piñón de cuerda |
| `pull` | 5 | 2–12 mm | Jalón: cuánto sale la corona |
| `slide` | 5 | 3–12 mm | Recorrido: cuánto se mueve el piñón corredizo |
| `module` | 1.4 | 0.8–3 mm | Módulo: diámetro primitivo entre dientes |
| `winding_teeth` | 16 | 12–24 | Piñón de cuerda: dientes que giran la rueda de corona |
| `crown_wheel_teeth` | 32 | 20–60 | Rueda de corona: dientes |
| `sliding_teeth` | 11 | 8–16 | Piñón corredizo: dientes en su extremo interior |
| `setting_wheel_teeth` | 18 | 12–40 | Rueda de puesta en hora: dientes |
| `lever_arm` | 16 | 8–40 mm | Tirete: de su tornillo a su clavija |
| `yoke_arm` | 46 | 24–110 mm | Báscula: de su tornillo a su horquilla |
| `lever_width` | 6 | 3–14 mm | Ancho: de las palancas |
| `plate` | 2.5 | 1–6 mm | Espesor: de las palancas y las ruedas |
| `screw_dia` | 3 | 1.5–8 mm | Tornillos: en ellos giran las palancas |
| `play` | 0.3 | 0.1–0.8 mm | Holgura: entre piezas que se mueven |
