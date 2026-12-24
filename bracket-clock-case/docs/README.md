# Bracket clock case

The box of a table clock with a spring: glazed doors before and behind, a domed top with a handle to carry it by, and four feet. Openings in the sides let the bell be heard.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `body` | Open before and behind, with a sill for the movement |
| `front_door` | Lifts off its hinges |
| `back_door` | The key goes in here |
| `door_glass` | Two alike |
| `top` | Bell-shaped, hollow underneath |
| `handle` | Swings on two pins |
| `handle_post` | Two hold the handle on the top |
| `foot` | Four, turned |

The frame: millimetres, +y up and +z toward the viewer, the middle of the dial at the origin with its front in the plane z = 0

## How the parts go together

**Putting it together.** Glue the feet under the body and the top on it. The posts go into the holes of the top from above, with the handle's ends between them. Movement and dial slide in from behind and are screwed to the sill.

**The doors** lift off: raise them until the pins are free. The glass lies in a rebate on the inner side of each frame; two drops of glue hold it.

**A pendulum** for a table clock is short and hangs behind the back plate, inside the case. When the clock is carried, tie it down.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `dial_wide` | 130 | 60–400 mm | Dial width: opening of the doors |
| `dial_high` | 150 | 60–520 mm | Dial height: opening of the doors |
| `front` | 18 | 8–70 mm | In front of the dial: room for the hands |
| `depth` | 90 | 30–320 mm | Behind the dial: room for the movement |
| `board` | 6 | 3–24 mm | Boards: thickness |
| `glass` | 2 | 1–6 mm | Glass: thickness |
| `top_high` | 44 | 14–200 mm | Top: its height |
| `bar_dia` | 7 | 3–24 mm | Handle: thickness of the bar |
| `foot_high` | 14 | 5–60 mm | Feet: height |
| `play` | 0.4 | 0.2–1 mm | Play: between pieces that come apart |

## Reproduction

```sh
y4d-spec check ./bracket-clock-case --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`, `clock_bars`, `clock_cases`).

## En español

La caja de un reloj de mesa con resorte: puertas con vidrio adelante y atrás, un remate curvo con un asa para llevarlo y cuatro patas. Las aberturas a los lados dejan oír la campana.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `body` | Abierto adelante y atrás, con un apoyo para la máquina |
| `front_door` | Se saca de sus bisagras hacia arriba |
| `back_door` | Por aquí entra la llave |
| `door_glass` | Dos iguales |
| `top` | En forma de campana, hueco por abajo |
| `handle` | Gira en dos pernos |
| `handle_post` | Dos sostienen el asa en el remate |
| `foot` | Cuatro, torneadas |

El marco: milímetros, +y hacia arriba y +z hacia quien mira, el centro de la carátula en el origen y su frente en el plano z = 0

### Cómo van juntas las piezas

**Armado.** Pega las patas bajo el cuerpo y el remate encima. Los postes van en los orificios del remate, desde arriba, con los extremos del asa entre ellos. La máquina y la carátula entran por atrás y se atornillan al apoyo.

**Las puertas** se quitan: levántalas hasta que los pernos queden libres. El vidrio descansa en un rebaje del lado interior de cada marco; lo sostienen dos gotas de pegamento.

**El péndulo** de un reloj de mesa es corto y cuelga detrás de la platina trasera, dentro de la caja. Para llevar el reloj hay que amarrarlo.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `dial_wide` | 130 | 60–400 mm | Ancho de la carátula: abertura de las puertas |
| `dial_high` | 150 | 60–520 mm | Alto de la carátula: abertura de las puertas |
| `front` | 18 | 8–70 mm | Frente a la carátula: espacio para las manecillas |
| `depth` | 90 | 30–320 mm | Detrás de la carátula: espacio para la máquina |
| `board` | 6 | 3–24 mm | Tablas: espesor |
| `glass` | 2 | 1–6 mm | Vidrio: espesor |
| `top_high` | 44 | 14–200 mm | Remate: su altura |
| `bar_dia` | 7 | 3–24 mm | Asa: grosor de la barra |
| `foot_high` | 14 | 5–60 mm | Patas: altura |
| `play` | 0.4 | 0.2–1 mm | Juego: entre piezas que se separan |
