# Calendar Works

The date and the day of the week. A ring with thirty-one points turned inward carries the dates, a star with seven points carries the days, and one wheel that turns once in twenty-four hours moves both at midnight with two fingers. A spring holds each one in its place, and a second wheel, turned by the crown, sets the date quickly.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `date_ring` | One to thirty-one, moved from inside |
| `day_disc` | Seven names on a star of seven points |
| `date_wheel` | One turn a day; one finger for the date, one for the day |
| `date_jumper` | Holds the ring |
| `day_jumper` | Holds the star |
| `corrector` | Three fingers that the crown turns, to set the date without turning the hands |

The frame: millimetres, +z toward the viewer, twelve o'clock toward +y, every part where it works: the hands' axis at the origin and the date ring on z = 0, read at three o'clock. The day's star lies under the ring's level and its disc over it; the midnight wheel stands at six o'clock and the corrector at half past eight.

## How the parts go together

All six parts share one frame, so they go together as they come. The two fingers of the midnight wheel point opposite ways, so ring and star change at the same moment.

**How a day passes.** The finger meets a point, pushes it for about an hour and lets go just past the crest of the spring's nose. The spring does the rest at once. Between two midnights nothing touches.

**Months.** The ring always counts to thirty-one, so five times a year somebody has to move it on. The corrector is for that. A `perpetual-calendar` does it alone.

**Not at midnight.** Never use the corrector while the midnight finger is in the ring: two fingers would push the same points. That is why many watches say not to set the date late at night.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `ring_dia` | 120 | 60–240 mm | Outside: of the date ring |
| `band` | 13 | 5–30 mm | Band: width of the ring that carries the figures |
| `figure_size` | 7 | 3–20 mm | Figures: height of the dates |
| `relief` | 0.6 | 0.3–2 mm | Relief: of figures and names |
| `day_disc_dia` | 56 | 24–140 mm | Diameter: of the disc with the names |
| `name_size` | 5.5 | 2–16 mm | Names: height of the letters |
| `language` | 0 | 0–1 | Language: 0 Spanish, 1 English |
| `thickness` | 2 | 1–6 mm | Thickness: of every flat part |
| `gap` | 0.4 | 0.2–1.5 mm | Between levels: room between one part and the next |
| `bore` | 5 | 1.5–14 mm | Bores: of disc, wheel and corrector |
| `finger_reach` | 13 | 6–40 mm | Date finger: from its axis to its end |
| `blade` | 1.2 | 0.6–3 mm | Blades: thickness of the springs |
| `screw_dia` | 3 | 1.5–6 mm | Screws: of the springs |

## Reproduction

```sh
y4d-spec check ./calendar-works --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`, `clock_jumps`, `clock_marks`).

## En español

La fecha y el día de la semana. Un aro con treinta y una puntas hacia adentro lleva las fechas, una estrella de siete puntas lleva los días, y una rueda que da una vuelta en veinticuatro horas mueve los dos a medianoche con dos dedos. Un muelle mantiene cada uno en su lugar, y otra rueda, movida por la corona, cambia rápido la fecha.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `date_ring` | Del uno al treinta y uno, movido desde adentro |
| `day_disc` | Siete nombres sobre una estrella de siete puntas |
| `date_wheel` | Una vuelta por día; un dedo para la fecha y otro para el día |
| `date_jumper` | Sujeta el aro |
| `day_jumper` | Sujeta la estrella |
| `corrector` | Tres dedos que gira la corona, para poner la fecha sin mover las manecillas |

El marco: milímetros, +z hacia quien mira, las doce hacia +y, cada pieza donde trabaja: el eje de las manecillas en el origen y el aro de fechas en z = 0, que se lee a las tres. La estrella de los días queda debajo del nivel del aro y su disco encima; la rueda de medianoche está a las seis y el corrector a las ocho y media.

### Cómo van juntas las piezas

Las seis piezas comparten un marco, así que van juntas tal como salen. Los dos dedos de la rueda de medianoche apuntan a lados opuestos, así que el aro y la estrella cambian al mismo tiempo.

**Cómo pasa un día.** El dedo encuentra una punta, la empuja durante una hora más o menos y la suelta apenas pasada la cresta de la nariz del muelle. El muelle hace el resto de golpe. Entre una medianoche y otra nada se toca.

**Los meses.** El aro siempre cuenta hasta treinta y uno, así que cinco veces al año alguien tiene que adelantarlo. Para eso es el corrector. Un `perpetual-calendar` lo hace solo.

**A medianoche no.** Nunca uses el corrector mientras el dedo de medianoche está en el aro: dos dedos empujarían las mismas puntas. Por eso muchos relojes piden no cambiar la fecha de noche.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `ring_dia` | 120 | 60–240 mm | Diámetro exterior: del aro de fechas |
| `band` | 13 | 5–30 mm | Franja: ancho del aro que lleva los números |
| `figure_size` | 7 | 3–20 mm | Números: altura de las fechas |
| `relief` | 0.6 | 0.3–2 mm | Relieve: de números y nombres |
| `day_disc_dia` | 56 | 24–140 mm | Diámetro: del disco con los nombres |
| `name_size` | 5.5 | 2–16 mm | Nombres: altura de las letras |
| `language` | 0 | 0–1 | Idioma: 0 español, 1 inglés |
| `thickness` | 2 | 1–6 mm | Espesor: de cada pieza plana |
| `gap` | 0.4 | 0.2–1.5 mm | Entre niveles: espacio entre una pieza y la siguiente |
| `bore` | 5 | 1.5–14 mm | Orificios: del disco, la rueda y el corrector |
| `finger_reach` | 13 | 6–40 mm | Dedo de la fecha: de su eje a su punta |
| `blade` | 1.2 | 0.6–3 mm | Hojas: grueso de los muelles |
| `screw_dia` | 3 | 1.5–6 mm | Tornillos: de los muelles |
