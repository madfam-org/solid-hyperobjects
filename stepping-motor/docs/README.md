# Stepping Motor

The motor of nearly every quartz watch and wall clock: a small round magnet in a split iron plate, and a coil. A pulse in the coil turns the magnet half a turn, the next pulse the other way turns it the other half. Turned from outside instead, the same parts are the generator that charges a watch from the wearer's arm, or the brake that keeps an electronic spring movement to time.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `stator` | Soft iron, cut nearly in two at the necks so that the field must cross the magnet |
| `core` | The iron bar inside the coil; it closes the ring |
| `coil` | Thousands of turns of thin wire, drawn as one body |
| `rotor` | The arbor, with the pinion that drives the train |
| `magnet` | Magnetised across; the groove marks the line between its poles |

The frame: millimetres, +z toward the viewer, every part where it works: the rotor's axis at the origin, the stator on z = 0, the coil's axis along x at y = `coil_offset`.

## How the parts go together

All five parts share one frame, so they go together as they come. Two screws clamp the ends of the core on the ends of the stator; with that the iron makes a ring, open only where the magnet stands.

With no current the magnet does not rest straight across. The two notches in the hole turn its resting place about forty-five degrees from the line of the field. So a pulse always finds it off to the same side, and it starts in the right direction. It swings half a turn and stays there. The next pulse has to be the other way round.

A crystal from `tuning-fork` beats 32,768 times a second. A chip halves that fifteen times and gives one pulse a second. One pulse is half a turn, so with eight leaves driving sixty teeth the first wheel turns 24 degrees.

As a **generator** or as a **brake** the same parts work backward: the train turns the magnet and the coil gives current.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `magnet_dia` | 14 | 6–40 mm | Magnet: diameter |
| `magnet_height` | 8 | 3–24 mm | Magnet height: along the arbor |
| `gap` | 1.5 | 0.5–5 mm | Air gap: between magnet and stator |
| `pivot_dia` | 1.4 | 0.6–4 mm | Pivots: ends of the arbor |
| `module` | 1 | 0.5–2.5 mm | Module: of the pinion: pitch diameter over leaves |
| `pinion_leaves` | 8 | 6–12 | Pinion leaves: eight against sixty teeth is a common first step |
| `wheel_teeth` | 60 | 24–120 | Teeth of its wheel: of the wheel the pinion drives |
| `stator_length` | 90 | 40–220 mm | Length: between the two screws |
| `coil_offset` | 28 | 12–80 mm | To the coil: from the rotor's axis to the coil's |
| `arm_width` | 12 | 5–30 mm | Arm width: of the stator and the ends of the core |
| `neck` | 1.2 | 0.6–3 mm | Necks: thin enough to fill with field at once |
| `notch` | 2 | 0.8–5 mm | Notches: they set where the magnet rests with no pulse |
| `thickness` | 4 | 1.5–10 mm | Plate thickness: stator and core |
| `screw_dia` | 5 | 2–12 mm | Screw holes: they clamp core and stator together |
| `coil_dia` | 22 | 8–60 mm | Coil diameter: over the wire |
| `coil_length` | 56 | 20–180 mm | Coil length: with its end discs |

## Reproduction

```sh
y4d-spec check ./stepping-motor --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

El motor de casi todos los relojes de cuarzo, de pulso y de pared: un imán redondo y pequeño en una placa de hierro partida, y una bobina. Un pulso en la bobina gira el imán media vuelta; el siguiente, en sentido contrario, lo gira la otra media. Movidas desde afuera, las mismas piezas son el generador que carga un reloj con el brazo de quien lo lleva, o el freno que mantiene a tiempo un movimiento de muelle electrónico.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `stator` | Hierro dulce, casi partido en los cuellos para que el campo cruce el imán |
| `core` | La barra de hierro dentro de la bobina; cierra el anillo |
| `coil` | Miles de vueltas de alambre delgado, dibujadas como un solo cuerpo |
| `rotor` | El eje, con el piñón que mueve el rodaje |
| `magnet` | Magnetizado de lado a lado; la ranura marca la línea entre sus polos |

El marco: milímetros, +z hacia quien mira, cada pieza donde trabaja: el eje del rotor en el origen, el estator en z = 0, el eje de la bobina a lo largo de x en y = `coil_offset`.

### Cómo van juntas las piezas

Las cinco piezas comparten un marco, así que van juntas tal como salen. Dos tornillos aprietan los extremos del núcleo sobre los del estator; con eso el hierro forma un anillo, abierto sólo donde está el imán.

Sin corriente, el imán no descansa atravesado. Las dos muescas del hueco giran su lugar de descanso unos cuarenta y cinco grados respecto a la línea del campo. Así, un pulso siempre lo encuentra cargado al mismo lado y arranca en el sentido correcto. Gira media vuelta y ahí se queda. El siguiente pulso tiene que ir al revés.

Un cristal de `tuning-fork` late 32 768 veces por segundo. Un circuito divide eso a la mitad quince veces y da un pulso por segundo. Un pulso es media vuelta, así que con ocho dientes que mueven sesenta la primera rueda gira 24 grados.

Como **generador** o como **freno** las mismas piezas trabajan al revés: el rodaje gira el imán y la bobina da corriente.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `magnet_dia` | 14 | 6–40 mm | Imán: diámetro |
| `magnet_height` | 8 | 3–24 mm | Altura del imán: a lo largo del eje |
| `gap` | 1.5 | 0.5–5 mm | Entrehierro: entre el imán y el estator |
| `pivot_dia` | 1.4 | 0.6–4 mm | Pivotes: extremos del eje |
| `module` | 1 | 0.5–2.5 mm | Módulo: del piñón: diámetro primitivo entre dientes |
| `pinion_leaves` | 8 | 6–12 | Dientes del piñón: ocho contra sesenta dientes es un primer paso común |
| `wheel_teeth` | 60 | 24–120 | Dientes de su rueda: de la rueda que mueve el piñón |
| `stator_length` | 90 | 40–220 mm | Largo: entre los dos tornillos |
| `coil_offset` | 28 | 12–80 mm | A la bobina: del eje del rotor al de la bobina |
| `arm_width` | 12 | 5–30 mm | Ancho de los brazos: del estator y de los extremos del núcleo |
| `neck` | 1.2 | 0.6–3 mm | Cuellos: tan delgados que el campo los llena enseguida |
| `notch` | 2 | 0.8–5 mm | Muescas: fijan dónde descansa el imán sin pulso |
| `thickness` | 4 | 1.5–10 mm | Espesor de la placa: estator y núcleo |
| `screw_dia` | 5 | 2–12 mm | Orificios de tornillo: sujetan núcleo y estator |
| `coil_dia` | 22 | 8–60 mm | Diámetro de la bobina: sobre el alambre |
| `coil_length` | 56 | 20–180 mm | Largo de la bobina: con sus discos |
