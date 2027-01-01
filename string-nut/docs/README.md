# String nut

The nut of a guitar, a bass or a ukulele: the slotted bar at the end of the fingerboard where the vibrating length of every string starts. It stands on the ledge of [`fretted-neck`](../../fretted-neck/docs/README.md), against the end of [`fingerboard`](../../fingerboard/docs/README.md). The slug says `string-nut` because a nut is also a fastener.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how it sounds, plays or holds string tension.

The frame is shared by `fretted-neck`, `fingerboard` and `string-nut`, so the three line up with no offsets: millimetres, the origin where the strings leave the nut, on the centreline, on the glue face; +x toward the saddle, +z toward the player, +y toward string 1. The foot is at `−nut_thickness < x < 0`.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `string_count` | 6 | 4–6 | How many slots |
| `nut_width` | 52 | 28–70 mm | Width of the fingerboard at the nut |
| `nut_thickness` | 5 | 3–10 mm | Along the strings |
| `nut_height` | 9 | 4–20 mm | From the ledge it stands on to its top |
| `string_spread_nut` | 43 | 20–62 mm | Between the first and the last string |
| `slot_width` | 1.2 | 0.3–4 mm | Wider than the thickest string |
| `slot_floor` | 7.1 | 2.5–16 mm | Guide floor or upper edge of the fitted bevel, measured from the ledge |

The default guide has a common slot width and floor. With `fit_strings` on, each floor meets the lower rim of its inclined string at the nut. The slot widths, neck seat and string endpoints stay fixed.

## Fitted seats

Use the four fitted presets for the [classical guitar](../../assemblies/classical-guitar), [electric guitar](../../assemblies/electric-guitar), [bass](../../assemblies/bass-guitar) and [ukulele](../../assemblies/ukulele). They use each assembly's neck, fingerboard and string dimensions. For a different set, enter the active outside diameters in order from positive Y. Keep the guide floor above the fingerboard and below the lowest string. These are nominal contacts on the model. Verify action, wear and loaded fit separately.

Let `L` be the projected scale, `s` the signed lateral change of one string, `h` the rise from nut to saddle and `r` the outside radius. The string is a cylinder cut perpendicular to its axis. Its lowest edge is below the axis by `r × sqrt((L² + s²) / (L² + s² + h²))`. On a rising string that edge lies just ahead of the X = 0 cut centre. The front bevel starts at `board_thickness` and advances by `slot_width × h / (2 × L)`, an upper bound on the forward offset. This allowance describes the inclined cut. Establish machining tolerances separately.

## Sources

The preset `classical-650` sets the 52 mm width, read in a [dealer's guide](https://www.xguitars.com/pages/scale-length-and-neck-size) and a [teacher's guide](https://richterguitar.com/classical-guitar/parts-of-the-classical-guitar-names-descriptions-images/), and six strings. The 43 mm spread is one [luthier's specification](https://www.vorreiterguitars.com/?page_id=804) (the dealer's guide says about 42), so it is a starting value, like the rest.

## To make one

Cut it from bone, horn, or a dense plastic such as acetal. A printed nut wears quickly under steel strings. Its underside must be flat.

## Reproduction

```sh
y4d-spec check ./string-nut --render --require-openscad --parity --openscad-path libs --openscad-path .
python -m pytest -q string-nut/tests
```

The parity check compares CadQuery and the native graph at defaults and every preset. The [geometry tests](../tests/test_geometry.py) check each catalogue wire in its assembled frame, including the original gap, the new contact, solid intersections and unchanged placements.

## En español

La cejuela de una guitarra, un bajo o un ukulele: la barra ranurada al extremo del diapasón donde empieza la longitud vibrante de cada cuerda. Se apoya en la repisa de `fretted-neck`, contra el extremo de `fingerboard`.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada aquí afirma cómo suena, cómo se toca ni cómo resiste la tensión de las cuerdas.

El marco es común a `fretted-neck`, `fingerboard` y `string-nut`, así que las tres piezas coinciden sin desplazamientos: milímetros, con el origen donde las cuerdas salen de la cejuela, en la línea central, sobre la cara de pegado; +x hacia el puente, +z hacia quien toca, +y hacia la cuerda 1. La base de la cejuela ocupa `−nut_thickness < x < 0`.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `string_count` | 6 | 4–6 | Cuántas ranuras |
| `nut_width` | 52 | 28–70 mm | Ancho del diapasón en la cejuela |
| `nut_thickness` | 5 | 3–10 mm | A lo largo de las cuerdas |
| `nut_height` | 9 | 4–20 mm | De la repisa donde se apoya a su parte superior |
| `string_spread_nut` | 43 | 20–62 mm | Entre la primera y la última cuerda |
| `slot_width` | 1.2 | 0.3–4 mm | Más ancha que la cuerda más gruesa |
| `slot_floor` | 7.1 | 2.5–16 mm | Altura del fondo de la guía o del borde superior del bisel sobre la repisa |

La guía predeterminada mantiene el mismo fondo y ancho en todas las ranuras. Con `fit_strings` activado, cada fondo toca el borde inferior del extremo inclinado de su cuerda. Se conservan los anchos, el asiento en el mástil y los extremos de las cuerdas.

## Apoyos individuales

Los cuatro ajustes emplean las medidas del mástil, del diapasón y de las cuerdas de cada guitarra, bajo o ukulele. Para otro juego, introduce los diámetros exteriores activos en orden desde el lado Y positivo. Sitúa el fondo de la guía sobre el diapasón y por debajo de la cuerda más baja. Verifica la acción, el desgaste y el ajuste bajo carga por separado.

Con escala proyectada `L`, desplazamiento lateral `s`, ascenso `h` y radio exterior `r`, el borde inferior del corte perpendicular al eje queda `r × sqrt((L² + s²) / (L² + s² + h²))` por debajo de su centro. El bisel comienza a la altura del diapasón y avanza `slot_width × h / (2 × L)`. Es una cota geométrica del avance del borde. Las tolerancias de fabricación se determinan aparte.

Se corta en hueso, cuerno o un plástico denso como el acetal. Una cejuela impresa se gasta pronto con cuerdas de acero.
