# Water clock

The two old ways to tell time by water. A bowl that empties through a small hole, its wall curved so that the level sinks evenly past the marks. And a tank kept always full, whose thin jet raises a float in a jar, with a pointer that climbs an hour scale.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `bowl` | Empties through its jet; the marks are inside |
| `bowl_jet` | Its bore sets how long the bowl lasts |
| `tank` | An overflow pipe keeps its level |
| `tank_jet` | Its bore sets how fast the float rises |
| `pedestal` | Holds the tank and takes the overflow |
| `jar` | Collects the hours |
| `jar_lid` | Guides the rod and holds the scale |
| `water_float` | Hollow, closed by the rod's foot |
| `float_rod` | Rises with the water |
| `hour_scale` | One figure for each hour |

The frame: millimetres, +y up and +z toward the viewer. The bowl stands on y = 0 with its axis at the origin and its jet in front. The float clock has its own origin: the jar stands on y = 0 with its axis there and its float on the floor; the tank on its pedestal stands behind, with the jet over the jar

## How the parts go together

**The bowl.** Water leaves faster the deeper it stands, so in a straight vessel the marks crowd together toward the end. Here the wall narrows as the fourth root of the depth, and the level sinks evenly. Fill it to the rim's inner step, open the jet, read the marks downward.

**The float clock.** The tank has to run over all the time: a thin stream comes in on top, more than the jet lets out, and the rest goes down the pipe inside the pedestal and out at its foot. The level over the jet never changes, so neither does the jet, and the float climbs evenly.

**The two holes** are worked out from the depth with a flow factor of 0.62, the usual one for a small sharp-edged hole. They are fractions of a millimetre: leave the jet closed, drill it with a needle drill, time it against a clock, and widen it if it is slow. Cold water runs slower through holes this small. Strain the water.

**The float** is glued shut by the round foot of the rod. The pointer runs in front of the scale, which stands in the lid's slot; the lid has an opening for the jet. To start again, empty the jar.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `bowl_dia` | 150 | 60–400 mm | Bowl: diameter at the rim |
| `bowl_high` | 100 | 50–300 mm | Water: depth when full |
| `hours` | 1 | 0.25–6 mm | Lasts: hours from full to empty |
| `marks` | 6 | 2–12 | Marks: even parts of that time |
| `jar_dia` | 100 | 50–300 mm | Jar: diameter |
| `jar_high` | 190 | 80–500 mm | Jar height: inside |
| `rise` | 40 | 10–120 mm | Rise: of the float in an hour |
| `head` | 60 | 30–200 mm | Head: of water over the tank's jet |
| `wall` | 4 | 1.6–12 mm | Walls: thickness |
| `jet_dia` | 8 | 4–16 mm | Jets: outer diameter |
| `rod_dia` | 6 | 3–16 mm | Rod: diameter |
| `play` | 0.4 | 0.1–1 mm | Play: of the rod and the lid |

## Reproduction

```sh
y4d-spec check ./water-clock --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`, `clock_marks`, `clock_cases`).

## En español

Las dos formas antiguas de medir el tiempo con agua. Un cuenco que se vacía por un orificio pequeño, con la pared curvada para que el nivel baje parejo frente a las marcas. Y un tanque siempre lleno, cuyo chorro delgado levanta un flotador en una jarra, con un índice que sube por una escala de horas.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `bowl` | Se vacía por su boquilla; las marcas van por dentro |
| `bowl_jet` | Su orificio fija cuánto dura el cuenco |
| `tank` | Un tubo de rebose mantiene su nivel |
| `tank_jet` | Su orificio fija qué tan rápido sube el flotador |
| `pedestal` | Sostiene el tanque y recibe el rebose |
| `jar` | Junta las horas |
| `jar_lid` | Guía la varilla y sostiene la escala |
| `water_float` | Hueco, lo cierra el pie de la varilla |
| `float_rod` | Sube con el agua |
| `hour_scale` | Un número por hora |

El marco: milímetros, +y hacia arriba y +z hacia quien mira. El cuenco se para en y = 0 con su eje en el origen y su boquilla al frente. El reloj de flotador tiene su propio origen: la jarra se para en y = 0 con su eje ahí y el flotador en el fondo; el tanque en su pedestal queda detrás, con la boquilla sobre la jarra

### Cómo van juntas las piezas

**El cuenco.** El agua sale más rápido cuanto más honda está, así que en un vaso recto las marcas se amontonan hacia el final. Aquí la pared se cierra como la raíz cuarta de la profundidad, y el nivel baja parejo. Llénalo hasta el escalón interior de la orilla, abre la boquilla y lee las marcas hacia abajo.

**El reloj de flotador.** El tanque tiene que rebosar todo el tiempo: arriba entra un hilo de agua, más de lo que deja salir la boquilla, y el resto baja por el tubo dentro del pedestal y sale por su pie. El nivel sobre la boquilla nunca cambia, así que tampoco cambia el chorro, y el flotador sube parejo.

**Los dos orificios** se calculan con la profundidad y un factor de flujo de 0.62, el usual para un orificio pequeño de canto vivo. Son fracciones de milímetro: deja la boquilla cerrada, perfórala con una broca de aguja, compárala con un reloj y ábrela si va lenta. El agua fría pasa más despacio por orificios tan pequeños. Cuela el agua.

**El flotador** lo cierra, pegado, el pie redondo de la varilla. El índice corre frente a la escala, que se para en la ranura de la tapa; la tapa tiene una abertura para el chorro. Para empezar de nuevo, vacía la jarra.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `bowl_dia` | 150 | 60–400 mm | Cuenco: diámetro en la orilla |
| `bowl_high` | 100 | 50–300 mm | Agua: profundidad cuando está lleno |
| `hours` | 1 | 0.25–6 mm | Dura: horas de lleno a vacío |
| `marks` | 6 | 2–12 | Marcas: partes iguales de ese tiempo |
| `jar_dia` | 100 | 50–300 mm | Jarra: diámetro |
| `jar_high` | 190 | 80–500 mm | Alto de la jarra: por dentro |
| `rise` | 40 | 10–120 mm | Subida: del flotador en una hora |
| `head` | 60 | 30–200 mm | Carga: de agua sobre la boquilla del tanque |
| `wall` | 4 | 1.6–12 mm | Paredes: espesor |
| `jet_dia` | 8 | 4–16 mm | Boquillas: diámetro exterior |
| `rod_dia` | 6 | 3–16 mm | Varilla: diámetro |
| `play` | 0.4 | 0.1–1 mm | Juego: de la varilla y la tapa |
