# Alarm Works

What wakes you. A nose on the hour wheel slides under a disc that you set by hand; when it finds the disc's window the wheel rises, a lever lets the hammer go, and a small escapement with nothing to slow it shakes the hammer to and fro until its spring runs down. With a buzzer disc and its cup for clocks that have no hammer.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `set_disc` | Turned by hand; its window marks the hour |
| `hour_ring` | Its nose slides under the disc until it finds the window |
| `release_lever` | Rocks on its axis and takes its stop out of the hammer's way |
| `alarm_wheel` | Pointed teeth that push two pins by turns |
| `alarm_hammer` | Two pins, an arm and a head |
| `buzzer_disc` | A thin plate with a crystal that bends it |
| `buzzer_cup` | The room of air that makes it loud |

The frame: millimetres, +z toward the viewer, the hour axis at the origin, every part drawn waiting: the nose against the disc, the stop beside the hammer. The hammer's post and the alarm wheel lie to the left. The buzzer stands on the origin by itself.

## How the parts go together

**Setting.** Turn the disc until its window stands at the hour you want; its tube carries the alarm hand. The hour ring sits on the hour wheel and turns with it, once in twelve hours, clockwise.

**The moment.** A light spring presses the lever, and the lever presses the ring against the disc. When the steep side of the nose clears the edge of the window, the ring jumps up. The far end of the lever goes down with its stop, and the hammer is free. The sloping side of the nose then climbs out by itself during the next hour or two, and the stop comes back.

**The hammer.** It is an escapement without a balance: the wheel pushes one pin out, which brings the other in, and so on, as fast as the parts can move. Give the alarm wheel its own spring, such as `mainspring-barrel`, and set a bell such as the one in `striking-works` beside the head.

**The buzzer.** The disc lies on the cup's step with its crystal inside; two wires leave through the small holes.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `disc_dia` | 40 | 24–120 mm | Setting disc: its diameter; the other parts follow it |
| `drop` | 1.8 | 0.8–5 mm | Nose: how far the hour ring rises when the hour comes |
| `teeth` | 15 | 11–21 | Teeth: of the alarm wheel |
| `hammer_len` | 44 | 20–160 mm | Hammer arm: from its post to its head |
| `buzzer_dia` | 20 | 9–50 mm | Buzzer: diameter of its plate |
| `thickness` | 2 | 1.2–6 mm | Thickness: of discs and levers |
| `gap` | 0.5 | 0.3–2 mm | Between levels: room between one part and the next |
| `post_dia` | 3 | 1.5–8 mm | Posts: what the parts turn on |
| `play` | 0.15 | 0.1–0.4 mm | Play: of the posts |

## Reproduction

```sh
y4d-spec check ./alarm-works --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

Lo que despierta. Una nariz en la rueda de las horas se desliza bajo un disco que se ajusta a mano; cuando encuentra la ventana del disco la rueda sube, una palanca suelta el martillo, y un escape pequeño que nada frena lo sacude de un lado a otro hasta que se acaba la cuerda. Con el disco zumbador y su copa para los relojes que no tienen martillo.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `set_disc` | Se gira a mano; su ventana marca la hora |
| `hour_ring` | Su nariz se desliza bajo el disco hasta que halla la ventana |
| `release_lever` | Se mece en su eje y quita su tope del camino del martillo |
| `alarm_wheel` | Dientes en punta que empujan dos pernos por turnos |
| `alarm_hammer` | Dos pernos, un brazo y una cabeza |
| `buzzer_disc` | Una placa delgada con un cristal que la dobla |
| `buzzer_cup` | El hueco de aire que la hace sonar fuerte |

El marco: milímetros, +z hacia quien mira, el eje de las horas en el origen, cada pieza dibujada en espera: la nariz contra el disco, el tope junto al martillo. El poste del martillo y la rueda del despertador quedan a la izquierda. El zumbador va solo, en el origen.

### Cómo van juntas las piezas

**Ajuste.** Se gira el disco hasta que su ventana queda en la hora deseada; su tubo lleva la manecilla del despertador. El anillo va sobre la rueda de las horas y gira con ella, una vuelta en doce horas, en el sentido del reloj.

**El momento.** Un resorte suave empuja la palanca, y la palanca aprieta el anillo contra el disco. Cuando el lado recto de la nariz libra la orilla de la ventana, el anillo salta hacia arriba. El otro extremo de la palanca baja con su tope, y el martillo queda libre. El lado inclinado de la nariz sale solo durante la siguiente hora o dos, y el tope regresa.

**El martillo.** Es un escape sin volante: la rueda empuja un perno hacia fuera, eso mete el otro, y así sigue, tan rápido como las piezas puedan moverse. La rueda del despertador lleva su propia cuerda, como `mainspring-barrel`; junto a la cabeza se pone una campana como la de `striking-works`.

**El zumbador.** El disco descansa en el escalón de la copa con su cristal hacia adentro; dos cables salen por los orificios pequeños.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `disc_dia` | 40 | 24–120 mm | Disco de ajuste: su diámetro; las otras piezas lo siguen |
| `drop` | 1.8 | 0.8–5 mm | Nariz: cuánto sube el anillo cuando llega la hora |
| `teeth` | 15 | 11–21 | Dientes: de la rueda del despertador |
| `hammer_len` | 44 | 20–160 mm | Brazo del martillo: del poste a la cabeza |
| `buzzer_dia` | 20 | 9–50 mm | Zumbador: diámetro de su placa |
| `thickness` | 2 | 1.2–6 mm | Espesor: de discos y palancas |
| `gap` | 0.5 | 0.3–2 mm | Entre niveles: espacio entre una pieza y la siguiente |
| `post_dia` | 3 | 1.5–8 mm | Postes: donde giran las piezas |
| `play` | 0.15 | 0.1–0.4 mm | Juego: de los postes |
