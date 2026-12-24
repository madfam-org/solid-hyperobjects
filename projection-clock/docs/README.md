# Projection Clock

A small lamp throws the time on the wall or the ceiling. The light passes through a dial cut in a disc, past two clear discs that carry the hands, and out through a lens that screws in and out until the picture is sharp.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `lamp_house` | Holds the lamp at one end and the dial at the other |
| `dial_slide` | Its marks and figures are holes |
| `hour_slide` | Clear, with a short dark hand |
| `minute_slide` | Clear, with a long dark hand |
| `focus_tube` | Screws into the lamp house and holds the lens |
| `lens` | Flat on one side, round on the other |
| `swivel_foot` | Lets the light point at the wall or the ceiling |

The frame: millimetres, +z along the light, from the lamp toward the wall; the dial's face is z = 0 and twelve o'clock is drawn toward +y. The focus tube is drawn where it throws a sharp picture two metres away. The foot stands under the house, with its axle along x.

## How the parts go together

Lamp, dial, hour disc, minute disc and lens stand one behind the other. A movement at the side turns the two discs from their edges or from the centre.

**Upside down.** A lens turns the picture over, top for bottom and left for right. So put the dial in with twelve down and its face toward the lamp: on the wall it reads right.

**Sharp.** Far away the picture is sharp with the lens one focal length from the dial, and nearer it needs a little more. Turn the tube until it is. The picture grows with the distance: at two metres it is about forty times the dial with a lens of 50 mm.

**Printing.** The three discs and the lens need a clear material. Sand and polish the lens, or put a bought lens of the same focal length in its place. Paint or print the hands dark.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `slide_dia` | 40 | 24–90 mm | Diameter: of the dial and the two discs |
| `slide_thick` | 1.2 | 0.8–3 mm | Thickness: of each |
| `pinion_dia` | 3 | 1.5–8 mm | Centre: bore of the discs |
| `focal` | 45 | 25–120 mm | Focal length: from the lens to a sharp picture of something far away |
| `lens_dia` | 26 | 14–60 mm | Diameter: of the lens |
| `glass` | 1.49 | 1.4–1.8 mm | Material: how strongly it bends light: 1.49 for acrylic, 1.52 for glass |
| `lamp_dia` | 12 | 3–40 mm | Lamp: its diameter |
| `pitch` | 3 | 1.5–6 mm | Thread: one turn moves the lens this far |
| `wall` | 2 | 1.2–5 mm | Walls: thickness |
| `play` | 0.3 | 0.15–0.8 mm | Play: of thread and discs |

## Reproduction

```sh
y4d-spec check ./projection-clock --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`, `clock_marks`, `clock_bars`).

## En español

Una lámpara pequeña proyecta la hora en la pared o en el techo. La luz pasa por una carátula calada en un disco, por dos discos transparentes que llevan las manecillas, y sale por un lente que se enrosca hasta que la imagen queda nítida.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `lamp_house` | Lleva la lámpara en un extremo y la carátula en el otro |
| `dial_slide` | Sus marcas y números son huecos |
| `hour_slide` | Transparente, con una manecilla corta oscura |
| `minute_slide` | Transparente, con una manecilla larga oscura |
| `focus_tube` | Se enrosca en la casa de la lámpara y sostiene el lente |
| `lens` | Plano por un lado y curvo por el otro |
| `swivel_foot` | Permite apuntar a la pared o al techo |

El marco: milímetros, +z en el sentido de la luz, de la lámpara hacia la pared; la cara de la carátula es z = 0 y las doce están dibujadas hacia +y. El tubo de enfoque está donde da una imagen nítida a dos metros. El pie queda debajo de la casa, con su eje a lo largo de x.

### Cómo van juntas las piezas

Lámpara, carátula, disco de la hora, disco de los minutos y lente van uno detrás de otro. Un movimiento a un lado gira los dos discos desde el borde o desde el centro.

**De cabeza.** Un lente voltea la imagen, de arriba abajo y de izquierda a derecha. Por eso pon la carátula con las doce hacia abajo y la cara hacia la lámpara: en la pared se lee bien.

**Nítida.** A lo lejos la imagen es nítida con el lente a una distancia focal de la carátula, y más cerca necesita un poco más. Gira el tubo hasta que lo esté. La imagen crece con la distancia: a dos metros mide unas cuarenta veces la carátula con un lente de 50 mm.

**Impresión.** Los tres discos y el lente necesitan un material transparente. Lija y pule el lente, o pon en su lugar uno comprado de la misma distancia focal. Pinta o imprime oscuras las manecillas.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `slide_dia` | 40 | 24–90 mm | Diámetro: de la carátula y los dos discos |
| `slide_thick` | 1.2 | 0.8–3 mm | Espesor: de cada uno |
| `pinion_dia` | 3 | 1.5–8 mm | Centro: orificio de los discos |
| `focal` | 45 | 25–120 mm | Distancia focal: del lente a la imagen nítida de algo lejano |
| `lens_dia` | 26 | 14–60 mm | Diámetro: del lente |
| `glass` | 1.49 | 1.4–1.8 mm | Material: cuánto desvía la luz: 1.49 el acrílico, 1.52 el vidrio |
| `lamp_dia` | 12 | 3–40 mm | Lámpara: su diámetro |
| `pitch` | 3 | 1.5–6 mm | Rosca: lo que avanza el lente en una vuelta |
| `wall` | 2 | 1.2–5 mm | Paredes: espesor |
| `play` | 0.3 | 0.15–0.8 mm | Juego: de la rosca y los discos |
