# Big Date

A date in two large figures, each on a disc of its own. One wheel with thirty-one places turns a step a day. Thirty fingers on it move the units; four move the tens, on the 9th, the 19th, the 29th and the 31st. From the 31st to the 1st the units stay where they are.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `program_wheel` | Thirty fingers for the units, thirty-one points for the day, four fingers for the tens |
| `units_disc` | Ten points underneath, 0 to 9 on top |
| `tens_disc` | Eight points underneath, a blank, 1, 2 and 3 twice over |
| `units_jumper` | Holds the units disc |
| `tens_jumper` | Holds the tens disc |
| `program_jumper` | Holds the wheel from one midnight to the next |
| `day_finger` | Turns once in twenty-four hours |
| `date_window` | One window for both figures |

The frame: millimetres, +z toward the viewer, every part where it works, on the first of the month: the middle of the window over the origin, the units disc to the right of it and the tens disc to the left, the program wheel below both. The lowest layer lies on z = 0.

## How the parts go together

The eight parts share one frame and are drawn on the 1st, so they go together as they come.

**Three layers on one wheel.** The lowest has thirty fingers and one gap, and meets the ten points of the units disc. The middle one has thirty-one points; the day finger moves it and its spring holds it. The top one has four fingers, for the tens.

**Why it cannot slip.** The fingers stand on either side of a point at rest. Each one leaves the point just past the crest of the spring's nose, and the spring finishes the step. Where a finger is missing, the next one passes over the points without touching them.

**The first nine days** show one figure: the tens disc has a blank there.

**Setting it.** Turn the program wheel by hand, a day at a time, in the direction it runs. The two discs follow by themselves. If one is out of step, lift its spring and turn it alone.

Short months are the owner's work, as in any simple calendar: at the end of a month of thirty days the wheel needs one more push.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `disc_dia` | 62 | 30–180 mm | Discs: diameter of the two discs |
| `figure_size` | 13 | 5–46 mm | Figures: height of the figures |
| `relief` | 0.8 | 0.3–2 mm | Relief: of the figures |
| `gap` | 0.6 | 0.3–2 mm | Gap: between moving parts |
| `program_dia` | 80 | 36–240 mm | Program wheel: over its fingers |
| `day_reach` | 18 | 8–70 mm | Day finger: from its axis to its end |
| `thickness` | 2.5 | 1.2–6 mm | Thickness: of each layer |
| `bore` | 5 | 1.5–14 mm | Bores: every wheel turns on a post |
| `blade` | 1.2 | 0.6–3 mm | Blades: thickness of the springs |
| `screw_dia` | 3 | 1.5–6 mm | Screws: of springs and plate |

## Reproduction

```sh
y4d-spec check ./big-date --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`, `clock_jumps`, `clock_marks`).

## En español

La fecha en dos números grandes, cada uno en su propio disco. Una rueda de treinta y un lugares avanza un paso por día. Treinta dedos mueven las unidades; cuatro mueven las decenas, el 9, el 19, el 29 y el 31. Del 31 al 1 las unidades se quedan donde están.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `program_wheel` | Treinta dedos para las unidades, treinta y una puntas para el día, cuatro dedos para las decenas |
| `units_disc` | Diez puntas abajo, del 0 al 9 arriba |
| `tens_disc` | Ocho puntas abajo; un blanco, 1, 2 y 3, dos veces |
| `units_jumper` | Sujeta el disco de unidades |
| `tens_jumper` | Sujeta el disco de decenas |
| `program_jumper` | Sujeta la rueda de una medianoche a la otra |
| `day_finger` | Da una vuelta cada veinticuatro horas |
| `date_window` | Una sola ventana para los dos números |

El marco: milímetros, +z hacia quien mira, cada pieza donde trabaja, en el día primero: el centro de la ventana sobre el origen, el disco de unidades a su derecha y el de decenas a su izquierda, la rueda de programa abajo de los dos. La capa más baja descansa en z = 0.

### Cómo van juntas las piezas

Las ocho piezas comparten un marco y están dibujadas en el día 1, así que van juntas tal como salen.

**Tres capas en una rueda.** La de abajo tiene treinta dedos y un hueco, y encuentra las diez puntas del disco de unidades. La de en medio tiene treinta y una puntas; el dedo del día la mueve y su muelle la sujeta. La de arriba tiene cuatro dedos, para las decenas.

**Por qué no se salta.** Los dedos quedan a los dos lados de una punta en reposo. Cada uno suelta la punta apenas pasada la cresta de la nariz del muelle, y el muelle termina el paso. Donde falta un dedo, el siguiente pasa por encima de las puntas sin tocarlas.

**Los primeros nueve días** muestran un solo número: el disco de decenas tiene ahí un blanco.

**Cómo ponerla.** Gira la rueda de programa con la mano, un día a la vez, hacia donde camina. Los dos discos la siguen solos. Si uno perdió el paso, levanta su muelle y gíralo aparte.

Los meses cortos son tarea del dueño, como en cualquier calendario sencillo: al final de un mes de treinta días la rueda necesita un empujón más.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `disc_dia` | 62 | 30–180 mm | Discos: diámetro de los dos discos |
| `figure_size` | 13 | 5–46 mm | Números: altura de los números |
| `relief` | 0.8 | 0.3–2 mm | Relieve: de los números |
| `gap` | 0.6 | 0.3–2 mm | Holgura: entre piezas que se mueven |
| `program_dia` | 80 | 36–240 mm | Rueda de programa: sobre sus dedos |
| `day_reach` | 18 | 8–70 mm | Dedo del día: de su eje a su punta |
| `thickness` | 2.5 | 1.2–6 mm | Espesor: de cada capa |
| `bore` | 5 | 1.5–14 mm | Orificios: cada rueda gira sobre un poste |
| `blade` | 1.2 | 0.6–3 mm | Hojas: grueso de los muelles |
| `screw_dia` | 3 | 1.5–6 mm | Tornillos: de los muelles y de la placa |
