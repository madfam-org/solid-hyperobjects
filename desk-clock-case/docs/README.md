# Desk clock case

Cases for clocks that show their time in figures. A rounded box with a window, a row of buttons and a snooze bar on top holds a lit display or a flip clock; a low box with a row of round openings holds glowing tubes.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `shell` | Open behind; window, buttons and knob cut in |
| `window` | Glued in from inside |
| `back_plate` | With vents, a way out for the cable and four screws |
| `push_button` | Its flange keeps it in |
| `snooze_bar` | Wide, to be found in the dark |
| `set_knob` | For a flip clock, at the side |
| `tube_box` | Low, with one opening for each tube |
| `tube_floor` | Closes it from below |

The frame: millimetres, +y up and +z toward the viewer, the display's face in the plane z = 0 behind the middle of the window. The first button from the left is drawn. The tube box has its own origin on its upper face, in the middle of the row

## How the parts go together

**What goes in.** `segment-display` stands behind the window as it is; `flip-display` needs the deeper case and the knob, whose shaft turns its drums. The circuit board of `quartz-module` lies on the floor or stands behind.

**Buttons.** Drop buttons and bar in from below, through the inside, before the works; their flanges keep them from falling out, and small switches under them push them back up. The bar in front is the snooze: it is wide so that a sleepy hand finds it.

**The back** goes inside the case's edge and is held by four screws into the corner posts.

**The tube box.** Each `nixie-tube` passes its base through an opening and stands on the board beneath. Those tubes work at about 170 volts: keep the floor screwed on, and unplug the clock and wait before opening it.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `view_wide` | 130 | 30–400 mm | Window: width |
| `view_high` | 46 | 14–200 mm | Window height: seen from the front |
| `pane` | 2 | 0.8–5 mm | Pane: thickness |
| `border` | 16 | 10–60 mm | Border: round the window |
| `front` | 8 | 2–60 mm | In front: from the display to the window |
| `deep` | 60 | 20–240 mm | Behind: from the display to the back |
| `wall` | 2.5 | 1.4–8 mm | Walls: thickness |
| `buttons` | 4 | 1–8 | Buttons: in a row behind the bar |
| `press` | 2 | 0.5–5 mm | Travel: of buttons and bar |
| `tubes` | 4 | 1–8 | Tubes: in one row |
| `tube_dia` | 47 | 12–120 mm | Tube base: diameter |
| `box_high` | 34 | 14–120 mm | Box height: room for the circuit |
| `play` | 0.4 | 0.1–1 mm | Play: between pieces |

## Reproduction

```sh
y4d-spec check ./desk-clock-case --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`, `clock_drives`, `clock_bars`, `clock_cases`).

## En español

Cajas para relojes que muestran la hora en cifras. Una caja redondeada con ventana, una fila de botones y una barra para dormir un poco más, para una pantalla luminosa o un reloj de láminas; y una caja baja con una fila de aberturas redondas para tubos luminosos.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `shell` | Abierta atrás; con ventana, botones y perilla |
| `window` | Pegada por dentro |
| `back_plate` | Con ventilas, salida para el cable y cuatro tornillos |
| `push_button` | Su pestaña evita que se salga |
| `snooze_bar` | Ancha, para encontrarla a oscuras |
| `set_knob` | Para un reloj de láminas, al costado |
| `tube_box` | Baja, con una abertura por tubo |
| `tube_floor` | La cierra por abajo |

El marco: milímetros, +y hacia arriba y +z hacia quien mira, la cara de la pantalla en el plano z = 0 detrás del centro de la ventana. Se dibuja el primer botón desde la izquierda. La caja de tubos tiene su propio origen en su cara de arriba, a la mitad de la fila

### Cómo van juntas las piezas

**Lo que va adentro.** `segment-display` se para detrás de la ventana tal cual; `flip-display` pide la caja más honda y la perilla, cuyo eje mueve sus tambores. La placa de `quartz-module` va acostada en el piso o parada atrás.

**Botones.** Mete los botones y la barra por dentro, de abajo hacia arriba, antes que la máquina; sus pestañas evitan que se salgan, y unos interruptores pequeños debajo los empujan de vuelta. La barra de adelante es para dormir un poco más: es ancha para que la encuentre una mano adormilada.

**La tapa trasera** entra dentro de la orilla de la caja y la sujetan cuatro tornillos en los postes de las esquinas.

**La caja de tubos.** Cada `nixie-tube` pasa su base por una abertura y se apoya en la placa de abajo. Esos tubos trabajan con unos 170 voltios: deja atornillado el piso, y desconecta el reloj y espera antes de abrirlo.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `view_wide` | 130 | 30–400 mm | Ventana: ancho |
| `view_high` | 46 | 14–200 mm | Alto de la ventana: vista de frente |
| `pane` | 2 | 0.8–5 mm | Cristal: espesor |
| `border` | 16 | 10–60 mm | Borde: alrededor de la ventana |
| `front` | 8 | 2–60 mm | Al frente: de la pantalla a la ventana |
| `deep` | 60 | 20–240 mm | Atrás: de la pantalla al fondo |
| `wall` | 2.5 | 1.4–8 mm | Paredes: espesor |
| `buttons` | 4 | 1–8 | Botones: en fila detrás de la barra |
| `press` | 2 | 0.5–5 mm | Recorrido: de los botones y la barra |
| `tubes` | 4 | 1–8 | Tubos: en una fila |
| `tube_dia` | 47 | 12–120 mm | Base del tubo: diámetro |
| `box_high` | 34 | 14–120 mm | Alto de la caja: espacio para el circuito |
| `play` | 0.4 | 0.1–1 mm | Juego: entre piezas |
