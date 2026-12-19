# Fretted neck

The neck of a guitar, a bass or a ukulele, in one piece: a tapered shaft with a rounded back, a heel that meets the body, and a plain, straight-sided headstock drilled for tuning machines. It goes with [`fingerboard`](../../fingerboard/docs/README.md) and [`string-nut`](../../string-nut/docs/README.md).

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how it sounds, plays or holds string tension.

## Shape

- **Shaft.** Its sides run straight from `nut_width` to `heel_width` at the fret where the body starts. Its back is one arc, through both edges of the glue face at the heel end and the deepest point of the shaft.
- **Headstock.** A paddle with straight, parallel sides, `headstock_width` apart, that widens from the nut along two straight edges and ends square, with `corner_radius` on its two far corners. Its length follows from the tuners: how many stand in a row (`string_count`, `tuner_layout`), `tuner_first` and `tuner_spacing`. It leans back by `headstock_angle`.
- **Stiffener channel.** Under the fingerboard, open at the top, for a bar or a truss rod you buy. A printed neck bends under string tension without one.

The frame is shared by `fretted-neck`, `fingerboard` and `string-nut`, so the three line up with no offsets: millimetres, the origin where the strings leave the nut, on the centreline, on the glue face; +x toward the saddle, +z toward the player, +y toward string 1.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `scale_length` | 650 | 300–900 mm | Nut to saddle, the vibrating length of the strings |
| `string_count` | 6 | 4–6 | How many strings, and so how many tuner holes |
| `nut_width` | 52 | 28–70 mm | Width of the fingerboard at the nut |
| `heel_width` | 62 | 34–90 mm | Width of the neck and fingerboard at the fret where the body starts |
| `joint_fret` | 12th fret | 12th fret, 14th fret, 16th fret | The fret where the neck meets the body |
| `neck_depth` | 15 | 8–28 mm | From the glue face to the back, without the fingerboard |
| `heel_length` | 40 | 15–90 mm | Length of the block that meets the body |
| `heel_depth` | 45 | 15–110 mm | From the glue face to the bottom of the heel |
| `rod_width` | 6 | 3–14 mm | Channel under the fingerboard for a bought stiffener bar or truss rod |
| `rod_depth` | 8 | 0–16 mm | 0 leaves the channel out |
| `nut_thickness` | 5 | 3–10 mm | Length of the ledge the nut stands on |
| `tuner_layout` | Split, both sides | Split, both sides, In line, one side | Posts in a row on each side, or in one row |
| `tuner_spacing` | 40 | 24–60 mm | Between the posts of one row |
| `tuner_first` | 45 | 30–90 mm | From the nut to the first post |
| `tuner_inset` | 12 | 8–30 mm | From a post's centre to the edge of the headstock |
| `tuner_hole` | 10.3 | 6–18 mm | Through hole for the tuning machine |
| `headstock_width` | 72 | 44–130 mm | Between its straight sides |
| `headstock_thickness` | 14 | 10–20 mm | It must suit the tuning machine |
| `headstock_angle` | 12 | 0–18 deg | How far the headstock leans back from the strings |
| `corner_radius` | 6 | 1–20 mm | Of the two far corners of the headstock |
| `string_spread_nut` | 43 | 20–62 mm | Between the first and the last string |
| `string_spread_saddle` | 58 | 25–90 mm | Between the first and the last string |
| `string_height_nut` | 7.7 | 2–16 mm | From the glue face to the axis of the strings |
| `string_height_saddle` | 13.5 | 4–40 mm | From the glue face to the axis of the strings |
| `open_note_1` | 64 | 21–96 | MIDI note number; middle C is 60 |
| `open_note_2` | 59 | 21–96 | MIDI note number; middle C is 60 |
| `open_note_3` | 55 | 21–96 | MIDI note number; middle C is 60 |
| `open_note_4` | 50 | 21–96 | MIDI note number; middle C is 60 |
| `open_note_5` | 45 | 21–96 | MIDI note number; middle C is 60 |
| `open_note_6` | 40 | 21–96 | MIDI note number; middle C is 60 |

The last ten place and tune the strings. They move no geometry here: the manifest's frames and its `instrument` block read them, and a string is a bought part.

## Sources

The preset `classical-650` sets only values read in at least two places:

| Value | Readings (2026-12-19) |
| --- | --- |
| Scale length 650 mm | [dealer's guide](https://www.xguitars.com/pages/scale-length-and-neck-size), [teacher's guide](https://richterguitar.com/classical-guitar/parts-of-the-classical-guitar-names-descriptions-images/) |
| 52 mm at the nut | the same two, independently |
| 62 mm at the 12th fret | [luthier's specification](https://www.vorreiterguitars.com/?page_id=804), [fingerboard specification](https://www.microtonalguitar.org/product-page/adjustable-microtonal-classical-guitar-fretboard); a [third](https://www.tonebase.co/guitar-blog-posts/classical-guitar-neck-specs) gives 62 to 63 mm |
| Body joint at the 12th fret | the teacher's guide, [shop guide](https://www.musicstreet.co.uk/blogs/blog-post/classical-guitar-types) |
| Open strings E4 B3 G3 D3 A2 E2 (64, 59, 55, 50, 45, 40) | [string frequency chart](https://guitar-tuner.org/guides/guitar-string-frequency-chart) with the note numbers; [a published patent](https://patents.google.com/patent/US7678985B2/en) with the six frequencies; an [encyclopedia article](https://en.wikipedia.org/wiki/Guitar_tunings) agrees |

Every other number is a starting value, not a standard: the shaft's depth (two guides put a finished classical neck at 21 to 23 mm with its fingerboard), the heel, the headstock, the string spreads and heights. There is no preset for a bass or a ukulele yet: the sources read agree on their scale lengths and not on their widths. The parameters cover both.

## To make one

- **Make:** this neck, the fingerboard and the nut.
- **Buy:** tuning machines for a 10 mm hole, a stiffener that fits the channel, fret wire, strings.
- At 650 mm scale the part is about 470 mm long, longer than most printer beds. Mill it, or print it in sections joined on the stiffener.
- Print with the glue face down and the headstock overhanging on support; the arc of the back prints without support up to its edges.

## For a program that plays it

The manifest's `instrument` block (`instrument-parts/1.0`) declares each string as a line: where it leaves the nut, where the saddle ends it, its open note and its scale length. `fingerboard` declares the frets. `y4d-spec twin build` evaluates both at a preset.

## Reproduction

```sh
y4d-spec check ./fretted-neck --render --require-openscad --parity --openscad-path libs --openscad-path .
```

Two sources build the same solid from the same parameters: `main.py` (CadQuery) and a native node graph. `--parity` compares them at the defaults and at the preset.

## En español

El mástil de una guitarra, un bajo o un ukulele, en una pieza: una caña que se ensancha hacia el cuerpo del instrumento, con dorso redondeado, un talón que se une a él y un clavijero liso de lados rectos, barrenado para maquinarias. Va con `fingerboard` (el diapasón) y `string-nut` (la cejuela).

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada aquí afirma cómo suena, cómo se toca ni cómo resiste la tensión de las cuerdas.

- **Caña.** Los costados van rectos de `nut_width` a `heel_width`, en el traste donde empieza el cuerpo del instrumento. El dorso es un solo arco.
- **Clavijero.** Una paleta de lados rectos y paralelos que se abre desde la cejuela por dos cantos rectos y termina a escuadra, con `corner_radius` en las dos esquinas del extremo. Su largo depende de las maquinarias: cuántas hay por fila, `tuner_first` y `tuner_spacing`.
- **Canal del refuerzo.** Bajo el diapasón, para una barra o un alma que se compra. Sin ella, un mástil impreso se dobla con la tensión de las cuerdas.

El marco es común a `fretted-neck`, `fingerboard` y `string-nut`, así que las tres piezas coinciden sin desplazamientos: milímetros, con el origen donde las cuerdas salen de la cejuela, en la línea central, sobre la cara de pegado; +x hacia el puente, +z hacia quien toca, +y hacia la cuerda 1.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `scale_length` | 650 | 300–900 mm | De la cejuela al hueso del puente, la longitud vibrante de las cuerdas |
| `string_count` | 6 | 4–6 | Cuántas cuerdas, y por tanto cuántos barrenos de maquinaria |
| `nut_width` | 52 | 28–70 mm | Ancho del diapasón en la cejuela |
| `heel_width` | 62 | 34–90 mm | Ancho del mástil y del diapasón en el traste donde empieza el cuerpo |
| `joint_fret` | Traste 12 | Traste 12, Traste 14, Traste 16 | El traste donde el mástil se une al cuerpo |
| `neck_depth` | 15 | 8–28 mm | De la cara de pegado al dorso, sin el diapasón |
| `heel_length` | 40 | 15–90 mm | Largo del bloque que se une al cuerpo |
| `heel_depth` | 45 | 15–110 mm | De la cara de pegado a la base del talón |
| `rod_width` | 6 | 3–14 mm | Canal bajo el diapasón para una barra de refuerzo o un alma comprada |
| `rod_depth` | 8 | 0–16 mm | 0 omite el canal |
| `nut_thickness` | 5 | 3–10 mm | Largo de la repisa donde se apoya la cejuela |
| `tuner_layout` | A ambos lados | A ambos lados, En línea, de un lado | Postes en una fila por lado, o en una sola fila |
| `tuner_spacing` | 40 | 24–60 mm | Entre los postes de una fila |
| `tuner_first` | 45 | 30–90 mm | De la cejuela al primer poste |
| `tuner_inset` | 12 | 8–30 mm | Del centro de un poste al canto del clavijero |
| `tuner_hole` | 10.3 | 6–18 mm | Barreno pasado para la maquinaria |
| `headstock_width` | 72 | 44–130 mm | Entre sus lados rectos |
| `headstock_thickness` | 14 | 10–20 mm | Debe corresponder a la maquinaria |
| `headstock_angle` | 12 | 0–18 deg | Cuánto se inclina hacia atrás el clavijero |
| `corner_radius` | 6 | 1–20 mm | De las dos esquinas del extremo del clavijero |
| `string_spread_nut` | 43 | 20–62 mm | Entre la primera y la última cuerda |
| `string_spread_saddle` | 58 | 25–90 mm | Entre la primera y la última cuerda |
| `string_height_nut` | 7.7 | 2–16 mm | De la cara de pegado al eje de las cuerdas |
| `string_height_saddle` | 13.5 | 4–40 mm | De la cara de pegado al eje de las cuerdas |
| `open_note_1` | 64 | 21–96 | Número de nota MIDI; el do central es 60 |
| `open_note_2` | 59 | 21–96 | Número de nota MIDI; el do central es 60 |
| `open_note_3` | 55 | 21–96 | Número de nota MIDI; el do central es 60 |
| `open_note_4` | 50 | 21–96 | Número de nota MIDI; el do central es 60 |
| `open_note_5` | 45 | 21–96 | Número de nota MIDI; el do central es 60 |
| `open_note_6` | 40 | 21–96 | Número de nota MIDI; el do central es 60 |

Los últimos diez parámetros ubican y afinan las cuerdas; no mueven la geometría. El ajuste `classical-650` solo fija valores leídos en al menos dos fuentes (la tabla de arriba). Los demás números son puntos de partida, no un estándar. Aún no hay ajustes para bajo ni ukulele: las fuentes coinciden en la escala, no en los anchos.

**Se fabrica** el mástil, el diapasón y la cejuela. **Se compran** las maquinarias para barreno de 10 mm, el refuerzo, el alambre para trastes y las cuerdas.
