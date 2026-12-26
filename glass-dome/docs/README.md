# Glass dome

The bell of glass that keeps dust and draughts off an open movement: a skeleton clock, a torsion clock, a mystery clock. It stands in the groove of a moulded base, on a soft cushion, round a raised bed for the clock.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `dome` | Straight wall, round shoulder, small flat on top |
| `plinth` | Moulded, with a groove for the glass |
| `cushion` | Lies in the groove under the edge of the glass |
| `bed` | Raised plate that carries the clock |
| `bun_foot` | Three, under the base |

The frame: millimetres, +y up and +z toward the viewer, the upper face of the bed at y = 0 with its middle at the origin

## How the parts go together

**Real domes** are blown glass and are bought by their inner width and height; measure yours, take the room off and write the rest as the clock's size. A clear bottle or an acrylic tube with a flat lid does for a model.

**The cushion** is a cord of chenille or felt, so that the glass does not ring on the base and dust stays out. The drawn ring shows its place.

**The flat on top** is small and is there so that the shape can be printed and measured without a sharp point at the middle.

**Lifting it.** Take the dome with both hands, straight up, past the top of the clock before moving it aside.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `clock_dia` | 150 | 40–500 mm | Clock width: widest measure |
| `clock_high` | 220 | 60–700 mm | Clock height: over the bed |
| `air` | 8 | 3–40 mm | Room: between clock and glass |
| `glass` | 2.5 | 1.2–8 mm | Glass: thickness |
| `base_high` | 26 | 10–80 mm | Base: height |
| `bed_high` | 5 | 2–30 mm | Bed: thickness |
| `foot_dia` | 18 | 6–60 mm | Feet: diameter |
| `play` | 0.6 | 0.2–2 mm | Play: of the glass in its groove |

## Reproduction

```sh
y4d-spec check ./glass-dome --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`).

## En español

La campana de vidrio que protege del polvo y del aire a una máquina descubierta: un reloj esqueleto, uno de torsión, uno misterioso. Se para en la ranura de una base moldurada, sobre un cojín suave, alrededor de una cama elevada para el reloj.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `dome` | Pared recta, hombro redondo y un plano pequeño arriba |
| `plinth` | Moldurada, con una ranura para el vidrio |
| `cushion` | Va en la ranura, bajo la orilla del vidrio |
| `bed` | Placa elevada que lleva el reloj |
| `bun_foot` | Tres, bajo la base |

El marco: milímetros, +y hacia arriba y +z hacia quien mira, la cara de arriba de la cama en y = 0 con su centro en el origen

### Cómo van juntas las piezas

**Los fanales de verdad** son de vidrio soplado y se compran por su ancho y alto interiores; mide el tuyo, réstale el espacio y escribe lo demás como el tamaño del reloj. Para un modelo sirve una botella transparente o un tubo de acrílico con tapa plana.

**El cojín** es un cordón de chenilla o de fieltro, para que el vidrio no suene contra la base y no entre polvo. El anillo dibujado muestra su lugar.

**El plano de arriba** es pequeño y sirve para que la forma se pueda imprimir y medir sin una punta aguda en el centro.

**Para levantarlo.** Toma el fanal con las dos manos, derecho hacia arriba, hasta pasar la punta del reloj, y sólo entonces muévelo a un lado.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `clock_dia` | 150 | 40–500 mm | Ancho del reloj: medida mayor |
| `clock_high` | 220 | 60–700 mm | Alto del reloj: sobre la cama |
| `air` | 8 | 3–40 mm | Espacio: entre el reloj y el vidrio |
| `glass` | 2.5 | 1.2–8 mm | Vidrio: espesor |
| `base_high` | 26 | 10–80 mm | Base: altura |
| `bed_high` | 5 | 2–30 mm | Cama: espesor |
| `foot_dia` | 18 | 6–60 mm | Patas: diámetro |
| `play` | 0.6 | 0.2–2 mm | Juego: del vidrio en su ranura |
