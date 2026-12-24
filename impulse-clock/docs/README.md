# Master and Slave Clock Parts

How one good clock moves all the others in a school or a station. Once or twice a minute the master closes a contact, and in every slave clock a magnet pulls an armature back; when the current stops, a spring pushes the pawl forward and the minute wheel goes one tooth. The slave has no pendulum and no balance: it only counts.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `minute_wheel` | Saw teeth, one for each impulse |
| `armature_lever` | One arm goes to the magnet, the other carries the pawl |
| `driving_pawl` | It falls behind the next tooth, and then pushes it |
| `holding_pawl` | It keeps the wheel from going back |
| `coil_yoke` | Two coils on an iron foot |
| `contact_cam` | It turns with the seconds arbor of the master clock |
| `contact_blades` | The cam lifts the lower blade until it touches the upper one |

The frame: millimetres, +z toward the viewer, every part where it works, at rest between two impulses: the minute wheel at the origin, the lever to its left, the magnet below the lever's outer arm. The cam and the contact belong to the master clock and stand together to the right.

## How the parts go together

**How it goes.** Current: the magnet pulls the armature down, the pawl slides back over one tooth and falls behind the next. Current off: the spring on the lever pushes the pawl forward and the wheel goes one tooth. The spring does the work, not the magnet, so a weaker current makes no difference to the step.

**The spring** goes from a hole in the frame to the lever's arm: any light one that lifts the armature. A screw under the pawl arm sets where it stops.

**The holding pawl** falls just after the driving one has finished. Without it the wheel would come back with the pawl.

**In the master.** The cam goes on the seconds arbor. Its nose lifts the lower blade, and lets it drop as soon as it has passed, so the current is short. All the slave clocks are wired one after another, so the same current goes through every one of them and they all step together.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `teeth` | 60 | 60–120 | Teeth: 60 for an impulse each minute, 120 for one each half minute |
| `wheel_dia` | 80 | 40–220 mm | Wheel: over its points |
| `bore` | 5 | 2–16 mm | Bore: of the wheel and the cam |
| `thickness` | 3 | 1.2–8 mm | Thickness: of wheel, pawls and lever |
| `pin_dia` | 3 | 1.5–8 mm | Pivots: of the lever and the pawls |
| `pawl_arm` | 34 | 14–100 mm | Pawl arm: from the lever's axis up to the pawl's pin |
| `magnet_arm` | 44 | 24–140 mm | Magnet arm: from the lever's axis to the middle of the magnet |
| `play` | 0.25 | 0.1–0.6 mm | Play: round the pivots |
| `core_dia` | 8 | 3–24 mm | Cores: of iron, inside the coils |
| `coil_high` | 24 | 10–80 mm | Coils: their height |
| `noses` | 1 | 1–2 | Noses on the cam: one impulse for each, every minute |

## Reproduction

```sh
y4d-spec check ./impulse-clock --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`).

## En español

Cómo un solo reloj bueno mueve a todos los demás en una escuela o una estación. Una o dos veces por minuto el maestro cierra un contacto, y en cada repetidor un imán jala una armadura hacia atrás; cuando se corta la corriente, un resorte empuja el trinquete hacia adelante y la rueda de los minutos avanza un diente. El repetidor no tiene péndulo ni volante: sólo cuenta.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `minute_wheel` | Dientes de sierra, uno por cada impulso |
| `armature_lever` | Un brazo va al imán, el otro lleva el trinquete |
| `driving_pawl` | Cae detrás del siguiente diente, y luego lo empuja |
| `holding_pawl` | No deja que la rueda regrese |
| `coil_yoke` | Dos bobinas sobre un pie de hierro |
| `contact_cam` | Gira con el eje de los segundos del reloj maestro |
| `contact_blades` | La leva levanta la hoja de abajo hasta que toca la de arriba |

El marco: milímetros, +z hacia quien mira, cada pieza donde trabaja, en reposo entre dos impulsos: la rueda de minutos en el origen, la palanca a su izquierda, el imán debajo del brazo exterior de la palanca. La leva y el contacto son del reloj maestro y están juntos a la derecha.

### Cómo van juntas las piezas

**Cómo camina.** Con corriente: el imán jala la armadura hacia abajo, el trinquete se desliza hacia atrás sobre un diente y cae detrás del siguiente. Sin corriente: el resorte de la palanca empuja el trinquete hacia adelante y la rueda avanza un diente. El trabajo lo hace el resorte, no el imán, así que una corriente más débil no cambia el paso.

**El resorte** va de un orificio en el marco al brazo de la palanca: cualquiera ligero que levante la armadura. Un tornillo debajo del brazo del trinquete fija dónde se detiene.

**El trinquete de retención** cae justo después de que el de avance terminó. Sin él, la rueda regresaría con el trinquete.

**En el maestro.** La leva va en el eje de los segundos. Su nariz levanta la hoja de abajo y la suelta en cuanto pasó, así que la corriente es corta. Todos los repetidores van conectados uno tras otro, de modo que la misma corriente pasa por todos y dan el paso juntos.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `teeth` | 60 | 60–120 | Dientes: 60 para un impulso por minuto, 120 para uno cada medio minuto |
| `wheel_dia` | 80 | 40–220 mm | Rueda: sobre sus puntas |
| `bore` | 5 | 2–16 mm | Orificio: de la rueda y la leva |
| `thickness` | 3 | 1.2–8 mm | Espesor: de la rueda, los trinquetes y la palanca |
| `pin_dia` | 3 | 1.5–8 mm | Pivotes: de la palanca y los trinquetes |
| `pawl_arm` | 34 | 14–100 mm | Brazo del trinquete: del eje de la palanca hasta el perno del trinquete |
| `magnet_arm` | 44 | 24–140 mm | Brazo del imán: del eje de la palanca al centro del imán |
| `play` | 0.25 | 0.1–0.6 mm | Juego: alrededor de los pivotes |
| `core_dia` | 8 | 3–24 mm | Núcleos: de hierro, dentro de las bobinas |
| `coil_high` | 24 | 10–80 mm | Bobinas: su altura |
| `noses` | 1 | 1–2 | Narices en la leva: un impulso por cada una, en cada minuto |
