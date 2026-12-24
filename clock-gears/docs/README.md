# Clock Gears

The wheels and pinions of a clock's train. A clock gears up, eight turns of a pinion for one of its wheel, so its teeth are not the involutes of a gearbox: the wheel's are cut as pointed arches (epicycloids) and the pinion's as straight, round-tipped leaves. The family also holds the older pair, a lantern pinion of round pins between two discs, and the wheel cut to drive it.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `wheel` | A crossed-out wheel, cut for the leaves of its pinion |
| `pinion` | A cut pinion with straight leaves |
| `lantern_wheel` | The same wheel, cut for a lantern pinion |
| `lantern_pinion` | Round pins between two discs |

The frame: millimetres, every part on its own axis with its lower face at z = 0. In the wheel a tooth stands on +x; in the pinion, a leaf; in the lantern wheel, a space; in the lantern pinion, a pin.

## How the parts go together

A wheel and its pinion stand `module * (wheel_teeth + pinion_leaves) / 2` apart, and one turn of the wheel gives `wheel_teeth / pinion_leaves` turns of the pinion. Both must be cut with the same three numbers: a wheel cut for eight leaves has other teeth than one cut for twelve.

With the wheel at the origin and the pinion on +x, a tooth of the wheel lies on the line between them, so the pinion must show it a space: turn it by half a leaf. The lantern wheel shows a space there, and the lantern pinion a pin.

A clock that ticks once a second with a wheel of thirty teeth turns that wheel once a minute. From the centre arbor, one turn an hour, that takes sixty to one: 64 on 8 and then 60 on 8.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `module` | 1.5 | 0.5–4 mm | Module: size of a tooth: pitch diameter over the number of teeth |
| `wheel_teeth` | 64 | 24–120 | Wheel teeth: of the wheel |
| `pinion_leaves` | 8 | 6–16 | Pinion leaves: of the pinion the wheel drives |
| `pin_play` | 0.2 | 0.05–0.6 mm | Play of the pins: between a lantern pin and the teeth beside it |
| `thickness` | 3 | 1–10 mm | Thickness: of the wheel |
| `rim_width` | 4 | 1.5–15 mm | Rim width: under the teeth |
| `spokes` | 5 | 3–8 | Spokes: arms left between the openings |
| `spoke_width` | 4 | 1.5–12 mm | Spoke width: of each arm |
| `hub_dia` | 14 | 5–40 mm | Hub diameter: solid middle of the wheel |
| `bore` | 5 | 1–20 mm | Wheel bore: hole for its arbor |
| `face` | 8 | 2–30 mm | Pinion length: of the leaves or pins that meet the wheel |
| `cap` | 2 | 1–6 mm | Lantern discs: thickness of each |
| `pinion_bore` | 3 | 0.8–12 mm | Pinion bore: hole for its arbor |

## Reproduction

```sh
y4d-spec check ./clock-gears --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`).

## En español

Las ruedas y los piñones del rodaje de un reloj. Un reloj multiplica, ocho vueltas de un piñón por una de su rueda, y por eso sus dientes no son las evolventes de una caja de engranes: los de la rueda se cortan como arcos en punta (epicicloides) y los del piñón como hojas rectas de punta redonda. La familia tiene también el par más antiguo, el piñón de linterna, de clavijas redondas entre dos discos, y la rueda que lo mueve.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `wheel` | Una rueda calada, cortada para las hojas de su piñón |
| `pinion` | Un piñón tallado, de hojas rectas |
| `lantern_wheel` | La misma rueda, cortada para un piñón de linterna |
| `lantern_pinion` | Clavijas redondas entre dos discos |

El marco: milímetros, cada pieza en su propio eje con la cara inferior en z = 0. En la rueda hay un diente sobre +x; en el piñón, una hoja; en la rueda para linterna, un hueco; en el piñón de linterna, una clavija.

### Cómo van juntas las piezas

Una rueda y su piñón van separados `module * (wheel_teeth + pinion_leaves) / 2`, y una vuelta de la rueda da `wheel_teeth / pinion_leaves` vueltas del piñón. Los dos deben cortarse con los mismos tres números: una rueda para ocho hojas tiene otros dientes que una para doce.

Con la rueda en el origen y el piñón sobre +x, un diente de la rueda queda en la línea entre ambos, así que el piñón debe presentarle un hueco: gíralo media hoja. La rueda para linterna presenta ahí un hueco, y el piñón de linterna una clavija.

Un reloj que da un tictac por segundo con una rueda de treinta dientes da una vuelta de esa rueda por minuto. Desde el eje central, una vuelta por hora, hacen falta sesenta a uno: 64 con 8 y después 60 con 8.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `module` | 1.5 | 0.5–4 mm | Módulo: tamaño del diente: diámetro primitivo entre el número de dientes |
| `wheel_teeth` | 64 | 24–120 | Dientes de la rueda: de la rueda |
| `pinion_leaves` | 8 | 6–16 | Hojas del piñón: del piñón que mueve la rueda |
| `pin_play` | 0.2 | 0.05–0.6 mm | Juego de las clavijas: entre una clavija y los dientes a sus lados |
| `thickness` | 3 | 1–10 mm | Espesor: de la rueda |
| `rim_width` | 4 | 1.5–15 mm | Ancho del aro: debajo de los dientes |
| `spokes` | 5 | 3–8 | Radios: brazos que quedan entre las aberturas |
| `spoke_width` | 4 | 1.5–12 mm | Ancho de los radios: de cada brazo |
| `hub_dia` | 14 | 5–40 mm | Diámetro del cubo: centro macizo de la rueda |
| `bore` | 5 | 1–20 mm | Barreno de la rueda: orificio para su eje |
| `face` | 8 | 2–30 mm | Largo del piñón: de las hojas o clavijas que tocan la rueda |
| `cap` | 2 | 1–6 mm | Discos de la linterna: espesor de cada uno |
| `pinion_bore` | 3 | 0.8–12 mm | Barreno del piñón: orificio para su eje |
