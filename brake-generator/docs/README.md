# Brake generator

The last wheel of a watch that is driven by a mainspring and held to time by quartz. Two discs full of small magnets turn on either side of flat coils. The coils feed the circuit, and when the wheel runs ahead the circuit shorts them for an instant and the wheel is braked without being touched.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `glide_wheel` | Lower disc with staff and pinion |
| `upper_disc` | Pressed on to the staff's flat |
| `magnet` | North and south by turns round each disc |
| `coil` | One for each pair of magnets |
| `coil_bridge` | Holds the coils between the discs |

The frame: millimetres, the staff on z, the middle of the coils at z = 0, the pinion below. The magnet and the coil are drawn on the x axis, the magnet in the lower disc

## How the parts go together

**How it keeps time.** A `mainspring-barrel` and an ordinary train drive the pinion. Left alone the wheel would run faster and faster. Its magnets pass the coils and make a voltage, which feeds a quartz circuit (`quartz-module`). The circuit counts the passing pairs against the crystal; when the wheel is ahead it closes the coils on themselves for part of a turn, the current pulls against the magnets, and the wheel slows. It never stops, so the seconds hand glides.

**The magnets** face each other north to south across the gap, and alternate round each disc. Every coil then sees the same thing at the same moment, and all of them can be joined in series.

**Eight turns a second** is a usual speed. With three pairs of magnets that gives 24 waves a second, and the crystal's 32 768 are divided down to match.

**The watch charged by its rotor** uses the same idea without the brake: the swinging weight of `automatic-winding` spins a small magnet through a fast train, and the coils fill the cell of `quartz-module`. A `stepping-motor` turned by hand is such a generator too.

**Real magnets** are sold in these shapes; the drawn ones only show the place. Wind each coil with fine wire on a peg and glue it into its hole, with the two ends led out along the bridge.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `wheel_dia` | 90 | 40–240 mm | Discs: diameter |
| `pairs` | 3 | 2–6 | Magnet pairs: on each disc; as many coils |
| `magnet_dia` | 16 | 4–40 mm | Magnets: diameter |
| `disc_thick` | 4 | 2–12 mm | Disc thickness: the magnets are let in |
| `staff_dia` | 8 | 3–24 mm | Staff: diameter between the discs |
| `coil_thick` | 5 | 2–16 mm | Coils: thickness |
| `gap` | 1 | 0.3–4 mm | Air gap: between coils and discs |
| `leaves` | 8 | 6–14 | Pinion: number of leaves |
| `module` | 1.6 | 0.6–5 mm | Module: pitch diameter divided by the leaves |
| `wheel_teeth` | 72 | 30–150 | Driving wheel: teeth of the wheel that drives it |
| `play` | 0.2 | 0.05–0.5 mm | Play: of coils, magnets and disc |

## Reproduction

```sh
y4d-spec check ./brake-generator --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

La última rueda de un reloj movido por un muelle y llevado a tiempo por el cuarzo. Dos discos llenos de imanes pequeños giran a ambos lados de unas bobinas planas. Las bobinas alimentan el circuito, y cuando la rueda se adelanta el circuito las pone en corto un instante y la frena sin tocarla.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `glide_wheel` | Disco inferior con eje y piñón |
| `upper_disc` | Entra a presión en la cara plana del eje |
| `magnet` | Norte y sur alternados en cada disco |
| `coil` | Una por cada par de imanes |
| `coil_bridge` | Sostiene las bobinas entre los discos |

El marco: milímetros, el eje en z, la mitad de las bobinas en z = 0, el piñón abajo. El imán y la bobina se dibujan sobre el eje x, el imán en el disco inferior

### Cómo van juntas las piezas

**Cómo lleva el tiempo.** Un `mainspring-barrel` y un rodaje común mueven el piñón. Sola, la rueda iría cada vez más rápido. Sus imanes pasan frente a las bobinas y producen un voltaje que alimenta un circuito de cuarzo (`quartz-module`). El circuito cuenta los pares que pasan y los compara con el cristal; cuando la rueda se adelanta, cierra las bobinas sobre sí mismas durante parte de una vuelta, la corriente jala contra los imanes y la rueda se frena. Nunca se detiene, así que el segundero se desliza.

**Los imanes** se miran norte con sur a través del hueco y se alternan alrededor de cada disco. Así todas las bobinas ven lo mismo al mismo tiempo y se pueden unir en serie.

**Ocho vueltas por segundo** es una velocidad usual. Con tres pares de imanes da 24 ondas por segundo, y las 32 768 del cristal se dividen hasta igualarlas.

**El reloj que se carga con su rotor** usa la misma idea sin el freno: la masa oscilante de `automatic-winding` hace girar un imán pequeño mediante un rodaje rápido, y las bobinas llenan la celda de `quartz-module`. Un `stepping-motor` movido a mano también es un generador así.

**Los imanes de verdad** se venden con estas formas; los dibujados sólo muestran el lugar. Enrolla cada bobina con alambre fino en una clavija y pégala en su orificio, con las dos puntas llevadas hacia afuera por el puente.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `wheel_dia` | 90 | 40–240 mm | Discos: diámetro |
| `pairs` | 3 | 2–6 | Pares de imanes: en cada disco; hay igual número de bobinas |
| `magnet_dia` | 16 | 4–40 mm | Imanes: diámetro |
| `disc_thick` | 4 | 2–12 mm | Espesor de los discos: los imanes van embutidos |
| `staff_dia` | 8 | 3–24 mm | Eje: diámetro entre los discos |
| `coil_thick` | 5 | 2–16 mm | Bobinas: espesor |
| `gap` | 1 | 0.3–4 mm | Entrehierro: entre bobinas y discos |
| `leaves` | 8 | 6–14 | Piñón: número de alas |
| `module` | 1.6 | 0.6–5 mm | Módulo: diámetro de paso entre las alas |
| `wheel_teeth` | 72 | 30–150 | Rueda motriz: dientes de la rueda que la mueve |
| `play` | 0.2 | 0.05–0.5 mm | Juego: de bobinas, imanes y disco |
