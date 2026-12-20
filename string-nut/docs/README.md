# String nut

The nut of a guitar, a bass or a ukulele: the slotted bar at the end of the fingerboard where the vibrating length of every string starts. It stands on the ledge of [`fretted-neck`](../../fretted-neck/docs/README.md), against the end of [`fingerboard`](../../fingerboard/docs/README.md). The slug says `string-nut` because a nut is also a fastener.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how it sounds, plays or holds string tension.

The frame is shared by `fretted-neck`, `fingerboard` and `string-nut`, so the three line up with no offsets: millimetres, the origin where the strings leave the nut, on the centreline, on the glue face; +x toward the saddle, +z toward the player, +y toward string 1. The nut is at `−nut_thickness < x < 0`.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `string_count` | 6 | 4–6 | How many slots |
| `nut_width` | 52 | 28–70 mm | Width of the fingerboard at the nut |
| `nut_thickness` | 5 | 3–10 mm | Along the strings |
| `nut_height` | 9 | 4–20 mm | From the ledge it stands on to its top |
| `string_spread_nut` | 43 | 20–62 mm | Between the first and the last string |
| `slot_width` | 1.2 | 0.3–4 mm | Wider than the thickest string |
| `slot_floor` | 7.1 | 2.5–16 mm | From the ledge to the bottom of the slots; file each slot to its string |

The slots are plain and parallel, and share one width and one floor. Treat them as guides: file each one to its string, a little lower toward the fingerboard, until the string sits at the height you want over the first fret.

## Sources

The preset `classical-650` sets the 52 mm width, read in a [dealer's guide](https://www.xguitars.com/pages/scale-length-and-neck-size) and a [teacher's guide](https://richterguitar.com/classical-guitar/parts-of-the-classical-guitar-names-descriptions-images/), and six strings. The 43 mm spread is one [luthier's specification](https://www.vorreiterguitars.com/?page_id=804) (the dealer's guide says about 42), so it is a starting value, like the rest.

## To make one

Cut it from bone, horn, or a dense plastic such as acetal. A printed nut wears quickly under steel strings. Its underside must be flat.

## Reproduction

```sh
y4d-spec check ./string-nut --render --require-openscad --parity --openscad-path libs --openscad-path .
```

Two sources build the same solid from the same parameters: `main.py` (CadQuery) and a native node graph. `--parity` compares them at the defaults and at the preset.

## En español

La cejuela de una guitarra, un bajo o un ukulele: la barra ranurada al extremo del diapasón donde empieza la longitud vibrante de cada cuerda. Se apoya en la repisa de `fretted-neck`, contra el extremo de `fingerboard`.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada aquí afirma cómo suena, cómo se toca ni cómo resiste la tensión de las cuerdas.

El marco es común a `fretted-neck`, `fingerboard` y `string-nut`, así que las tres piezas coinciden sin desplazamientos: milímetros, con el origen donde las cuerdas salen de la cejuela, en la línea central, sobre la cara de pegado; +x hacia el puente, +z hacia quien toca, +y hacia la cuerda 1. La cejuela ocupa `−nut_thickness < x < 0`.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `string_count` | 6 | 4–6 | Cuántas ranuras |
| `nut_width` | 52 | 28–70 mm | Ancho del diapasón en la cejuela |
| `nut_thickness` | 5 | 3–10 mm | A lo largo de las cuerdas |
| `nut_height` | 9 | 4–20 mm | De la repisa donde se apoya a su parte superior |
| `string_spread_nut` | 43 | 20–62 mm | Entre la primera y la última cuerda |
| `slot_width` | 1.2 | 0.3–4 mm | Más ancha que la cuerda más gruesa |
| `slot_floor` | 7.1 | 2.5–16 mm | De la repisa al fondo de las ranuras; ajusta cada una a su cuerda |

Las ranuras son rectas y paralelas, todas con el mismo ancho y el mismo fondo. Son guías: lima cada una a la medida de su cuerda, un poco más baja hacia el diapasón.

Se corta en hueso, cuerno o un plástico denso como el acetal. Una cejuela impresa se gasta pronto con cuerdas de acero.
