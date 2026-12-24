# Watch and Clock Hands

Hour, minute and seconds hands in six shapes with common names: baton, dauphine, leaf, pomme, sword and spade. Each has the hub that fits its own arbor: a round pipe for the hours, a seat with two flats for the minutes, a thin tube with a counterweight for the seconds.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `hour` | Short and wide, on the hour pipe |
| `minute` | Long, on the cannon pinion |
| `seconds` | Thin, with its counterweight |

The frame: millimetres, every hand on the dial's centre with its lower face at z = 0, pointing to +y, which is twelve o'clock.

## How the parts go together

The hours go on first, then the minutes, then the seconds, each on its own arbor and each clear of the one below. The bores given are the ones of the `motion-work` family at its defaults: 9.2 mm for the hour pipe, 6.4 mm with flats 5.4 mm apart for the minute seat.

Set them all at twelve before pressing them home. The hour hand must point exactly at its figure when the minute hand stands at twelve; if it does not, only the hour hand needs moving, since it is held by friction.

To be read at a glance, the minute hand should reach the minute marks and the hour hand should stop short of the figures. Two hands that differ only in length are easy to confuse: that is what the shapes are for.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `hand_shape` | 2 | 1–6 | Shape: 1 baton, 2 dauphine, 3 leaf, 4 pomme, 5 sword, 6 spade |
| `hour_length` | 36 | 10–150 mm | Hour hand: from the centre to the tip |
| `minute_length` | 52 | 14–220 mm | Minute hand: from the centre to the tip |
| `seconds_length` | 54 | 8–220 mm | Seconds hand: from the centre to the tip |
| `hand_width` | 6 | 1.5–24 mm | Width: of the hour hand at its widest; the others are narrower |
| `thickness` | 1.2 | 0.4–4 mm | Thickness: of the blade |
| `window` | 0 | 0–1 | Window: 1 opens the blade, for luminous paint or for lightness; not in the pomme and spade |
| `hour_bore` | 9.2 | 1–24 mm | Hour bore: outside of the hour pipe |
| `minute_bore` | 6.4 | 0.8–20 mm | Minute bore: outside of the cannon pinion |
| `minute_flats` | 5.4 | 0.6–20 mm | Flats: width between the two flats; the same as the bore for a round hole |
| `seconds_bore` | 1.6 | 0.4–8 mm | Seconds bore: pivot of the fourth wheel |

## Reproduction

```sh
y4d-spec check ./watch-hands --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`).

## En español

Manecillas de horas, minutos y segundos en seis formas con nombre común: bastón, dauphine, hoja, manzana, espada y pala. Cada una tiene el cubo que le toca: un tubo redondo para las horas, un asiento con dos caras planas para los minutos y un tubo delgado con contrapeso para los segundos.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `hour` | Corta y ancha, sobre el tubo de las horas |
| `minute` | Largo, sobre el piñón de cañón |
| `seconds` | Delgado, con su contrapeso |

El marco: milímetros, cada manecilla en el centro de la carátula con la cara inferior en z = 0, apuntando a +y, que son las doce.

### Cómo van juntas las piezas

Primero va la de horas, después la de minutos y al final la de segundos, cada una en su eje y separada de la de abajo. Los barrenos son los de la familia `motion-work` en sus valores iniciales: 9.2 mm para el tubo de las horas y 6.4 mm, con caras a 5.4 mm, para el asiento del minutero.

Ponlas todas a las doce antes de apretarlas. La de horas debe apuntar justo a su número cuando el minutero está en las doce; si no, sólo hay que mover la de horas, que va a fricción.

Para leerse de un vistazo, el minutero debe llegar a las marcas de los minutos y la de horas quedarse antes de los números. Dos manecillas que sólo difieren en el largo se confunden: para eso son las formas.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `hand_shape` | 2 | 1–6 | Forma: 1 bastón, 2 dauphine, 3 hoja, 4 manzana, 5 espada, 6 pala |
| `hour_length` | 36 | 10–150 mm | Manecilla de horas: del centro a la punta |
| `minute_length` | 52 | 14–220 mm | Minutero: del centro a la punta |
| `seconds_length` | 54 | 8–220 mm | Segundero: del centro a la punta |
| `hand_width` | 6 | 1.5–24 mm | Ancho: de la manecilla de horas en su parte más ancha; las otras son más angostas |
| `thickness` | 1.2 | 0.4–4 mm | Espesor: de la hoja |
| `window` | 0 | 0–1 | Ventana: 1 abre la hoja, para pintura luminosa o para aligerarla; no en manzana ni pala |
| `hour_bore` | 9.2 | 1–24 mm | Barreno de horas: exterior del tubo de las horas |
| `minute_bore` | 6.4 | 0.8–20 mm | Barreno del minutero: exterior del piñón de cañón |
| `minute_flats` | 5.4 | 0.6–20 mm | Caras planas: distancia entre las dos caras; igual al barreno si el orificio es redondo |
| `seconds_bore` | 1.6 | 0.4–8 mm | Barreno del segundero: pivote de la rueda de segundos |
