# Fingerboard

The fingerboard of a guitar, a bass or a ukulele: a tapered board, flat or curved across its width, with a slot for every fret. It goes on [`fretted-neck`](../../fretted-neck/docs/README.md).

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how it sounds, plays or holds string tension.

## Where the frets go

Fret *n* sits `scale_length × (1 − 2^(−n/12))` from the nut: twelve frets to the octave, each dividing what is left of the string in the same ratio. At 650 mm the first fret is at 36.48 mm, the 12th at 325.00 and the 19th at 433.08.

The manifest declares every fret in its `instrument` block, and `y4d-spec check` holds each to that law within 0.05 mm, at the defaults and at the preset.

The frame is shared by `fretted-neck`, `fingerboard` and `string-nut`, so the three line up with no offsets: millimetres, the origin where the strings leave the nut, on the centreline, on the glue face; +x toward the saddle, +z toward the player, +y toward string 1. The board starts at x = 0, against the nut.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `scale_length` | 650 | 300–900 mm | Nut to saddle: it places every fret |
| `fret_count` | 19 | 12–24 | How many fret slots |
| `nut_width` | 52 | 28–70 mm | Width of the fingerboard at the nut |
| `heel_width` | 62 | 34–90 mm | Width of the neck and fingerboard at the fret where the body starts |
| `joint_fret` | 12th fret | 12th fret, 14th fret, 16th fret | The fret where the neck meets the body |
| `board_thickness` | 6 | 4–10 mm | At the centreline |
| `radius` | Flat | Flat, 184 mm (7.25 in), 241 mm (9.5 in), 254 mm (10 in), 305 mm (12 in), 406 mm (16 in) | Flat, or curved across its width |
| `slot_width` | 0.6 | 0.4–0.9 mm | For the tang of the fret wire in hand |
| `slot_depth` | 1.6 | 1–3.5 mm | At the edges of the board; cut it for the wire in hand |
| `end_overhang` | 12 | 3–40 mm | From the last fret to the end of the board |

On a curved board the floor of each slot drops with the edge, so `slot_depth` holds at the edges and the middle is deeper. The interfaces of frets the count leaves out rest on fret 1, and the `instrument` block says those frets are absent.

## Sources

The preset `classical-650` sets only values read in at least two places:

| Value | Readings (2026-12-19) |
| --- | --- |
| Scale length 650 mm | [dealer's guide](https://www.xguitars.com/pages/scale-length-and-neck-size), [teacher's guide](https://richterguitar.com/classical-guitar/parts-of-the-classical-guitar-names-descriptions-images/) |
| 52 mm at the nut | the same two, independently |
| 62 mm at the 12th fret | [luthier's specification](https://www.vorreiterguitars.com/?page_id=804), [fingerboard specification](https://www.microtonalguitar.org/product-page/adjustable-microtonal-classical-guitar-fretboard); a [third](https://www.tonebase.co/guitar-blog-posts/classical-guitar-neck-specs) gives 62 to 63 mm |
| Body joint at the 12th fret | the teacher's guide, [shop guide](https://www.musicstreet.co.uk/blogs/blog-post/classical-guitar-types) |
| 19 frets | the teacher's guide, the fingerboard specification; a [supplier's table](https://www.stewmac.com/video-and-ideas/online-resources/learn-about-guitar-and-instrument-fretting-and-fretwork/scale-length-explained/) gives 20 |
| Flat face | the teacher's guide, [encyclopedia article](https://en.wikipedia.org/wiki/Fingerboard) |

The radii offered are the ones the [encyclopedia article](https://en.wikipedia.org/wiki/Fingerboard) tabulates. A 0.6 mm slot suits the common 0.020 in (0.51 mm) tang, for which a [wire mill](https://jescarmusic.com/pages/fret-wire-specifications) recommends 0.023 in (0.58 mm); a [supplier](https://www.cbgitty.com/guitar-instrument-parts/medium-medium-nickel-silver-fret-wire-6-ft/) recommends the same slot for its wire. Thickness and overhang are starting values.

## To make one

- **Make:** the board. Mill it, or print it flat, slots up. Printed slots close up a little: cut a test piece with the wire you have and set `slot_width` from it.
- **Buy:** fret wire. Cut each piece to the width of the board where it sits, and measure the tang: wires with the same crown have tangs from 1.3 to 1.9 mm deep.

## Reproduction

```sh
y4d-spec check ./fingerboard --render --require-openscad --parity --openscad-path libs --openscad-path .
```

Two sources build the same solid from the same parameters: `main.py` (CadQuery) and a native node graph. `--parity` compares them at the defaults and at the preset.

## En español

El diapasón de una guitarra, un bajo o un ukulele: una tabla que se ensancha hacia el cuerpo, plana o curva a lo ancho, con una ranura para cada traste. Va sobre `fretted-neck`.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada aquí afirma cómo suena, cómo se toca ni cómo resiste la tensión de las cuerdas.

El traste *n* está a `scale_length × (1 − 2^(−n/12))` de la cejuela: doce trastes por octava, y cada uno divide lo que queda de cuerda en la misma proporción. Con 650 mm, el primero está a 36.48 mm, el 12 a 325.00 y el 19 a 433.08. El manifiesto declara cada traste y `y4d-spec check` los sujeta a esa ley con 0.05 mm de tolerancia.

El marco es común a `fretted-neck`, `fingerboard` y `string-nut`, así que las tres piezas coinciden sin desplazamientos: milímetros, con el origen donde las cuerdas salen de la cejuela, en la línea central, sobre la cara de pegado; +x hacia el puente, +z hacia quien toca, +y hacia la cuerda 1. El diapasón empieza en x = 0, contra la cejuela.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `scale_length` | 650 | 300–900 mm | De la cejuela al hueso del puente: ubica todos los trastes |
| `fret_count` | 19 | 12–24 | Cuántas ranuras de traste |
| `nut_width` | 52 | 28–70 mm | Ancho del diapasón en la cejuela |
| `heel_width` | 62 | 34–90 mm | Ancho del mástil y del diapasón en el traste donde empieza el cuerpo |
| `joint_fret` | Traste 12 | Traste 12, Traste 14, Traste 16 | El traste donde el mástil se une al cuerpo |
| `board_thickness` | 6 | 4–10 mm | En la línea central |
| `radius` | Plano | Plano, 184 mm (7.25 pulg), 241 mm (9.5 pulg), 254 mm (10 pulg), 305 mm (12 pulg), 406 mm (16 pulg) | Plano, o curvo a lo ancho |
| `slot_width` | 0.6 | 0.4–0.9 mm | Para la espiga del alambre que se use |
| `slot_depth` | 1.6 | 1–3.5 mm | En los cantos del diapasón; córtala para el alambre que se use |
| `end_overhang` | 12 | 3–40 mm | Del último traste al final del diapasón |

El ajuste `classical-650` solo fija valores leídos en al menos dos fuentes (la tabla de arriba). El espesor y el sobrante son puntos de partida.

**Se fabrica** la tabla: fresada, o impresa en plano con las ranuras hacia arriba. **Se compra** el alambre para trastes. Corta cada tramo al ancho del diapasón donde va y mide la espiga: con la misma corona hay espigas de 1.3 a 1.9 mm.
