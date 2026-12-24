# Jewel Bearing

Where a watch's arbors turn: a small ruby with a rounded hole and a cup that holds the oil. For the balance, the most delicate arbor of all, a second flat jewel takes the end of the pivot, and both sit in a loose cone held down by a spring. When the watch is dropped the cone slides aside, the thick part of the staff meets the metal block and the thin pivot is spared.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `hole_jewel` | The pivot turns in its rounded hole |
| `cap_jewel` | The end of the pivot rests on its flat face |
| `setting` | The cone that carries both jewels |
| `block` | Fixed in the plate; the cone's seat and the staff's stop |
| `spring` | Presses the cap jewel and lets the cone come home |

The frame: millimetres, every part on the staff's axis, along z. The staff comes from below; its pivot ends at z = 0, on the flat face of the cap jewel. The hole jewel is under z = 0, the cap jewel over it.

## How the parts go together

All five parts share the staff's axis, so they go together as they come. The hole jewel is pressed into the setting from above, the cap jewel lies on the setting's rim, the setting drops into the block's cone and the spring closes the block: its three ears go down through the gaps in the lip and turn under it.

Follow a blow from the side. The pivot pushes the hole jewel, and with it the setting, which climbs the cone and lifts the spring. After `travel` the staff itself meets the block's opening and the pivot takes no more. Then the spring presses the setting back to the middle, because a cone has only one lowest place. For a blow along the staff the setting lifts straight up until the staff's shoulder meets the block.

A hole jewel alone, without setting or cap, is the bearing of the other wheels.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `pivot_dia` | 1.2 | 0.6–4 mm | Pivot: of the staff that turns here |
| `shoulder_dia` | 3 | 1.5–10 mm | Staff: its thickness behind the pivot |
| `play` | 0.2 | 0.1–0.6 mm | Play: around the pivot and along it |
| `jewel_dia` | 10 | 5–30 mm | Hole jewel: diameter |
| `jewel_height` | 3 | 1.5–9 mm | Its height: with the oil cup |
| `cap_height` | 2.5 | 1–8 mm | Cap jewel: height of its dome |
| `wall` | 1.5 | 0.8–5 mm | Walls: of the setting and the block |
| `travel` | 1.2 | 0.4–4 mm | Side travel: how far the cone may slide in a shock |
| `strip` | 0.8 | 0.4–2.5 mm | Spring: thickness of the strip it is cut from |

## Reproduction

```sh
y4d-spec check ./jewel-bearing --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

Donde giran los ejes de un reloj: un rubí pequeño con un orificio redondeado y una copa que guarda el aceite. Para el volante, que tiene el eje más delicado, una segunda piedra plana recibe la punta del pivote, y las dos van en un cono suelto que sujeta un resorte. Cuando el reloj se cae, el cono se desliza, la parte gruesa del eje topa con el bloque de metal y el pivote delgado se salva.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `hole_jewel` | El pivote gira en su orificio redondeado |
| `cap_jewel` | La punta del pivote descansa en su cara plana |
| `setting` | El cono que lleva los dos rubíes |
| `block` | Fijo en la platina; asiento del cono y tope del eje |
| `spring` | Aprieta el contrapivote y deja que el cono regrese |

El marco: milímetros, todas las piezas sobre el eje del volante, a lo largo de z. El eje llega desde abajo; su pivote termina en z = 0, sobre la cara plana del contrapivote. El rubí con orificio está debajo de z = 0 y el contrapivote encima.

### Cómo van juntas las piezas

Las cinco piezas comparten el eje, así que van juntas tal como salen. El rubí con orificio entra a presión en el chatón por arriba, el contrapivote descansa en el borde del chatón, el chatón cae en el cono del bloque y el resorte cierra: sus tres orejas bajan por los huecos del labio y giran debajo de él.

Sigue un golpe de lado. El pivote empuja el rubí, y con él el chatón, que sube por el cono y levanta el resorte. Después de `travel` el propio eje topa con la abertura del bloque y el pivote ya no recibe más. Entonces el resorte regresa el chatón al centro, porque un cono sólo tiene un lugar más bajo. Con un golpe a lo largo del eje, el chatón se levanta derecho hasta que el hombro del eje topa con el bloque.

Un rubí con orificio solo, sin chatón ni contrapivote, es el cojinete de las demás ruedas.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `pivot_dia` | 1.2 | 0.6–4 mm | Pivote: del eje que gira aquí |
| `shoulder_dia` | 3 | 1.5–10 mm | Eje: su grueso detrás del pivote |
| `play` | 0.2 | 0.1–0.6 mm | Juego: alrededor del pivote y a lo largo |
| `jewel_dia` | 10 | 5–30 mm | Rubí con orificio: diámetro |
| `jewel_height` | 3 | 1.5–9 mm | Su altura: con la copa del aceite |
| `cap_height` | 2.5 | 1–8 mm | Contrapivote: altura de su domo |
| `wall` | 1.5 | 0.8–5 mm | Paredes: del chatón y del bloque |
| `travel` | 1.2 | 0.4–4 mm | Recorrido lateral: cuánto puede deslizarse el cono en un golpe |
| `strip` | 0.8 | 0.4–2.5 mm | Resorte: espesor de la tira de donde se corta |
