# Watch case

The body of a watch, round or rectangular, that keeps water out: a middle with lugs, a glass on a gasket, a back that screws in or is held by four screws, and the rings that seal it. It takes the dial from behind, against a ledge, with room above for the hands and below for the movement.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how much water it keeps out.

| Mode | What it is |
| --- | --- |
| `round_case` | With lugs, a thread for the back and holes for crown, buttons and valve |
| `screw_back` | Six notches for the key |
| `back_seal` | Lies in the back's groove |
| `round_glass` | Pressed into its gasket |
| `glass_seal` | Under and around the glass |
| `square_case` | For a digital watch, with four buttons |
| `square_back` | Four screws, one gasket |
| `square_seal` | Runs inside the screws |
| `square_glass` | Cemented into its recess |
| `spring_bar` | Holds the strap between the lugs |

The frame: millimetres, +z toward the viewer, the dial's underside in the plane z = 0 with its middle at the origin, twelve o'clock on +y, the crown on +x

## How the parts go together

**Closing it.** The glass goes into its gasket and both are pressed into the case from the front. Dial and movement go in from behind until the dial meets the ledge; a ring from `movement-holder`, or a printed spacer, keeps them there. Grease the back's gasket, lay it in the groove and screw the back home.

**Where water is stopped.** At three places: under the glass, under the back and at the stem. A gasket is drawn at its squeezed height; make it a tenth thicker. The crown, the buttons and the helium valve have their own in `watch-seals`.

**The back** has a real thread, drawn as a ridge on each wall. Print it standing and turn it in by hand first.

**A rotating bezel.** The `case_seat` of `watch-bezel` is cemented on the front; choose its sizes so that its opening clears the glass.

**This is a model** at about ten times life size. It keeps out splashes at best and is no dive watch.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `case_dia` | 172 | 80–420 mm | Diameter: without lugs and crown |
| `dial_dia` | 120 | 50–320 mm | Dial: its diameter |
| `square_wide` | 150 | 70–320 mm | Width: from nine to three |
| `square_long` | 176 | 70–320 mm | Length: from twelve to six, without lugs |
| `below` | 44 | 16–140 mm | Under the dial: for the movement |
| `above` | 14 | 4–50 mm | Over the dial: for the hands |
| `dial_thick` | 2.8 | 1–8 mm | Dial thickness: with its raised marks, which rest on a ledge |
| `stem_down` | 18 | 6–80 mm | Stem: its axis, below the dial |
| `tube_dia` | 14 | 4–36 mm | Crown tube: hole in the case |
| `button_dia` | 8 | 3–24 mm | Buttons: hole in the case |
| `buttons` | 0 | 0–1 | Chronograph buttons: 1 drills two beside the crown |
| `valve_dia` | 0 | 0–36 mm | Helium valve: hole opposite the crown, 0 for none |
| `pitch` | 4 | 2–10 mm | Thread: advance of the back in one turn |
| `glass` | 6 | 2–16 mm | Glass: thickness |
| `seal` | 2.4 | 1.2–6 mm | Gaskets: thickness |
| `back` | 5 | 2.5–14 mm | Back: thickness |
| `screw_dia` | 3 | 1.5–8 mm | Screws: of the rectangular back |
| `play` | 0.25 | 0.1–0.6 mm | Play: between parts that slide or turn |
| `strap_width` | 88 | 30–240 mm | Strap width: between the lugs |
| `lug` | 12 | 4–36 mm | Lugs: thickness |
| `bar_dia` | 6 | 2–16 mm | Spring bar: diameter |

## Reproduction

```sh
y4d-spec check ./watch-case --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`, `clock_bars`, `clock_cases`).

## En español

El cuerpo de un reloj de pulso, redondo o rectangular, que no deja entrar el agua: una carrura con asas, un cristal sobre su junta, un fondo que se enrosca o va con cuatro tornillos, y los aros que lo sellan. Recibe la carátula por atrás, contra una cornisa, con espacio arriba para las manecillas y abajo para la máquina.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre cuánta agua detiene.

| Modo | Qué es |
| --- | --- |
| `round_case` | Con asas, rosca para el fondo y orificios para corona, pulsadores y válvula |
| `screw_back` | Seis muescas para la llave |
| `back_seal` | Va en la ranura del fondo |
| `round_glass` | Entra a presión en su junta |
| `glass_seal` | Debajo y alrededor del cristal |
| `square_case` | Para un reloj digital, con cuatro pulsadores |
| `square_back` | Cuatro tornillos y una junta |
| `square_seal` | Pasa por dentro de los tornillos |
| `square_glass` | Se pega en su hueco |
| `spring_bar` | Sujeta la correa entre las asas |

El marco: milímetros, +z hacia quien mira, el revés de la carátula en el plano z = 0 con su centro en el origen, las doce hacia +y, la corona hacia +x

### Cómo van juntas las piezas

**Para cerrarla.** El cristal entra en su junta y los dos van a presión en la caja por el frente. La carátula y la máquina entran por atrás hasta que la carátula toca la cornisa; un aro de `movement-holder`, o un separador impreso, los mantiene ahí. Engrasa la junta del fondo, ponla en su ranura y enrosca el fondo hasta el tope.

**Dónde se detiene el agua.** En tres lugares: bajo el cristal, bajo el fondo y en la tija. Cada junta está dibujada ya apretada; hazla un décimo más gruesa. La corona, los pulsadores y la válvula de helio tienen las suyas en `watch-seals`.

**El fondo** tiene una rosca de verdad, dibujada como un filete en cada pared. Imprímelo de pie y primero enróscalo a mano.

**Un bisel giratorio.** El `case_seat` de `watch-bezel` se pega al frente; elige sus medidas para que su abertura libre el cristal.

**Es un modelo** de unas diez veces el tamaño real. Cuando mucho aguanta salpicaduras y no es un reloj de buceo.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `case_dia` | 172 | 80–420 mm | Diámetro: sin asas ni corona |
| `dial_dia` | 120 | 50–320 mm | Carátula: su diámetro |
| `square_wide` | 150 | 70–320 mm | Ancho: de las nueve a las tres |
| `square_long` | 176 | 70–320 mm | Largo: de las doce a las seis, sin asas |
| `below` | 44 | 16–140 mm | Bajo la carátula: para la máquina |
| `above` | 14 | 4–50 mm | Sobre la carátula: para las manecillas |
| `dial_thick` | 2.8 | 1–8 mm | Espesor de la carátula: con sus marcas en relieve, que descansan en una cornisa |
| `stem_down` | 18 | 6–80 mm | Tija: su eje, bajo la carátula |
| `tube_dia` | 14 | 4–36 mm | Tubo de la corona: orificio en la caja |
| `button_dia` | 8 | 3–24 mm | Pulsadores: orificio en la caja |
| `buttons` | 0 | 0–1 | Pulsadores de cronógrafo: 1 perfora dos junto a la corona |
| `valve_dia` | 0 | 0–36 mm | Válvula de helio: orificio frente a la corona, 0 para no ponerlo |
| `pitch` | 4 | 2–10 mm | Rosca: avance del fondo en una vuelta |
| `glass` | 6 | 2–16 mm | Cristal: espesor |
| `seal` | 2.4 | 1.2–6 mm | Juntas: espesor |
| `back` | 5 | 2.5–14 mm | Fondo: espesor |
| `screw_dia` | 3 | 1.5–8 mm | Tornillos: del fondo rectangular |
| `play` | 0.25 | 0.1–0.6 mm | Juego: entre piezas que deslizan o giran |
| `strap_width` | 88 | 30–240 mm | Ancho de la correa: entre las asas |
| `lug` | 12 | 4–36 mm | Asas: espesor |
| `bar_dia` | 6 | 2–16 mm | Pasador: diámetro |
