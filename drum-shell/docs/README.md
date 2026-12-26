# Drum shell

The shell of a drum, with the bearing edge its head rests on: straight, tapered or goblet, in one piece, as staves glued side by side, or as rings stacked on each other. The presets are starting sizes for bongos, a conga, a djembe, the small drum of a tabla, a ten-inch tom, the rim of a banjo and the body of an erhu. They are round figures, not measurements of any instrument.

**Not built and not played.** No unit has been made from this cartridge. The pitches and stresses below are calculated.

## Frame

Millimetres. The head bears at z = 0, +z points to the player, and the shell hangs down to z = −`shell_height`. The drum's axis is z. Depths are measured down from the head. `head_diameter` is the outside of the shell; the head vibrates inside the crest of the edge, at radius a = `head_diameter` / 2 − `crest_offset`.

## The three ways to make it

| Mode | You make | To know |
| --- | --- | --- |
| `shell` | One piece | The floor and all holes are in the part |
| `stave` | `stave_count` equal staves | In wood, plane each side to 180° / `stave_count`, glue, then turn the outside and the inside round. The holes are drilled after gluing, so a stave has none |
| `ring` | Ring 1, 2, 3 … up to `ring_count`, one at a time | Ring 1 is at the head. The tongue of each ring goes down into the groove of the next. The printer must be as wide as the drum |

The tongue runs in the middle of the wall and follows its curve. The groove is wider by `joint_clearance` on each side, for glue.

## Settings

| Setting | Meaning |
| --- | --- |
| `head_diameter`, `shell_height`, `shell_wall` | Outside at the head, height, and wall measured straight out from the axis. Where the wall leans, its true thickness is less, down to 0.7 of the setting at 45°, the steepest lean allowed |
| `taper`, `belly` | How much narrower the foot is, and how much the middle bulges |
| `goblet`, `waist_diameter`, `waist_depth` | A bowl, a waist and a flared foot. `belly` then rounds the bowl |
| `crest_radius`, `crest_offset`, `edge_inner_depth`, `edge_outer_depth` | The bearing edge. The rounding is made of six flats 30° apart: sand it smooth, because a sharp line cuts a skin |
| `second_edge`, `floor_thickness` | An edge at the foot for a second head, or a closed foot |
| `rod_count`, `lug_hole_diameter`, `lug_hole_depth`, `lug_hole_spacing` | One or two bolt holes for each lug. The first lug is half a step from +x |
| `vent_diameter` | An air hole half way down, on +y |
| `cross_hole_diameter`, `cross_hole_depth` | A hole through both sides along x, for the neck of an erhu or the rod of a banjo |
| `stave_count`, `ring_count`, `ring_number`, `tongue_width`, `tongue_depth`, `joint_clearance` | The joints |

[`drum-hardware`](../../drum-hardware/docs/README.md) has the tension rod. The hoop and the lug are not in this cartridge.

## The pitch of the head

The shell does not set the note; the head's size, weight and tension do. For an ideal head:

f = 2.405 / (2π a) · √(T / σ)

with a in metres, the tension T in N/m and the weight σ in kg/m². 2.405 is the first zero of the Bessel function J₀. The table uses a polyester film 0.25 mm thick, σ = 0.35 kg/m².

| Preset | a (mm) | 1 kN/m (Hz) | 2 kN/m (Hz) | 3 kN/m (Hz) | Note at 3 kN/m, cents |
| --- | ---: | ---: | ---: | ---: | --- |
| `bongo-small` | 87 | 235 | 333 | 407 | G♯4 -34 |
| `bongo-large` | 105 | 195 | 276 | 337 | E4 +41 |
| `conga-staves` | 140 | 146 | 207 | 253 | B3 +43 |
| `djembe-rings` | 150 | 136 | 193 | 236 | A♯3 +23 |
| `tabla-small` | 65 | 315 | 445 | 545 | C♯5 -29 |
| `tom-ten-inch` | 123 | 166 | 235 | 288 | D4 -33 |
| `banjo-rim` | 136 | 150 | 212 | 260 | C4 -13 |
| `erhu-body` | 43 | 476 | 673 | 824 | G♯5 -14 |

- For another head, multiply by √(0.35 / σ). A skin of 1 kg/m², an assumed weight, gives 0.59 of these values.
- **A real head sounds lower**, because it moves the air beside it. A rough estimate treats that air as the load on a piston, 8ρa / 3π on each side. For the presets it gives 11 to 27 % lower. It is an estimate, not a measurement.
- The formula also leaves out the stiffness of the head, the air shut inside a closed drum, which raises this note, and the loaded patch of a tabla, which sets its note. Tune by ear, or with a tuner.
- 1 mm more in a lowers the note by 12 to 40 cents over these presets.

## The load on the shell

The head pulls the edge inward with T and, bent down over it, presses it down with T. The table takes T = 3 kN/m (3 N/mm). The wall is calculated as a long thin cylinder loaded at its end, with R the middle of the wall, t the wall and Poisson's ratio 0.35:

- λ = (3 (1 − ν²))^¼ / √(R t)
- Squeeze around the edge: 2 T λ R / t
- Bending up the wall, at π / 4λ below the edge: 1.93 T / (λ t²)
- Pull across the glue between staves, at 3π / 4λ below the edge: 6.7 % of the squeeze
- Pressure on the joint between rings: T a / R over the wall that the groove leaves

| Preset | Total pull (N) | Squeeze (MPa) | Bending (MPa) | Pull on stave glue (MPa) | Pressure on ring joint (MPa) | λ × height |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `bongo-small` | 1640 | 2.23 | 1.33 | 0.15 | 0.46 | 7.2 |
| `bongo-large` | 1979 | 2.12 | 1.26 | 0.14 | 0.40 | 6.3 |
| `conga-staves` | 2639 | 1.40 | 0.83 | 0.09 | 0.29 | 20.7 |
| `djembe-rings` | 2827 | 1.77 | 1.06 | 0.12 | 0.31 | 16.8 |
| `tabla-small` | 1225 | 1.04 | 0.62 | 0.07 | 0.27 | 10.8 |
| `tom-ten-inch` | 2318 | 3.73 | 2.22 | 0.25 | 0.64 | 8.2 |
| `banjo-rim` | 2573 | 2.12 | 1.27 | 0.14 | 0.35 | 2.2 |
| `erhu-body` | 811 | 3.37 | 2.01 | 0.23 | 1.14 | 10.4 |

**Limit: 5 MPa held for years.** This is an assumption for printed plastic at room temperature, not a tested value: plastic creeps under a constant load, and the [study of printed PETG](https://www.mdpi.com/2073-4360/17/15/2075) we read held its load for hours, not years. Every preset stays under it. The squeeze rises as fast as the tension, so the ten-inch tom reaches the limit at 4 kN/m. The configurator warns when a wall would pass 5 MPa at 3 kN/m. Keep a printed drum out of a hot car, and slacken it when it is not played.

What this leaves out:

- The edge is thinner than the wall, and the holes concentrate stress. Neither is in the formula.
- The formula needs λ × height of about 3 or more. The banjo rim is below that. Solved at its real height, its squeeze is 2.3 MPa and the pull across stave glue 0.7 MPa, at its foot.
- Each lug carries the total pull divided by `rod_count`. The lug, its bolts and the wall around them are not calculated here.
- In wood, the squeeze and the pull on the glue act across the grain, where wood is weakest. Compare them with the value for your wood across the grain, lowered for a load that never stops.

The head presses the staves together at the edge, and it presses the rings together. Glue every joint anyway: a drum is also dropped.

## Sources

- The membrane formula: [HyperPhysics, Circular Membrane](https://hyperphysics.gsu.edu/hbase/Music/cirmem.html), and any acoustics text.
- The cylinder loaded at its end is the usual thin-shell result. The tests do not trust a book for it: they solve the same wall numerically, and find 2.405 from the Bessel series.
- No source was found that we could open for the size of the air's effect, or for a long-term strength of printed plastic. Both are marked as assumptions above.

There is no `instrument` block: its vocabulary has no law for a stretched head, and a fixed note would be false, since the tension sets it.

## Reproduction

```sh
y4d-spec check ./drum-shell --render --require-openscad --parity --openscad-path libs --openscad-path .
python3 -m pytest .github/scripts/test_drum_shell.py
```

`main.py` (CadQuery) and `drum-shell.graph.json` (a node graph) build the same solids from the same settings.

## En español

El casco de un tambor, con el borde donde se apoya el parche: recto, cónico o en copa, de una pieza, en duelas pegadas lado a lado o en anillos apilados. **No se ha construido ni tocado.** Las notas y los esfuerzos son calculados, y los tamaños son puntos de partida, no medidas de un instrumento.

- El parche se apoya en z = 0 y el casco cuelga hacia abajo. `head_diameter` es el exterior del casco; el parche vibra dentro del borde, con radio a = `head_diameter` / 2 − `crest_offset`.
- **Duelas:** en madera, cepilla cada lado a 180° / `stave_count`, pega y luego tornea. Los agujeros se hacen después de pegar.
- **Anillos:** haz uno por uno, con `ring_number`; el 1 es el del parche.
- **Nota ideal:** f = 2.405 / (2π a) · √(T / σ). Un parche real suena más grave, porque mueve el aire; un cálculo aproximado da de 11 a 27 % menos. Afina de oído.
- **Carga:** con 3 kN/m en el parche, todos los tamaños quedan bajo 5 MPa, el límite a largo plazo que suponemos para plástico impreso. No es un valor medido.
- Lija el borde: tiene seis caras planas, y una arista corta la piel.

## En français

Le fût d'un tambour, avec le bord où repose la peau : droit, conique ou en gobelet, d'une pièce, en douelles collées côte à côte ou en anneaux empilés. **Ni construit ni joué.** Les notes et les contraintes sont calculées, et les tailles sont des points de départ, pas les mesures d'un instrument.

- La peau repose à z = 0 et le fût descend. `head_diameter` est l'extérieur du fût ; la peau vibre à l'intérieur du bord, au rayon a = `head_diameter` / 2 − `crest_offset`.
- **Douelles :** en bois, rabotez chaque côté à 180° / `stave_count`, collez, puis tournez. Les trous se percent après le collage.
- **Anneaux :** faites-les un par un avec `ring_number` ; le 1 est celui de la peau.
- **Note idéale :** f = 2,405 / (2π a) · √(T / σ). Une vraie peau sonne plus grave, car elle déplace l'air ; un calcul approché donne 11 à 27 % de moins. Accordez à l'oreille.
- **Charge :** à 3 kN/m dans la peau, toutes les tailles restent sous 5 MPa, la limite à long terme que nous supposons pour le plastique imprimé. Ce n'est pas une valeur mesurée.
- Poncez le bord : il a six facettes, et une arête coupe la peau.

## Em português

O casco de um tambor, com a borda em que a pele se apoia: reto, cônico ou em taça, numa peça, em aduelas coladas lado a lado ou em anéis empilhados. **Não foi construído nem tocado.** As notas e as tensões são calculadas, e os tamanhos são pontos de partida, não medidas de um instrumento.

- A pele se apoia em z = 0 e o casco desce. `head_diameter` é o exterior do casco; a pele vibra dentro da borda, com raio a = `head_diameter` / 2 − `crest_offset`.
- **Aduelas:** em madeira, aplaine cada lado a 180° / `stave_count`, cole e depois torneie. Os furos são feitos depois de colar.
- **Anéis:** faça um por um com `ring_number`; o 1 é o da pele.
- **Nota ideal:** f = 2,405 / (2π a) · √(T / σ). Uma pele real soa mais grave, porque move o ar; um cálculo aproximado dá de 11 a 27 % a menos. Afine de ouvido.
- **Carga:** com 3 kN/m na pele, todos os tamanhos ficam abaixo de 5 MPa, o limite de longo prazo que supomos para plástico impresso. Não é um valor medido.
- Lixe a borda: ela tem seis faces planas, e uma aresta corta a pele.
