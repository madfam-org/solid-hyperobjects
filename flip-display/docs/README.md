# Flip Display

Numbers printed in halves on hinged leaves. A drum carries the leaves round. The edge of a window holds the front leaf upright by its tip; the drum lowers its hinge a little each minute until the tip slips out, and the leaf falls and shows the next number in one instant.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `flip_drum` | Two rims with a hole for every hinge |
| `flip_leaf` | The upper half of one number in front, the lower half of the next behind |
| `flip_frame` | The axle's two cheeks, and the window whose upper edge holds the leaves |

The frame: millimetres, +z toward the viewer, +y up: the drum's axle runs along x through the origin. The leaf is drawn upright with its hinge along x through the origin; move it by half the hinge circle toward the viewer to put it on the drum. The frame is drawn round the drum.

## How the parts go together

Print one leaf for each number: change only the number on this leaf. Spread the rims a little to put the pins in their holes.

**One turn of the drum is one round of all the numbers.** A drum of sixty turns once an hour, one of twelve once in twelve hours. The hinges in front move downward.

**When it falls.** The window's upper edge covers the tip of the upright leaf by about a third of a step of the hinge. The leaves behind lean on it. When its hinge has gone down that far the tip slips out under the edge, the leaf swings forward through the window, and hangs from its hinge with the lower half of the new number. The next leaf, already behind it, shows the upper half.

**Leave room in front.** A falling leaf reaches as far forward as it is tall. A glass must stand farther away than that.

The frame has no foot of its own: its two cheeks have a hole each at the back for a rod or for screws.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `leaves` | 12 | 7–60 | Leaves: 12 or 24 for hours, 60 for minutes, 7 for week days |
| `first` | 1 | 0–1 | First number: 0 for minutes, 1 for hours or days |
| `figure` | 7 | 0–60 | Number on this leaf: its upper half stands in front |
| `leaf_width` | 44 | 14–140 mm | Leaf width: between the rims |
| `leaf_height` | 32 | 10–120 mm | Leaf height: from its hinge to its tip |
| `leaf_thick` | 1 | 0.4–2.5 mm | Leaf thickness: without the figures |
| `figure_size` | 40 | 8–150 mm | Figures: height of the letters' size, both halves |
| `relief` | 0.4 | 0.2–1 mm | Relief: of the figures |
| `hinge_dia` | 48 | 12–160 mm | Hinge circle: where the leaves hang |
| `pin_dia` | 2 | 0.8–5 mm | Hinge pins: of every leaf |
| `thickness` | 3 | 1.5–8 mm | Thickness: of rims and frame |
| `bore` | 6 | 2–20 mm | Axle: of the drum |
| `play` | 0.4 | 0.15–1 mm | Play: round pins and beside leaves |

## Reproduction

```sh
y4d-spec check ./flip-display --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`, `clock_marks`).

## En español

Números partidos en mitades sobre láminas con bisagra. Un tambor lleva las láminas en ronda. El borde de una ventana sostiene de la punta a la lámina de enfrente; el tambor baja su bisagra un poco cada minuto hasta que la punta se zafa, y la lámina cae y muestra el número siguiente en un instante.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `flip_drum` | Dos aros con un hoyo para cada bisagra |
| `flip_leaf` | Adelante la mitad de arriba de un número, atrás la mitad de abajo del siguiente |
| `flip_frame` | Las dos mejillas del eje y la ventana cuyo borde de arriba sostiene las láminas |

El marco: milímetros, +z hacia quien mira, +y hacia arriba: el eje del tambor corre a lo largo de x por el origen. La lámina está dibujada de pie, con su bisagra a lo largo de x por el origen; muévela medio círculo de bisagras hacia quien mira para ponerla en el tambor. El marco está dibujado alrededor del tambor.

### Cómo van juntas las piezas

Imprime una lámina por cada número: cambia sólo el número de esta lámina. Abre un poco los aros para meter los pernos en sus hoyos.

**Una vuelta del tambor es una ronda de todos los números.** Un tambor de sesenta da una vuelta por hora, uno de doce una en doce horas. Las bisagras de enfrente se mueven hacia abajo.

**Cuándo cae.** El borde de arriba de la ventana tapa la punta de la lámina de pie más o menos un tercio de paso de la bisagra. Las láminas de atrás se recargan en ella. Cuando su bisagra ya bajó eso, la punta se zafa por debajo del borde, la lámina gira hacia adelante a través de la ventana y queda colgando de su bisagra con la mitad de abajo del número nuevo. La lámina siguiente, que ya estaba detrás, muestra la mitad de arriba.

**Deja lugar enfrente.** Una lámina que cae llega tan adelante como es de alta. Un vidrio tiene que ir más lejos que eso.

El marco no trae pie: sus dos mejillas tienen un hoyo cada una en la parte de atrás para una varilla o para tornillos.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `leaves` | 12 | 7–60 | Láminas: 12 o 24 para horas, 60 para minutos, 7 para los días |
| `first` | 1 | 0–1 | Primer número: 0 para minutos, 1 para horas o días |
| `figure` | 7 | 0–60 | Número de esta lámina: su mitad de arriba va adelante |
| `leaf_width` | 44 | 14–140 mm | Ancho de la lámina: entre los aros |
| `leaf_height` | 32 | 10–120 mm | Alto de la lámina: de la bisagra a la punta |
| `leaf_thick` | 1 | 0.4–2.5 mm | Grueso de la lámina: sin los números |
| `figure_size` | 40 | 8–150 mm | Números: tamaño de la letra, las dos mitades |
| `relief` | 0.4 | 0.2–1 mm | Relieve: de los números |
| `hinge_dia` | 48 | 12–160 mm | Círculo de bisagras: donde cuelgan las láminas |
| `pin_dia` | 2 | 0.8–5 mm | Pernos: de cada lámina |
| `thickness` | 3 | 1.5–8 mm | Espesor: de los aros y el marco |
| `bore` | 6 | 2–20 mm | Eje: del tambor |
| `play` | 0.4 | 0.15–1 mm | Juego: alrededor de los pernos y junto a las láminas |
