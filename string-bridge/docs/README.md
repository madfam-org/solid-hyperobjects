# String bridge

The bridge of a string instrument, where the vibrating length of every string ends. It goes with [`fretted-neck`](../../fretted-neck/docs/README.md), [`fingerboard`](../../fingerboard/docs/README.md) and [`string-nut`](../../string-nut/docs/README.md).

**Not built and not played.** No unit has been made from this cartridge. The loads below are calculated, not measured, and nothing here is a claim about how it sounds.

[Español](#en-español) · [Français](#en-français) · [Português](#em-português)

## Three bridges

| Mode | Parts | For |
| --- | --- | --- |
| Glued flat bridge | `bridge`, `saddle` | Guitar, ukulele. The base carries the whole pull through its glue |
| Arched bridge | `arched_bridge` | Violin family. Two feet, a curved crest and a waist |
| Movable bridge | `movable_bridge` | Banjo, mandolin, a zither with one bridge per string, a two-string fiddle. One to four feet; the strings hold it |

The outlines follow from the settings: straight edges, an opening with cut corners. None is copied from an instrument.

**Frame.** The same as the neck's, so they line up with no offsets: millimetres, the origin where the strings leave the nut, on the centreline, on the glue face; +x toward the saddle, +z toward the player, +y toward string 1. `scale_length`, `string_count`, `string_spread_saddle` and `string_height_saddle` mean what they mean in `fretted-neck`. `top_level` says where the body's top is. The feet are flat and parallel to the neck's glue face; a neck that leans back, or an arched top, needs the feet fitted by hand.

**Compensation.** A pressed string is stretched and sounds sharp, so its saddle stands a little beyond the scale length. `compensation_treble` and `compensation_bass` place the first and the last string; the ridge runs straight between them. The defaults are starting values. To set it, compare the note at the 12th fret with the harmonic there: if the fretted note is sharp, add compensation.

**Break angle.** The crest is a ridge. The string touches it, and leaves behind along the slope to what holds it: the hole in a glued base (`hole_offset`), or a tailpiece (`anchor_offset`, `anchor_drop`). The slope is cut to that angle, up to 45°.

## Settings

| Setting | Name | Default | Range | Meaning |
| --- | --- | ---: | --- | --- |
| `scale_length` | Scale length | 650 | 200–1100 mm | Nut to saddle, before compensation |
| `string_count` | Strings | 6 | 1–12 | How many in all, counting both of a pair |
| `course_size` | Strings per course | 1 | 1–3 | 2 for a mandolin, 1 for a guitar |
| `course_spacing` | Spacing in a course | 2.5 | 1–8 mm | Between neighbours of one course; needs two strings per course |
| `string_spread_saddle` | String spread | 58 | 10–90 mm | Between the first and the last string |
| `string_height_saddle` | String height | 13.5 | 4–200 mm | From the neck's glue face to the axis of the thickest string |
| `top_level` | Level of the body's top | 0 | -180–8 mm | From the neck's glue face; below it is negative |
| `compensation_treble` | Compensation, first string | 1 | -5–10 mm | Added to the scale length at string 1 |
| `compensation_bass` | Compensation, last string | 2.5 | -5–12 mm | Added at the last string; the ridge runs straight between the two |
| `saddle_thickness` | Thickness at the crest | 3 | 1–12 mm | Along the strings: the saddle bar, or the top edge of a standing bridge |
| `crest_radius` | Crest radius | 0 | 0–500 mm | Below 15 the crest is flat |
| `slot_width` | Slot width | 1.2 | 0.3–6 mm | The thickest string |
| `slot_depth` | Slot depth | 0.5 | 0.1–3 mm | Under the crest; file each slot to its string |
| `saddle_width` | Saddle width | 80 | 20–120 mm | Across the strings (flat) |
| `saddle_seat` | Depth of the saddle's slot | 6 | 2–20 mm | How deep the bar stands in the base (flat) |
| `saddle_clearance` | Saddle clearance | 0.1 | 0–0.5 mm | On each side (flat) |
| `base_width` | Base width | 190 | 40–240 mm | Across the strings; a wider glue face carries more (flat) |
| `base_length` | Base length | 28 | 14–60 mm | Along the strings; it counts twice against lifting (flat) |
| `base_thickness` | Base thickness | 8.5 | 4–25 mm | At the block that holds the saddle (flat) |
| `wing_thickness` | Wing thickness | 3.5 | 2–20 mm | At both ends (flat) |
| `front_margin` | Wood in front of the saddle | 8 | 4–25 mm | From the front edge to the ridge, on the centreline (flat) |
| `corner_radius` | Corner radius | 3 | 0.5–6 mm | Of the base's four corners (flat) |
| `hole_offset` | Saddle to string holes | 12 | 4–40 mm | Closer makes the string bend more over the saddle (flat) |
| `string_hole` | String hole | 2 | 0–8 mm | Through the base; 0 leaves the holes out (flat) |
| `anchor_offset` | Crest to anchor | 70 | 5–250 mm | Along the strings, to the tailpiece or pin that holds them (arched, movable) |
| `anchor_drop` | Drop to the anchor | 10 | 0–100 mm | How far below the crest the strings are held; it sets the break and the load (arched, movable) |
| `foot_length` | Foot length | 6 | 2–30 mm | Along the strings; the front leans up to the crest (arched, movable) |
| `foot_span` | Span of the feet | 72 | 12–220 mm | Over their outer edges (arched, movable) |
| `foot_width` | Foot width | 12 | 3–80 mm | Across the strings, each foot (arched, movable) |
| `arch_height` | Opening height | 4 | 1–100 mm | Between the feet (arched, movable) |
| `waist_width` | Waist | 56 | 8–200 mm | Between the two side notches; a narrow waist lets the top rock (arched) |
| `foot_count` | Feet | 3 | 1–4 | 1 is a foot across the whole span (movable) |

A setting marked flat, arched or movable shows only in that mode. `y4d-spec` has no playable role for a bridge, so there is no `instrument` block: the neck declares the strings.

## What the strings do to it

The pull of a string is **T = 4 μ L² f²**: mass per length, vibrating length, frequency. Per preset, with every string added up:

| Preset | Pull | Break | Press on the crest | Back edge lifts, MPa | Feet press, MPa | Bridge bends, MPa |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Classical guitar size, 650 mm | 375 N | 20.1° | 129 N | 0.20 | – | – |
| Small ukulele, 346 mm | 109 N | 21.3° | 40 N | 0.15 | – | – |
| Violin size, 328 mm | 332 N | 13.8° | 100 N | – | 1.09 | 5.8 |
| Five-string banjo, 667 mm | 249 N | 9.7° | 48 N | – | 0.19 | 9.1 |
| Mandolin, 352 mm, four pairs | 809 N | 7.3° | 141 N | – | 0.22 | 16.0 |
| One string of a long zither, 600 mm | 126 N | 7.6° | 27 N | – | 0.12 | 0.6 |
| Two-string fiddle, 380 mm | 95 N | 7.6° | 15 N | – | 0.19 | 4.5 |

- **Glued:** the whole pull acts at the height of the strings, so it shears the glue and lifts the back edge: 6 · pull · height ÷ (width · length²). A string that passes through a hole and is held under the top helps; that help is left out.
- **Standing:** each string presses down by T (sin front + sin break). The front angle is taken from the neck's glue face, a little more than the truth. The bridge is a beam on two neighbouring feet with the whole load in the middle, as thick as its crest.

| Long-term limit | MPa | From |
| --- | ---: | --- |
| Spruce top, pulled across the grain by the glue | 0.52 | 2.6 × 0.6 ÷ 3 |
| Spruce top, sheared by the glue | 1.58 | 7.9 × 0.6 ÷ 3 |
| Spruce top, pressed by the feet | 1.6 | 4.0 × 0.6 ÷ 1.5; it dents, it does not break |
| Hard maple bridge, bending | 21.8 | 109 × 0.6 ÷ 3 |
| Printed plastic bridge, bending | 3 | our own cautious choice: we found no long test of printed plastic to cite |

The strengths are those of Sitka spruce and sugar maple at 12 % moisture, and the 0.6 is what wood still carries after about ten years of constant load, both in the [Wood Handbook, chapter 5](https://www.fpl.fs.usda.gov/documnts/fplgtr/fplgtr190/chapter_05.pdf) (table 5–3a and page 5–40). The factors 3 and 1.5 are ours.

**What it says:** every preset holds in wood. In printed plastic, of the standing bridges only the one-string one stays under the limit. **Print the others to try the shape, and cut the one you string from hardwood.** A softer wood on the top, or a printed top, needs its own limit.

The warnings in the configurator assume heavier strings: a light steel guitar set (121 N a string at 648 mm) for the glued base, and 115 N a string for the feet.

**Not checked:** the saddle bar leaning in its slot, the wear of the slots, the bridge tipping toward the nut, buckling, the body under it, heat and humidity.

## Sources

- Unit masses of the nylon, banjo and mandolin strings: a [string maker's tension tables](https://www.kevinkastning.com/D%27Addario_tension_chart.pdf). They are for plucked instruments; the ukulele set is our own pick of single strings.
- Violin: a string pulls 39 to 83 N ([encyclopedia article](https://en.wikipedia.org/wiki/Violin_acoustics)). The table takes 83 N for all four.
- The one-string and two-string presets assume plain steel of .016 and .010 in. We found no published tensions for those instruments.
- Sizes: 650 mm is sourced in `fretted-neck`; 352 mm (13 7/8 in) and 667 mm (26 1/4 in) are the lengths of the string tables. Every other size is a starting value, not a standard. Measure your instrument.

[`loads.json`](loads.json) holds each string. `.github/scripts/test_string_bridge_loads.py` works it all out again another way.

## To make one

- **Glued:** hardwood base, grain across the strings; saddle of bone or dense plastic. Glue wood to bare wood with the whole face in contact.
- **Standing:** quarter-sawn hard maple, grain across the strings. Fit the feet to the top.
- File each slot to its string. The strings' height is that of the thickest one.

## Reproduction

```sh
y4d-spec check ./string-bridge --render --require-openscad --parity --openscad-path libs --openscad-path .
python -m pytest string-bridge/tests .github/scripts/test_string_bridge_loads.py -q
```

Two sources build the same solids: `main.py` (CadQuery) and two native node graphs.

## En español

El puente de un instrumento de cuerda, donde termina la longitud vibrante. **No se ha construido ni tocado ninguna unidad.** Las cargas son calculadas, no medidas.

- **Plano y pegado** (guitarra, ukelele): la base soporta toda la tensión por su pegamento. **Arqueado** (familia del violín): dos pies, cresta curva y cintura. **Móvil** (banyo, mandolina, cítara, violín de dos cuerdas): de uno a cuatro pies; lo sujetan las cuerdas.
- **Marco:** el del mástil, así que coincide sin desplazamientos. Los pies son planos y paralelos a la cara de pegado del mástil.
- **Compensación:** si la nota pisada en el traste 12 suena más alta que el armónico, aumenta la compensación.
- **Quiebre:** la cresta es una arista cortada con la pendiente de la cuerda hacia el barreno o el cordal.

| Ajuste | Tensión | Quiebre | Presión en la cresta | Levanta el borde, MPa | Presión de los pies, MPa | Flexión del puente, MPa |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Guitarra clásica, 650 mm | 375 N | 20.1° | 129 N | 0.20 | – | – |
| Ukelele pequeño, 346 mm | 109 N | 21.3° | 40 N | 0.15 | – | – |
| Violín, 328 mm | 332 N | 13.8° | 100 N | – | 1.09 | 5.8 |
| Banyo de cinco cuerdas, 667 mm | 249 N | 9.7° | 48 N | – | 0.19 | 9.1 |
| Mandolina, 352 mm, cuatro pares | 809 N | 7.3° | 141 N | – | 0.22 | 16.0 |
| Una cuerda de cítara larga, 600 mm | 126 N | 7.6° | 27 N | – | 0.12 | 0.6 |
| Violín de dos cuerdas, 380 mm | 95 N | 7.6° | 15 N | – | 0.19 | 4.5 |

La tensión de cada cuerda es T = 4 μ L² f². Límites a largo plazo: 0.52 MPa para el abeto jalado a través de la veta, 1.6 MPa bajo los pies, 21.8 MPa para la flexión del arce duro y 3 MPa para plástico impreso; este último es una elección prudente nuestra, sin fuente. Todos los ajustes aguantan en madera. En plástico impreso, de los puentes apoyados solo el de una cuerda queda bajo el límite: **imprime para probar la forma y corta en madera dura el que lleve cuerdas.**

## En français

Le chevalet d'un instrument à cordes, où finit la longueur vibrante. **Aucun exemplaire n'a été construit ni joué.** Les charges sont calculées, pas mesurées.

- **Plat et collé** (guitare, ukulélé) : la base porte toute la traction par sa colle. **Arqué** (famille du violon) : deux pieds, une crête courbe et une taille. **Mobile** (banjo, mandoline, cithare, vièle à deux cordes) : un à quatre pieds, tenu par les cordes.
- **Repère :** celui du manche, donc aucun décalage. Les pieds sont plats et parallèles à la face de collage du manche.
- **Compensation :** si la note à la 12e case est plus haute que l'harmonique, augmentez la compensation.
- **Angle :** la crête est une arête taillée selon la pente de la corde vers le trou ou le cordier.

| Réglage | Traction | Angle | Appui sur la crête | Arrachement, MPa | Pression des pieds, MPa | Flexion, MPa |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Guitare classique, 650 mm | 375 N | 20.1° | 129 N | 0.20 | – | – |
| Petit ukulélé, 346 mm | 109 N | 21.3° | 40 N | 0.15 | – | – |
| Violon, 328 mm | 332 N | 13.8° | 100 N | – | 1.09 | 5.8 |
| Banjo à cinq cordes, 667 mm | 249 N | 9.7° | 48 N | – | 0.19 | 9.1 |
| Mandoline, 352 mm, quatre paires | 809 N | 7.3° | 141 N | – | 0.22 | 16.0 |
| Une corde de cithare longue, 600 mm | 126 N | 7.6° | 27 N | – | 0.12 | 0.6 |
| Vièle à deux cordes, 380 mm | 95 N | 7.6° | 15 N | – | 0.19 | 4.5 |

La traction d'une corde est T = 4 μ L² f². Limites à long terme : 0,52 MPa pour l'épicéa tiré en travers du fil, 1,6 MPa sous les pieds, 21,8 MPa pour l'érable dur en flexion et 3 MPa pour le plastique imprimé ; cette dernière est un choix prudent de notre part, sans source. Tous les réglages tiennent en bois. En plastique imprimé, parmi les chevalets posés, seul celui à une corde reste sous la limite : **imprimez pour essayer la forme et taillez dans un bois dur celui qui portera des cordes.**

## Em português

O cavalete de um instrumento de cordas, onde termina o comprimento vibrante. **Nenhuma unidade foi construída nem tocada.** As cargas são calculadas, não medidas.

- **Plano e colado** (violão, ukulele): a base suporta toda a tração pela cola. **Arqueado** (família do violino): dois pés, crista curva e cintura. **Móvel** (banjo, bandolim, cítara, rabeca de duas cordas): de um a quatro pés, preso pelas cordas.
- **Referencial:** o do braço, sem deslocamentos. Os pés são planos e paralelos à face de colagem do braço.
- **Compensação:** se a nota na casa 12 soar mais alta que o harmônico, aumente a compensação.
- **Quebra:** a crista é uma aresta cortada na inclinação da corda até o furo ou o estandarte.

| Ajuste | Tração | Quebra | Pressão na crista | Descolamento, MPa | Pressão dos pés, MPa | Flexão, MPa |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Violão clássico, 650 mm | 375 N | 20.1° | 129 N | 0.20 | – | – |
| Ukulele pequeno, 346 mm | 109 N | 21.3° | 40 N | 0.15 | – | – |
| Violino, 328 mm | 332 N | 13.8° | 100 N | – | 1.09 | 5.8 |
| Banjo de cinco cordas, 667 mm | 249 N | 9.7° | 48 N | – | 0.19 | 9.1 |
| Bandolim, 352 mm, quatro pares | 809 N | 7.3° | 141 N | – | 0.22 | 16.0 |
| Uma corda de cítara longa, 600 mm | 126 N | 7.6° | 27 N | – | 0.12 | 0.6 |
| Rabeca de duas cordas, 380 mm | 95 N | 7.6° | 15 N | – | 0.19 | 4.5 |

A tração de cada corda é T = 4 μ L² f². Limites de longo prazo: 0,52 MPa para o abeto puxado através das fibras, 1,6 MPa sob os pés, 21,8 MPa para o bordo duro em flexão e 3 MPa para plástico impresso; este último é uma escolha cautelosa nossa, sem fonte. Todos os ajustes aguentam em madeira. Em plástico impresso, dos cavaletes apoiados só o de uma corda fica abaixo do limite: **imprima para testar a forma e corte em madeira dura o que levar cordas.**
