# Chronograph Works

What starts, stops and clears a stopwatch hand. A wheel with columns, or a cam with three lobes, tells three levers what to do: one brings a wheel into mesh, one holds the hand still, and one strikes the two heart-shaped pieces, which turn to zero from wherever they stand. A finger counts the minutes on a star.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `chrono_wheel` | Carries the stopwatch hand, its heart and the finger for the minutes |
| `minute_wheel` | Thirty points and a heart of its own |
| `minute_jumper` | Holds the star between two minutes |
| `clutch_wheel` | Two alike: one turns with the movement, one joins it to the seconds wheel |
| `clutch_lever` | Swings the second clutch wheel into mesh |
| `brake_lever` | Rests on the seconds wheel when it is stopped |
| `reset_hammer` | One flat face for each heart |
| `column_wheel` | Six columns on a wheel of twelve points, or a cam with three lobes |
| `column_jumper` | Holds it at every step |
| `push_lever` | The button pushes its end |
| `flyback_slide` | One press lifts the clutch and then the hammer, so the hand jumps to zero and sets off again |
| `push_pawl` | Hangs on that lever and pushes one point |

The frame: millimetres, +z toward the viewer, the seconds wheel's axis at the origin and its lower face on z = 0. Every part is drawn at zero: stopped and cleared, the clutch out, the brake on and the hammer on the hearts. The switch stands at the upper right, the minutes at the left.

## How the parts go together

Print the clutch wheel twice. The first one goes on the movement and never stops, and the clutch lever swings about its post, so the second one never leaves it.

**Start.** The button turns the switch by one step. A column comes under the hammer, another pushes the brake off the wheel, and the clutch lever drops into the gap between two columns: its wheel comes into mesh and the hand sets off.

**Stop.** One more step. A column lifts the clutch, and the brake drops into a gap.

**Zero.** The second button presses the hammer. Its two flat faces turn the hearts until each lies on its flat foot. The edge of each heart is drawn so that the hammer pulls on it with the same leverage all the way. While the hand is running a column stands under the hammer, so it cannot fall.

**Columns or cam.** Both give the levers the same orders. The column wheel always turns the same way, and is harder to make. The cam goes to and fro, one ear for each direction. Set the switch to see either.

**Flyback.** Set it, and the second button works while the hand is running. It pushes the slide: the upper shelf lifts the clutch lever by its pin, and only then does the lower shelf reach the hammer. Let go and the hand is off again from zero.

**The springs.** Clutch and brake each need a light spring that pulls them toward the switch, and the hammer needs one that keeps it off the hearts until the button presses it. Rubber bands will do.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `wheel_dia` | 90 | 70–200 mm | Seconds wheel: its outside; everything else follows it |
| `teeth` | 100 | 90–160 | Teeth: of the seconds wheel |
| `minutes` | 30 | 24–36 | Minutes: points of the star |
| `flyback` | 0 | 0–1 | Flyback: 1 leaves the columns out of the hammer's way and gives the clutch lever a pin for the slide |
| `cam_type` | 0 | 0–1 | Switch: 0 column wheel, 1 cam |
| `thickness` | 3 | 1.6–8 mm | Thickness: of wheels and levers |
| `gap` | 0.6 | 0.3–2 mm | Between levels: room between one part and the next |
| `post_dia` | 3 | 1.5–8 mm | Posts: what wheels and levers turn on |
| `play` | 0.2 | 0.1–0.5 mm | Play: of posts and faces |

## Reproduction

```sh
y4d-spec check ./chronograph-works --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`, `clock_jumps`).

## En español

Lo que arranca, detiene y pone en cero la aguja de un cronómetro. Una rueda de pilares, o una leva de tres lóbulos, manda a tres palancas: una acerca una rueda hasta que engrana, otra frena la aguja, y otra golpea las dos piezas en forma de corazón, que giran a cero desde donde estén. Un dedo cuenta los minutos en una estrella.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `chrono_wheel` | Lleva la aguja del cronómetro, su corazón y el dedo de los minutos |
| `minute_wheel` | Treinta puntas y su propio corazón |
| `minute_jumper` | Sujeta la estrella entre un minuto y otro |
| `clutch_wheel` | Dos iguales: una gira con el movimiento y la otra la une a la rueda de los segundos |
| `clutch_lever` | Lleva la segunda rueda del embrague hasta que engrana |
| `brake_lever` | Se apoya en la rueda de los segundos cuando está detenida |
| `reset_hammer` | Una cara plana para cada corazón |
| `column_wheel` | Seis pilares sobre una rueda de doce puntas, o una leva con tres lóbulos |
| `column_jumper` | La sujeta en cada paso |
| `push_lever` | El botón empuja su punta |
| `flyback_slide` | Una sola presión levanta el embrague y luego el martillo, así la aguja salta a cero y vuelve a salir |
| `push_pawl` | Cuelga de esa palanca y empuja una punta |

El marco: milímetros, +z hacia quien mira, el eje de la rueda de los segundos en el origen y su cara de abajo en z = 0. Cada pieza está dibujada en cero: detenido y borrado, el embrague afuera, el freno puesto y el martillo sobre los corazones. El mando está arriba a la derecha, los minutos a la izquierda.

### Cómo van juntas las piezas

Imprime dos veces la rueda del embrague. La primera va en el movimiento y nunca se detiene, y la palanca del embrague gira en su mismo poste, así que la segunda nunca la suelta.

**Arrancar.** El botón gira el mando un paso. Un pilar se pone bajo el martillo, otro aparta el freno de la rueda, y la palanca del embrague cae en el hueco entre dos pilares: su rueda engrana y la aguja sale.

**Detener.** Un paso más. Un pilar levanta el embrague, y el freno cae en un hueco.

**A cero.** El segundo botón aprieta el martillo. Sus dos caras planas giran los corazones hasta que cada uno descansa en su pie plano. El borde de cada corazón está dibujado para que el martillo tire de él con la misma palanca en todo el camino. Mientras la aguja corre hay un pilar bajo el martillo, así que no puede caer.

**Pilares o leva.** Los dos dan las mismas órdenes a las palancas. La rueda de pilares gira siempre en el mismo sentido y es más difícil de hacer. La leva va y viene, con una oreja para cada sentido. Cambia el mando para ver una u otra.

**Retorno al vuelo.** Actívalo, y el segundo botón funciona mientras la aguja corre. Empuja la corredera: el estante de arriba levanta por su perno la palanca del embrague, y sólo después el estante de abajo alcanza al martillo. Al soltar, la aguja ya va otra vez desde cero.

**Los resortes.** El embrague y el freno necesitan cada uno un resorte suave que los jale hacia el mando, y el martillo uno que lo aparte de los corazones hasta que el botón lo aprieta. Sirven unas ligas.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `wheel_dia` | 90 | 70–200 mm | Rueda de los segundos: su diámetro exterior; lo demás lo sigue |
| `teeth` | 100 | 90–160 | Dientes: de la rueda de los segundos |
| `minutes` | 30 | 24–36 | Minutos: puntas de la estrella |
| `flyback` | 0 | 0–1 | Retorno al vuelo: 1 quita los pilares del camino del martillo y le pone a la palanca del embrague un perno para la corredera |
| `cam_type` | 0 | 0–1 | Mando: 0 rueda de pilares, 1 leva |
| `thickness` | 3 | 1.6–8 mm | Espesor: de ruedas y palancas |
| `gap` | 0.6 | 0.3–2 mm | Entre niveles: espacio entre una pieza y la siguiente |
| `post_dia` | 3 | 1.5–8 mm | Postes: donde giran ruedas y palancas |
| `play` | 0.2 | 0.1–0.5 mm | Juego: de postes y caras |
