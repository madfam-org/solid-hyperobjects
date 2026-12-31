# Candle and incense clock

Two clocks that burn. A candle ringed at every hour, with small weights pinned into the wax that drop and ring in the dish as their hour melts away. And a tray whose winding groove is filled with powdered incense, a trail that smoulders from hour peg to hour peg.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `candle` | Ringed at every hour; its wick stands on top |
| `holder` | A dish that rings, with a socket and a loop |
| `hour_weight` | Its pin goes into the wax at a ring |
| `incense_tray` | One groove from end to end |
| `incense_lid` | Lets the smoke out and the air in |
| `hour_peg` | Stands beside the groove at every hour |

The frame: millimetres, +y up and +z toward the viewer. The candle clock stands on y = 0 with its axis at the origin; the hour weight is pinned at the first ring. The tray has its own origin in the middle of its underside, with the lid on top and the peg in the first hour's hole

## How the parts go together

**Fire.** Printed parts here are models and moulds. Make the holder and the tray of metal or fired clay, the candle of wax, and never leave either clock alone while it burns.

**The candle.** Burn one of your own for an hour away from draughts, measure what it lost and write it as `burn`. The rings then mark the hours. Warm a weight's pin and push it in at a ring: when the flame reaches it the wax lets go, and the weight rings in the dish.

**The incense.** Press the powder into the groove so that it makes one unbroken line, and light the end at the corner. Measure an hour of your own mixture and write it as `trail`; the pegs then stand where each hour ends. A trail of different scents tells the hour to the nose.

**The time they keep** depends on the wick, the wax, the powder and the air: they are for the length of a task or a night, not for the minute.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `candle_dia` | 22 | 8–80 mm | Candle: diameter |
| `burn` | 22 | 6–60 mm | Burns: height lost in an hour |
| `hours` | 6 | 2–12 | Hours: of a new candle |
| `burnt` | 0 | 0–11 mm | Already burnt: in hours |
| `ball_dia` | 8 | 4–24 mm | Weights: diameter |
| `dish_dia` | 110 | 50–300 mm | Dish: diameter |
| `tray` | 130 | 60–300 mm | Tray: side of the square |
| `groove` | 6 | 3–16 mm | Groove: width |
| `trail` | 120 | 30–400 mm | Trail: length burnt in an hour |
| `wall` | 3 | 1.5–8 mm | Walls: thickness |
| `play` | 0.3 | 0.1–0.8 mm | Play: of lid, pegs and candle |

## Reproduction

```sh
y4d-spec check ./candle-clock --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`, `clock_cases`).

## En español

Dos relojes que arden. Una vela con un anillo en cada hora y pesas pequeñas clavadas en la cera, que caen y suenan en el plato cuando se derrite su hora. Y una bandeja con un surco en vueltas que se llena de incienso en polvo, un rastro que arde de clavija en clavija.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `candle` | Con un anillo por hora; la mecha sale arriba |
| `holder` | Un plato que suena, con cubo y argolla |
| `hour_weight` | Su clavo entra en la cera en un anillo |
| `incense_tray` | Un solo surco de principio a fin |
| `incense_lid` | Deja salir el humo y entrar el aire |
| `hour_peg` | Va junto al surco en cada hora |

El marco: milímetros, +y hacia arriba y +z hacia quien mira. El reloj de vela se para en y = 0 con su eje en el origen; la pesa está clavada en el primer anillo. La bandeja tiene su propio origen en el centro de su cara inferior, con la tapa puesta y la clavija en el orificio de la primera hora

### Cómo van juntas las piezas

**Fuego.** Las piezas impresas son modelos y moldes. Haz el candelero y la bandeja de metal o de barro cocido, la vela de cera, y nunca dejes solo ninguno de los dos relojes mientras arde.

**La vela.** Quema una de las tuyas durante una hora, lejos de corrientes de aire, mide lo que perdió y escríbelo en `burn`. Los anillos marcan entonces las horas. Calienta el clavo de una pesa y mételo en un anillo: cuando llega la llama la cera suelta, y la pesa suena en el plato.

**El incienso.** Aprieta el polvo en el surco para que forme una línea sin cortes y enciende la punta de la esquina. Mide una hora de tu propia mezcla y escríbela en `trail`; las clavijas quedan donde termina cada hora. Un rastro de aromas distintos dice la hora con el olfato.

**El tiempo que dan** depende de la mecha, la cera, el polvo y el aire: sirven para el largo de una tarea o de una noche, no para el minuto.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `candle_dia` | 22 | 8–80 mm | Vela: diámetro |
| `burn` | 22 | 6–60 mm | Arde: altura que pierde en una hora |
| `hours` | 6 | 2–12 | Horas: de una vela nueva |
| `burnt` | 0 | 0–11 mm | Ya ardió: en horas |
| `ball_dia` | 8 | 4–24 mm | Pesas: diámetro |
| `dish_dia` | 110 | 50–300 mm | Plato: diámetro |
| `tray` | 130 | 60–300 mm | Bandeja: lado del cuadrado |
| `groove` | 6 | 3–16 mm | Surco: ancho |
| `trail` | 120 | 30–400 mm | Rastro: largo que arde en una hora |
| `wall` | 3 | 1.5–8 mm | Paredes: espesor |
| `play` | 0.3 | 0.1–0.8 mm | Juego: de tapa, clavijas y vela |
