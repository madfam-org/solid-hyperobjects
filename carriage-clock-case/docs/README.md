# Carriage clock case

A small brass case with glass on every side, made to travel: a moulded base, four posts with grooves for the panes, a top with a window over the escapement, a door behind for the key, and a handle that folds down.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `base` | Moulded, with four sockets and a groove along three sides |
| `top_frame` | The same sockets upside down, and a window |
| `corner_post` | Four alike, with two grooves each |
| `front_glass` | Before the dial |
| `side_glass` | Two alike |
| `top_glass` | Over the escapement |
| `rear_door` | Turns on two pins held by base and top |
| `handle` | Folds down behind |
| `handle_screw` | One at each side |

The frame: millimetres, +y up and +z toward the viewer, the middle of the case's height and width at the origin, the dial's front in the plane z = 0

## How the parts go together

**Putting it together.** Stand the four posts in the base with their grooves toward each other. Slide the front and side panes down the grooves. Set the door's lower pin in its hole at the back, then press on the top, which takes the posts, the panes and the door's upper pin at once. The top pane lies in its rebate.

**Holding it.** In the original, screws come up through the base into the posts. Drill the sockets through and tap the posts if you want that; glue does it too.

**The movement** stands on the base, with its escapement on a platform on top, under the window. The arbor there is turned through a right angle by a `contrate-wheel`.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `wide` | 96 | 40–260 mm | Width: across the posts |
| `high` | 124 | 50–340 mm | Height: between base and top |
| `deep` | 84 | 36–240 mm | Depth: across the posts |
| `front` | 16 | 6–50 mm | In front of the dial: room for the hands, from the case's front |
| `post` | 9 | 4–24 mm | Posts: square |
| `base_high` | 15 | 6–50 mm | Base: height |
| `top_high` | 11 | 5–40 mm | Top: height |
| `bar` | 5 | 2–16 mm | Handle: thickness |
| `glass` | 2 | 1–5 mm | Glass: thickness |
| `play` | 0.3 | 0.1–0.8 mm | Play: of panes, posts and door |

## Reproduction

```sh
y4d-spec check ./carriage-clock-case --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`, `clock_bars`, `clock_cases`).

## En español

Una caja pequeña de latón con vidrio por todos lados, hecha para viajar: una base moldurada, cuatro postes con ranuras para los vidrios, una tapa con una ventana sobre el escape, una puerta atrás para la llave y un asa que se abate.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `base` | Moldurada, con cuatro cajas y una ranura por tres lados |
| `top_frame` | Las mismas cajas al revés, y una ventana |
| `corner_post` | Cuatro iguales, con dos ranuras cada uno |
| `front_glass` | Delante de la carátula |
| `side_glass` | Dos iguales |
| `top_glass` | Sobre el escape |
| `rear_door` | Gira en dos pernos sostenidos por la base y la tapa |
| `handle` | Se abate hacia atrás |
| `handle_screw` | Uno a cada lado |

El marco: milímetros, +y hacia arriba y +z hacia quien mira, el centro de la altura y del ancho de la caja en el origen, el frente de la carátula en el plano z = 0

### Cómo van juntas las piezas

**Armado.** Pon los cuatro postes en la base con las ranuras viéndose entre sí. Desliza el vidrio delantero y los laterales por las ranuras. Mete el perno inferior de la puerta en su orificio de atrás y luego presiona la tapa, que recibe a la vez los postes, los vidrios y el perno superior de la puerta. El vidrio de arriba descansa en su rebaje.

**Sujeción.** En el original, unos tornillos suben por la base hasta los postes. Si lo quieres así, perfora las cajas y machuela los postes; con pegamento también queda.

**La máquina** va sobre la base, con el escape en una plataforma arriba, bajo la ventana. Una `contrate-wheel` hace girar en ángulo recto el eje que llega ahí.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `wide` | 96 | 40–260 mm | Ancho: de poste a poste, por fuera |
| `high` | 124 | 50–340 mm | Alto: entre la base y la tapa |
| `deep` | 84 | 36–240 mm | Fondo: de poste a poste, por fuera |
| `front` | 16 | 6–50 mm | Frente a la carátula: espacio para las manecillas, desde el frente de la caja |
| `post` | 9 | 4–24 mm | Postes: cuadrados |
| `base_high` | 15 | 6–50 mm | Base: altura |
| `top_high` | 11 | 5–40 mm | Tapa: altura |
| `bar` | 5 | 2–16 mm | Asa: grosor |
| `glass` | 2 | 1–5 mm | Vidrio: espesor |
| `play` | 0.3 | 0.1–0.8 mm | Juego: de vidrios, postes y puerta |
