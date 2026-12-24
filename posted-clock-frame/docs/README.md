# Posted clock frame

The open frame of the oldest clocks: four corner posts between two plates, with upright bars in the middle that carry the wheels. With turned posts, a bell on top and pierced frets it is a lantern clock; with plain posts, a church clock.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `corner_post` | Turned or plain, with a pin at each end |
| `end_plate` | Two alike, above and below, slotted for the bars |
| `upright_bar` | Three alike: front, middle and back, with the wheels' holes |
| `bar_wedge` | Holds a bar's upper end |
| `foot` | Four, under the lower plate |
| `finial` | Four, over the upper plate |
| `bell_arch` | Two crossed, from finial to finial |
| `fret` | Pierced, between two finials |
| `side_door` | Turns on two pins between the plates |

The frame: millimetres, +y up and +z toward the viewer, the middle of the frame at the origin, the wheels' arbors along z

## How the parts go together

**Putting it together.** Push the posts' pins through the corners of the lower plate and turn a foot on to each. Stand the three bars in their slots. Lower the upper plate over posts and bars, turn on the finials, and press a wedge through each bar where it comes out on top.

**Two trains.** The space before the middle bar takes the going train, the space behind it the striking train. Drill the holes where your wheels want them; the row given here is a start.

**Taking out a wheel.** Pull one wedge, lift that bar a little and tip it: the wheels behind it come free, and the rest stays where it is.

**On top.** The two arches cross over the bell and end on the finials, the upper one on washers a little thicker than the strip; the bell of `striking-works` hangs from their middle. The frets stand between the finials and hide it.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `wide` | 110 | 50–600 mm | Width: between the posts' axes |
| `deep` | 110 | 50–600 mm | Depth: between the posts' axes |
| `high` | 130 | 60–700 mm | Height: between the plates |
| `turned_posts` | 1 | 0–1 | Turned: 1 for a lantern clock, 0 plain for a tower |
| `post_dia` | 14 | 6–80 mm | Post: diameter |
| `foot_high` | 18 | 6–100 mm | Feet: height |
| `finial_high` | 34 | 12–180 mm | Finials: height |
| `plate` | 5 | 2–30 mm | Plates: thickness |
| `bar` | 14 | 6–80 mm | Bars: width |
| `pivots` | 3 | 1–6 | Holes: in each bar |
| `pivot_dia` | 3 | 1–16 mm | Hole size: for the pivots |
| `spread` | 40 | 12–260 mm | Between holes: upward |
| `bell_high` | 62 | 16–400 mm | Room for the bell: over the finials |
| `play` | 0.3 | 0.1–1 mm | Play: of tenons and pins |

## Reproduction

```sh
y4d-spec check ./posted-clock-frame --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`, `clock_bars`, `clock_cases`).

## En español

El armazón abierto de los relojes más antiguos: cuatro postes entre dos placas, con barras verticales en medio que llevan las ruedas. Con postes torneados, una campana arriba y crestas caladas es un reloj de linterna; con postes lisos, uno de iglesia.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `corner_post` | Torneado o liso, con un perno en cada extremo |
| `end_plate` | Dos iguales, arriba y abajo, con ranuras para las barras |
| `upright_bar` | Tres iguales: delantera, central y trasera, con los orificios de las ruedas |
| `bar_wedge` | Sujeta el extremo superior de una barra |
| `foot` | Cuatro, bajo la placa inferior |
| `finial` | Cuatro, sobre la placa superior |
| `bell_arch` | Dos cruzados, de remate a remate |
| `fret` | Calada, entre dos remates |
| `side_door` | Gira en dos pernos entre las placas |

El marco: milímetros, +y hacia arriba y +z hacia quien mira, el centro del armazón en el origen, los ejes de las ruedas a lo largo de z

### Cómo van juntas las piezas

**Armado.** Mete los pernos de los postes por las esquinas de la placa inferior y pon una pata en cada uno. Para las tres barras en sus ranuras. Baja la placa superior sobre postes y barras, pon los remates y mete una cuña en cada barra donde sale por arriba.

**Dos rodajes.** El espacio delante de la barra central es para el rodaje de marcha; el de atrás, para el de sonería. Perfora donde tus ruedas lo pidan; la fila que viene aquí es un comienzo.

**Para sacar una rueda.** Quita una cuña, levanta un poco esa barra e inclínala: las ruedas de atrás quedan libres y lo demás no se mueve.

**Arriba.** Los dos arcos se cruzan sobre la campana y terminan en los remates, el de arriba sobre arandelas un poco más gruesas que la cinta; la campana de `striking-works` cuelga de su centro. Las crestas van entre los remates y la esconden.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `wide` | 110 | 50–600 mm | Ancho: entre los ejes de los postes |
| `deep` | 110 | 50–600 mm | Fondo: entre los ejes de los postes |
| `high` | 130 | 60–700 mm | Alto: entre las placas |
| `turned_posts` | 1 | 0–1 | Torneados: 1 para un reloj de linterna, 0 lisos para una torre |
| `post_dia` | 14 | 6–80 mm | Poste: diámetro |
| `foot_high` | 18 | 6–100 mm | Patas: altura |
| `finial_high` | 34 | 12–180 mm | Remates: altura |
| `plate` | 5 | 2–30 mm | Placas: espesor |
| `bar` | 14 | 6–80 mm | Barras: ancho |
| `pivots` | 3 | 1–6 | Orificios: en cada barra |
| `pivot_dia` | 3 | 1–16 mm | Tamaño del orificio: para los pivotes |
| `spread` | 40 | 12–260 mm | Entre orificios: hacia arriba |
| `bell_high` | 62 | 16–400 mm | Espacio para la campana: sobre los remates |
| `play` | 0.3 | 0.1–1 mm | Juego: de espigas y pernos |
