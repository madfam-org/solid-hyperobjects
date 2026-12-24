# Chronometer gimbal

The bowl, ring and box that keep a ship's clock level while the ship rolls. The bowl swings on one axis inside the ring and the ring on another inside the box, so together they follow every tilt. There is room all round for the bowl to turn right over, which is how it is wound from below.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `bowl` | Holds the movement; heavy at the bottom, with a hole for the key |
| `gimbal_ring` | Between bowl and box, with its two axes at right angles |
| `bowl_pin` | Two hold the bowl in the ring |
| `ring_pin` | Two hold the ring in the box |
| `box` | With a post in one corner for the stay |
| `box_lid` | Hollow, so that the bowl may tilt under it |
| `stay` | Swings in to grip the ring for carrying |

The frame: millimetres, +z toward the viewer, both axes in the plane z = 0 and crossing at the origin: the bowl turns about x, the ring about y

## How the parts go together

**Putting it together.** Set the bowl inside the ring and push a bowl pin through each of the ring's holes on the x axis: they are tight in the ring and free in the bowl. Lower both into the box and push the ring pins through its walls: tight in the box, free in the ring, with their heads outside.

**Why it hangs level.** The axes lie above the middle of the bowl and its floor is thick. Check it with the movement in place: if the bowl leans, add weight low down rather than friction at the pins.

**The stay** stands on the post in the corner. Its fork takes the ring from the side, above and below. Turn it out before the clock goes to sea.

**The rate.** A gimbal does not make a clock exact; it keeps the balance from being tilted. The movement inside is a chronometer's, with a `detent-escapement` and a `fusee-and-chain`.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `bore` | 84 | 40–200 mm | Room for the movement: inside the bowl |
| `depth` | 44 | 20–120 mm | Depth: inside the bowl |
| `wall` | 2.4 | 1.6–6 mm | Wall: of the bowl |
| `ballast` | 8 | 3–24 mm | Floor: thick, to weigh the bowl down |
| `hang` | 32 | 12–120 mm | Below the axis: how far the bowl hangs under its axis |
| `ring_width` | 5 | 3–14 mm | Ring width: outward |
| `ring_height` | 10 | 5–30 mm | Ring height: along its axis |
| `pin_dia` | 4 | 2–10 mm | Pins: diameter |
| `box_wall` | 6 | 3–14 mm | Box wall: of box and lid |
| `gap` | 1.5 | 0.8–5 mm | Room to move: round everything that swings |
| `play` | 0.25 | 0.1–0.6 mm | Play: of pins and stay |

## Reproduction

```sh
y4d-spec check ./chronometer-gimbal --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`).

## En español

El cuenco, el aro y la caja que mantienen a nivel un reloj de barco mientras el barco se mece. El cuenco gira sobre un eje dentro del aro y el aro sobre otro dentro de la caja, así que juntos siguen cualquier inclinación. Hay espacio alrededor para que el cuenco se voltee por completo, que es como se le da cuerda por debajo.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `bowl` | Sostiene la máquina; pesado abajo, con un orificio para la llave |
| `gimbal_ring` | Entre el cuenco y la caja, con sus dos ejes en ángulo recto |
| `bowl_pin` | Dos sostienen el cuenco en el aro |
| `ring_pin` | Dos sostienen el aro en la caja |
| `box` | Con un poste en una esquina para el seguro |
| `box_lid` | Hueca, para que el cuenco pueda inclinarse debajo |
| `stay` | Gira hacia adentro y sujeta el aro para transportarlo |

El marco: milímetros, +z hacia quien mira, los dos ejes en el plano z = 0 y se cruzan en el origen: el cuenco gira sobre x, el aro sobre y

### Cómo van juntas las piezas

**Armado.** Pon el cuenco dentro del aro y mete un perno del cuenco por cada orificio del aro en el eje x: van justos en el aro y libres en el cuenco. Baja los dos a la caja y mete los pernos del aro por sus paredes: justos en la caja y libres en el aro, con la cabeza afuera.

**Por qué cuelga a nivel.** Los ejes pasan por arriba de la mitad del cuenco y su fondo es grueso. Compruébalo con la máquina puesta: si el cuenco se ladea, agrega peso abajo en lugar de fricción en los pernos.

**El seguro** va en el poste de la esquina. Su horquilla toma el aro por un lado, arriba y abajo. Hay que girarlo hacia afuera antes de zarpar.

**La marcha.** Un cardán no hace exacto a un reloj; evita que el volante se incline. La máquina de adentro es de cronómetro, con `detent-escapement` y `fusee-and-chain`.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `bore` | 84 | 40–200 mm | Espacio para la máquina: dentro del cuenco |
| `depth` | 44 | 20–120 mm | Profundidad: dentro del cuenco |
| `wall` | 2.4 | 1.6–6 mm | Pared: del cuenco |
| `ballast` | 8 | 3–24 mm | Fondo: grueso, para dar peso al cuenco |
| `hang` | 32 | 12–120 mm | Bajo el eje: cuánto cuelga el cuenco bajo su eje |
| `ring_width` | 5 | 3–14 mm | Ancho del aro: hacia afuera |
| `ring_height` | 10 | 5–30 mm | Altura del aro: a lo largo de su eje |
| `pin_dia` | 4 | 2–10 mm | Pernos: diámetro |
| `box_wall` | 6 | 3–14 mm | Pared de la caja: de la caja y de la tapa |
| `gap` | 1.5 | 0.8–5 mm | Espacio para moverse: alrededor de todo lo que gira |
| `play` | 0.25 | 0.1–0.6 mm | Juego: de los pernos y del seguro |
