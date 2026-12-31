# Long clock case

The tall case of a pendulum clock in the pieces it comes apart into: a base, a trunk with its door for the pendulum and the weights, a shelf for the movement, and a hood that slides off forward. Its size follows from the dial and from the room the pendulum needs.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `base` | A box with mouldings, open at the top |
| `trunk` | Holds the shelf and widens under the hood |
| `trunk_door` | Lifts off its hinges |
| `seat_board` | The movement stands here, with slots for the lines and the pendulum |
| `hood` | Slides forward off the trunk |
| `hood_door` | A frame round the glass |
| `hood_glass` | Slips into the frame from behind |
| `finial` | One in the middle or three along the front |

The frame: millimetres, +y up and +z toward the viewer, the middle of the dial at the origin with its front in the plane z = 0; the wall is behind, toward -z

## How the parts go together

**Putting it up.** The trunk stands in the base. The shelf lies across the two cheeks that rise from the trunk, and the movement stands on it with its dial in front. Then the hood slides on from the front, over dial and movement.

**Fasten it to the wall.** A pendulum loses its swing when its case rocks. Two screws through the trunk's back are enough.

**The pendulum** hangs behind the movement through the slot in the shelf. Half its swing at the bob, and half the bob, must fit inside the trunk.

**Printing.** Each piece prints without the others; the trunk and the hood lie on their backs. A real case is cut from board: take the outlines and mitre the mouldings.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `dial_side` | 130 | 60–500 mm | Dial: width and height |
| `front` | 20 | 8–90 mm | In front of the dial: room for the hands |
| `trunk_wide` | 124 | 60–460 mm | Trunk width: outside; the pendulum swings within |
| `trunk_high` | 380 | 120–1400 mm | Trunk height: the weights fall this far |
| `base_wide` | 164 | 80–600 mm | Base width: outside |
| `base_high` | 130 | 40–600 mm | Base height: from the floor |
| `depth` | 80 | 40–300 mm | Behind the dial: to the wall |
| `board` | 5 | 2.4–24 mm | Boards: thickness |
| `glass` | 2 | 1–6 mm | Glass: thickness |
| `window` | 0 | 0–1 | Window in the trunk: 1 lets the pendulum be seen |
| `play` | 0.4 | 0.2–1 mm | Play: between pieces that come apart |

## Reproduction

```sh
y4d-spec check ./long-clock-case --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`, `clock_bars`, `clock_cases`).

## En español

La caja alta de un reloj de péndulo, en las piezas en que se desarma: una base, un cuerpo con su puerta para el péndulo y las pesas, una repisa para la máquina y un capelo que se quita deslizándolo hacia adelante. Su tamaño sale de la carátula y del espacio que necesita el péndulo.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `base` | Una caja con molduras, abierta por arriba |
| `trunk` | Sostiene la repisa y se ensancha bajo el capelo |
| `trunk_door` | Se saca de sus bisagras hacia arriba |
| `seat_board` | Aquí va la máquina, con ranuras para las cuerdas y el péndulo |
| `hood` | Se desliza hacia adelante sobre el cuerpo |
| `hood_door` | Un marco alrededor del vidrio |
| `hood_glass` | Entra en el marco por atrás |
| `finial` | Uno en medio o tres a lo largo del frente |

El marco: milímetros, +y hacia arriba y +z hacia quien mira, el centro de la carátula en el origen y su frente en el plano z = 0; la pared queda atrás, hacia -z

### Cómo van juntas las piezas

**Para armarla.** El cuerpo va metido en la base. La repisa se apoya en las dos mejillas que suben del cuerpo, y la máquina va encima con su carátula al frente. Después el capelo entra desde el frente, por encima de la carátula y la máquina.

**Fíjala a la pared.** Un péndulo pierde su oscilación cuando su caja se mueve. Bastan dos tornillos por el respaldo del cuerpo.

**El péndulo** cuelga detrás de la máquina por la ranura de la repisa. La mitad de su oscilación en la lenteja, más la mitad de la lenteja, tiene que caber dentro del cuerpo.

**Impresión.** Cada pieza se imprime por separado; el cuerpo y el capelo van acostados. Una caja de verdad se corta en tabla: toma los contornos y corta las molduras a inglete.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `dial_side` | 130 | 60–500 mm | Carátula: ancho y alto |
| `front` | 20 | 8–90 mm | Frente a la carátula: espacio para las manecillas |
| `trunk_wide` | 124 | 60–460 mm | Ancho del cuerpo: por fuera; el péndulo oscila adentro |
| `trunk_high` | 380 | 120–1400 mm | Alto del cuerpo: lo que bajan las pesas |
| `base_wide` | 164 | 80–600 mm | Ancho de la base: por fuera |
| `base_high` | 130 | 40–600 mm | Alto de la base: desde el piso |
| `depth` | 80 | 40–300 mm | Detrás de la carátula: hasta la pared |
| `board` | 5 | 2.4–24 mm | Tablas: espesor |
| `glass` | 2 | 1–6 mm | Vidrio: espesor |
| `window` | 0 | 0–1 | Ventana en el cuerpo: 1 deja ver el péndulo |
| `play` | 0.4 | 0.2–1 mm | Juego: entre piezas que se separan |
