# Cuckoo Works

How a clock says cuckoo. A wheel with pins on both faces lifts two bellows, one a little after the other; each lid falls by its own weight and blows into its own whistle, and the second whistle is cut a third lower than the first. An arm swings the bird out of its little door and back.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `high_pipe` | Sings first; the board on top is the floor of its bellows |
| `low_pipe` | Longer, so it sings lower |
| `bellows_lid` | Lifted at its nose, it falls by its weight |
| `bellows_skin` | Thin and folded, between lid and floor |
| `call_wheel` | The back pins let go a little after the front ones |
| `call_lever` | One for each face of the wheel |
| `push_rod` | Carries the lift up to a lid |
| `cuckoo_bird` | Stands on a peg |
| `bird_arm` | Swings a quarter turn |
| `bird_door` | Opened from inside |
| `door_frame` | Carries the pegs of door and arm |

The frame: millimetres, the call wheel's axis along z at the origin, y upward, the pipes hanging down to the right. The bellows of the first note is in front, the other behind. Lid and skin are drawn open, lever and rod at rest. The bird stands to the left behind its closed door, which faces +z.

## How the parts go together

**The call.** The wheel turns anticlockwise. A front pin lifts the first lever, its rod pushes the lid up, and the bellows drinks air through a small valve flap in the floor. The pin lets go, the lid falls and the air leaves through the slit of the whistle. A moment later a back pin does the same with the second bellows. One pair of pins makes one *cuckoo*, so a full turn calls as many times as there are pins on a face. Between two calls both lids are down, and there the wheel stops.

**The pitch.** The pipes are closed below, so the sound is four times as long as the air inside: 343 000 divided by four times the note, less a little for the mouth. Leave the bottom loose and slide it to tune. The real note also depends on the mouth and the wind.

**The skin** is thin leather, tissue or silicone, glued to the edges of floor and lid; the printed one shows its shape. Weigh the lid until the note is steady.

**The bird** stands on its peg on the arm. The arm turns on the inner peg of the frame, the door on the outer one; a loop of wire from the arm to the door opens it ahead of the bird. The hour is counted by `striking-works`, which also turns the wheel.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `high_note` | 700 | 400–1200 mm | First note: in hertz; the pipe is cut to it |
| `third` | 4 | 3–5 | Fall: semitones from the first note to the second |
| `bore` | 16 | 8–30 mm | Bore: inner width of the pipes |
| `wall` | 2.4 | 1.2–5 mm | Walls: of pipes and bellows |
| `wheel_dia` | 56 | 30–120 mm | Call wheel: levers and bellows follow it |
| `pins` | 4 | 3–5 | Pins: on each face; one pair for each call |
| `bird` | 36 | 20–90 mm | Bird: its length; arm, door and frame follow it |
| `thickness` | 3 | 1.6–6 mm | Thickness: of wheel, levers and door |
| `post_dia` | 3 | 1.5–8 mm | Posts: what the parts turn on |
| `play` | 0.2 | 0.1–0.5 mm | Play: of the posts |

## Reproduction

```sh
y4d-spec check ./cuckoo-works --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

Cómo dice cucú un reloj. Una rueda con pernos en sus dos caras levanta dos fuelles, uno poco después del otro; cada tapa cae por su peso y sopla en su propio silbato, y el segundo está cortado una tercera más grave que el primero. Un brazo saca al pájaro por su puertita y lo regresa.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `high_pipe` | Canta primero; la tabla de arriba es el piso de su fuelle |
| `low_pipe` | Más largo, por eso canta más grave |
| `bellows_lid` | Se levanta por la nariz y cae por su peso |
| `bellows_skin` | Delgada y plegada, entre la tapa y el piso |
| `call_wheel` | Los pernos de atrás sueltan un poco después que los de adelante |
| `call_lever` | Una por cada cara de la rueda |
| `push_rod` | Lleva el empuje hasta la tapa |
| `cuckoo_bird` | Se para en una clavija |
| `bird_arm` | Gira un cuarto de vuelta |
| `bird_door` | Se abre desde adentro |
| `door_frame` | Lleva las clavijas de la puerta y del brazo |

El marco: milímetros, el eje de la rueda del canto a lo largo de z en el origen, y hacia arriba, los tubos cuelgan a la derecha. El fuelle de la primera nota está adelante, el otro atrás. La tapa y la piel se dibujan abiertas, la palanca y la varilla en reposo. El pájaro está a la izquierda, tras su puerta cerrada, que mira hacia +z.

### Cómo van juntas las piezas

**El canto.** La rueda gira contra el reloj. Un perno del frente levanta la primera palanca, su varilla empuja la tapa, y el fuelle toma aire por una válvula pequeña en el piso. El perno suelta, la tapa cae y el aire sale por la ranura del silbato. Un momento después un perno de atrás hace lo mismo con el segundo fuelle. Un par de pernos hace un *cucú*, así que una vuelta canta tantas veces como pernos hay en una cara. Entre un canto y otro las dos tapas están abajo, y ahí se detiene la rueda.

**El tono.** Los tubos están cerrados abajo, así que el sonido es cuatro veces más largo que el aire de adentro: 343 000 entre cuatro veces la nota, menos un poco por la boca. Se deja suelto el fondo y se desliza para afinar. La nota real depende también de la boca y del soplo.

**La piel** es cuero delgado, papel de seda o silicón, pegado a las orillas del piso y de la tapa; la impresa muestra su forma. Se le pone peso a la tapa hasta que la nota sea pareja.

**El pájaro** se para en su clavija sobre el brazo. El brazo gira en la clavija interior del marco, la puerta en la exterior; un lazo de alambre del brazo a la puerta la abre antes de que pase el pájaro. Las horas las cuenta `striking-works`, que también mueve la rueda.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `high_note` | 700 | 400–1200 mm | Primera nota: en hercios; el tubo se corta a esa nota |
| `third` | 4 | 3–5 | Caída: semitonos de la primera nota a la segunda |
| `bore` | 16 | 8–30 mm | Hueco: ancho interior de los tubos |
| `wall` | 2.4 | 1.2–5 mm | Paredes: de tubos y fuelles |
| `wheel_dia` | 56 | 30–120 mm | Rueda del canto: las palancas y los fuelles la siguen |
| `pins` | 4 | 3–5 | Pernos: en cada cara; un par por canto |
| `bird` | 36 | 20–90 mm | Pájaro: su largo; el brazo, la puerta y el marco lo siguen |
| `thickness` | 3 | 1.6–6 mm | Espesor: de la rueda, las palancas y la puerta |
| `post_dia` | 3 | 1.5–8 mm | Postes: donde giran las piezas |
| `play` | 0.2 | 0.1–0.5 mm | Juego: de los postes |
