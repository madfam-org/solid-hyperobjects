# Contrate wheel

A wheel whose teeth stand up from its face, and the pinion that meets it at a right angle. It is how a train of flat wheels comes to drive an upright shaft: the crown wheel of a verge watch, the platform of a carriage clock.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `contrate_wheel` | Teeth on the face, toward its edge |
| `cross_pinion` | On an arbor that crosses the wheel's |

The frame: millimetres, the wheel's axis on z, its teeth pointing to +z with their pitch line at z = 0; the pinion's axis along x at y = 0, half its pitch diameter above

## How the parts go together

**The two axes** cross at a right angle, and the pinion's lies `module * leaves / 2` above the pitch line. A little less depth is better than a little more.

**In a verge clock** the contrate wheel is the last of the flat wheels, and the pinion shares its arbor with the crown wheel of `verge-escapement`. In a carriage clock the pinion's arbor carries the escape wheel of a `lever-escapement` lying on top of the plates.

**The teeth** are those of a clock wheel unrolled into a straight line. That is close, not exact: the wheel's edge bends away, so keep them short, as the rule asks.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `teeth` | 48 | 24–96 | Wheel: number of teeth |
| `leaves` | 8 | 6–16 | Pinion: number of leaves |
| `module` | 2 | 0.8–6 mm | Module: pitch diameter divided by the teeth |
| `face` | 6 | 2–24 mm | Tooth length: toward the axis |
| `backlash` | 0.2 | 0–0.6 mm | Slack: taken off every tooth of the wheel |
| `thickness` | 3 | 1.5–10 mm | Thickness: of the disc under the teeth |
| `spokes` | 4 | 3–6 | Arms: between hub and rim |
| `hub_dia` | 14 | 6–40 mm | Hub: diameter |
| `bore` | 5 | 2–16 mm | Bore: for the wheel's arbor |
| `arbor_dia` | 5 | 1.5–16 mm | Arbor: of the pinion |
| `arbor_length` | 60 | 16–200 mm | Arbor length: outward from the wheel's rim |

## Reproduction

```sh
y4d-spec check ./contrate-wheel --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

Una rueda cuyos dientes se levantan de su cara, y el piñón que la encuentra en ángulo recto. Así un rodaje de ruedas planas llega a mover un eje vertical: la rueda de corona de un reloj de paletas, la plataforma de un reloj de viaje.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `contrate_wheel` | Dientes en la cara, junto a la orilla |
| `cross_pinion` | En un eje que cruza el de la rueda |

El marco: milímetros, el eje de la rueda en z, los dientes hacia +z con su línea de paso en z = 0; el eje del piñón a lo largo de x en y = 0, a medio diámetro de paso por encima

### Cómo van juntas las piezas

**Los dos ejes** se cruzan en ángulo recto, y el del piñón queda `module * leaves / 2` arriba de la línea de paso. Es mejor un poco menos de profundidad que un poco más.

**En un reloj de paletas** la rueda de corona es la última de las ruedas planas, y el piñón comparte eje con la rueda de escape de `verge-escapement`. En un reloj de viaje, el eje del piñón lleva la rueda de escape de un `lever-escapement` acostado sobre las platinas.

**Los dientes** son los de una rueda de reloj desenrollados en línea recta. Es una aproximación: la orilla de la rueda se curva, así que conviene que sean cortos, como pide la regla.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `teeth` | 48 | 24–96 | Rueda: número de dientes |
| `leaves` | 8 | 6–16 | Piñón: número de alas |
| `module` | 2 | 0.8–6 mm | Módulo: diámetro de paso entre los dientes |
| `face` | 6 | 2–24 mm | Largo del diente: hacia el eje |
| `backlash` | 0.2 | 0–0.6 mm | Holgura: se quita a cada diente de la rueda |
| `thickness` | 3 | 1.5–10 mm | Espesor: del disco bajo los dientes |
| `spokes` | 4 | 3–6 | Brazos: entre el cubo y el aro |
| `hub_dia` | 14 | 6–40 mm | Cubo: diámetro |
| `bore` | 5 | 2–16 mm | Barreno: para el eje de la rueda |
| `arbor_dia` | 5 | 1.5–16 mm | Eje: del piñón |
| `arbor_length` | 60 | 16–200 mm | Largo del eje: de la orilla de la rueda hacia afuera |
