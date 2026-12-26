# Pocket watch case

A case for a watch carried on a chain: a middle that holds dial and movement, a pendant with its bow and crown, a bezel that snaps on over the glass, and two hinged covers. With the front cover it is a hunter; leave it off and it is open-faced.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `middle` | Holds the movement; hinges at one end, pendant at the other |
| `bow` | Swings in the pendant |
| `crown` | At the end of the pendant, on the stem |
| `bezel` | Snaps on over the glass |
| `glass` | Flat, held by the bezel |
| `front_cover` | For a hunter; leave it off for an open face |
| `back_cover` | Opens to show the movement |
| `hinge_pin` | Two alike |

The frame: millimetres, the dial's face at z = 0, +z toward the viewer, the pendant toward +y. The covers are drawn closed

## How the parts go together

**Putting it together.** Lay the movement in from the front until the dial rests on the ledge. Put the glass in the bezel and press the bezel over the neck: a bead clicks into a groove. Set each cover's outer knuckles beside the middle's and push a pin through. Spring the bow open and let its ends into the two dimples of the pendant.

**Hunter or open face.** In a hunter the crown is worn at three o'clock, opposite the hinge, so the dial is turned a quarter to match. In an open-faced watch it is at twelve. The case is the same.

**Keeping it shut.** The covers are held by nothing but their fit. Real ones have a steel spring in the middle, a tongue that hooks the cover's edge and lets go when the crown is pressed; glue a sliver of spring steel there if you build this one.

**Size.** The parts are drawn about two and a half times the size of a real pocket watch, so that they can be printed.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `dial_dia` | 120 | 40–300 mm | Dial: diameter |
| `dial_thick` | 2 | 1–6 mm | Dial thickness: it lies on the ledge |
| `above` | 10 | 5–30 mm | In front: from dial to glass, for the hands |
| `below` | 26 | 10–80 mm | Behind: from the dial's face to the back, for the movement |
| `band` | 18 | 10–50 mm | Middle: height between the covers |
| `wall` | 2 | 1–6 mm | Covers: thickness |
| `glass_thick` | 2 | 1–5 mm | Glass: thickness |
| `pendant_dia` | 14 | 6–40 mm | Pendant: diameter |
| `stem_dia` | 4 | 1.5–12 mm | Stem: diameter |
| `bow_dia` | 54 | 20–140 mm | Bow: outer diameter |
| `bow_thick` | 5 | 2–14 mm | Bow thickness: of its bar |
| `play` | 0.2 | 0.05–0.5 mm | Play: of hinges, stem and bezel |

## Reproduction

```sh
y4d-spec check ./pocket-watch-case --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`, `clock_drives`, `clock_bars`, `clock_cases`).

## En español

Una caja para un reloj que se lleva con cadena: un cuerpo que sostiene la carátula y la máquina, un pendiente con su argolla y su corona, un bisel que entra a presión sobre el vidrio y dos tapas con bisagra. Con la tapa delantera es un saboneta; sin ella queda de cara descubierta.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `middle` | Sostiene la máquina; bisagras en un extremo y pendiente en el otro |
| `bow` | Gira en el pendiente |
| `crown` | Al final del pendiente, sobre la tija |
| `bezel` | Entra a presión sobre el vidrio |
| `glass` | Plano, sujeto por el bisel |
| `front_cover` | Para un saboneta; sin ella queda descubierto |
| `back_cover` | Se abre para ver la máquina |
| `hinge_pin` | Dos iguales |

El marco: milímetros, la cara de la carátula en z = 0, +z hacia quien mira, el pendiente hacia +y. Las tapas se dibujan cerradas

### Cómo van juntas las piezas

**Armado.** Mete la máquina por delante hasta que la carátula se apoye en el escalón. Pon el vidrio en el bisel y aprieta el bisel sobre el cuello: un cordón entra en una ranura. Coloca los nudillos de cada tapa junto a los del cuerpo y pasa un perno. Abre un poco la argolla y deja que sus puntas entren en los dos huecos del pendiente.

**Saboneta o cara descubierta.** En un saboneta la corona se lleva a las tres, frente a la bisagra, así que la carátula se gira un cuarto. En uno descubierto está a las doce. La caja es la misma.

**Para que quede cerrada.** Las tapas se sostienen sólo por su ajuste. Las de verdad tienen un resorte de acero en el cuerpo, una lengüeta que engancha la orilla de la tapa y suelta cuando se aprieta la corona; pega ahí una tirita de acero de resorte si construyes ésta.

**Tamaño.** Las piezas se dibujan unas dos veces y media más grandes que un reloj de bolsillo de verdad, para que se puedan imprimir.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `dial_dia` | 120 | 40–300 mm | Carátula: diámetro |
| `dial_thick` | 2 | 1–6 mm | Espesor de la carátula: se apoya en el escalón |
| `above` | 10 | 5–30 mm | Al frente: de la carátula al vidrio, para las manecillas |
| `below` | 26 | 10–80 mm | Atrás: de la cara de la carátula al fondo, para la máquina |
| `band` | 18 | 10–50 mm | Cuerpo: altura entre las tapas |
| `wall` | 2 | 1–6 mm | Tapas: espesor |
| `glass_thick` | 2 | 1–5 mm | Vidrio: espesor |
| `pendant_dia` | 14 | 6–40 mm | Pendiente: diámetro |
| `stem_dia` | 4 | 1.5–12 mm | Tija: diámetro |
| `bow_dia` | 54 | 20–140 mm | Argolla: diámetro exterior |
| `bow_thick` | 5 | 2–14 mm | Grosor de la argolla: de su barra |
| `play` | 0.2 | 0.05–0.5 mm | Juego: de bisagras, tija y bisel |
