# Striking Works

How a clock knows how many times to strike. In one way, a snail with twelve steps on the hour hand's axis tells a toothed rack how far to fall, and a pallet gathers it back one tooth for each blow. In the older way, a wheel with notches further and further apart does the counting. Both lift the same hammer, and a fly beats the air to keep the blows even.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `hour_snail` | Twelve steps, one for each hour |
| `strike_rack` | Its tail falls on the snail and its teeth are gathered one by one |
| `rack_hook` | Keeps the teeth that have been gathered |
| `gathering_pallet` | One turn for each blow; its tail stops on the rack's pin |
| `count_wheel` | The older way: a notch after each hour's blows |
| `count_lever` | Its blade feels for the notches |
| `pin_wheel` | Each pin lifts the hammer once |
| `strike_hammer` | Lifted by its tail, it falls by its own weight |
| `strike_bell` | A bowl on a post |
| `fly` | Two vanes that slow the train |

The frame: millimetres, +z toward the viewer, the hour hand's axis at the origin, every part drawn at rest: rack gathered, pallet stopped on its pin, hammer down. The count wheel and its lever take the place of snail and rack, on the same axis.

## How the parts go together

**The rack.** A few minutes before the hour the clock lifts the hook, and the rack falls until its tail meets the snail: one tooth at one o'clock, twelve at twelve. A light spring helps it. The train starts. With every turn the pallet gathers one tooth and the pin wheel gives one blow. When the last tooth is in, a pin on the rack stands in the way of the pallet's tail, and all is quiet. Because the snail turns with the hour hand, the count can never fall out of step.

**The count wheel.** It turns once in twelve hours while the bell sounds. As long as the blade of the lever rides on the rim, the clock goes on striking; when it drops into a notch, it stops. The spaces grow by one blow from hour to hour. If the hands are moved without letting it strike, it tells the wrong hour until it is brought round again.

**The pin wheel** needs one turn for as many turns of the pallet as it has pins.

**The fly** sits on the last axis, held by a light spring, so that it can run on a little when the train stops.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `snail_dia` | 100 | 70–200 mm | Snail: its largest diameter; rack and levers follow it |
| `halves` | 0 | 0–1 | Half hours: 1 adds one blow at each half hour to the count wheel |
| `pins` | 8 | 4–8 | Pins: on the pin wheel |
| `bell_dia` | 80 | 40–200 mm | Bell: its mouth |
| `bell_wall` | 2 | 1.2–6 mm | Bell wall: thickness at the lip |
| `thickness` | 3 | 1.6–8 mm | Thickness: of wheels and levers |
| `gap` | 0.6 | 0.3–2 mm | Between levels: room between one part and the next |
| `post_dia` | 3.6 | 1.5–8 mm | Posts: what wheels and levers turn on |
| `play` | 0.2 | 0.1–0.5 mm | Play: of the posts |

## Reproduction

```sh
y4d-spec check ./striking-works --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`, `clock_cams`).

## En español

Cómo sabe un reloj cuántas veces debe sonar. En una manera, un caracol de doce escalones en el eje de la manecilla de las horas le dice a una cremallera cuánto caer, y un dedo la recoge un diente por cada golpe. En la más antigua, una rueda con muescas cada vez más separadas lleva la cuenta. Las dos levantan el mismo martillo, y un volante bate el aire para que los golpes salgan parejos.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `hour_snail` | Doce escalones, uno por hora |
| `strike_rack` | Su cola cae en el caracol y sus dientes se recogen uno por uno |
| `rack_hook` | Guarda los dientes ya recogidos |
| `gathering_pallet` | Una vuelta por golpe; su cola se detiene en el perno de la cremallera |
| `count_wheel` | La manera más antigua: una muesca después de los golpes de cada hora |
| `count_lever` | Su hoja busca las muescas |
| `pin_wheel` | Cada perno levanta el martillo una vez |
| `strike_hammer` | Lo levantan por la cola y cae por su peso |
| `strike_bell` | Un cuenco sobre un poste |
| `fly` | Dos aspas que frenan el tren |

El marco: milímetros, +z hacia quien mira, el eje de la manecilla de las horas en el origen, cada pieza dibujada en reposo: la cremallera recogida, el dedo detenido en su perno, el martillo abajo. La rueda contadora y su palanca ocupan el lugar del caracol y la cremallera, en el mismo eje.

### Cómo van juntas las piezas

**La cremallera.** Unos minutos antes de la hora el reloj levanta el gancho, y la cremallera cae hasta que su cola toca el caracol: un diente a la una, doce a las doce. Un resorte suave la ayuda. El tren arranca. En cada vuelta el dedo recoge un diente y la rueda de pernos da un golpe. Cuando entra el último diente, un perno de la cremallera queda en el camino de la cola del dedo, y todo calla. Como el caracol gira con la manecilla de las horas, la cuenta nunca se desfasa.

**La rueda contadora.** Da una vuelta en doce horas de campanadas. Mientras la hoja de la palanca va sobre el borde, el reloj sigue sonando; cuando cae en una muesca, se detiene. Los espacios crecen un golpe de una hora a otra. Si se mueven las manecillas sin dejarlo sonar, dice la hora equivocada hasta que se vuelve a acomodar.

**La rueda de pernos** da una vuelta por cada tantas vueltas del dedo como pernos tiene.

**El volante** va en el último eje, sujeto con un resorte suave, para que siga girando un poco cuando el tren se detiene.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `snail_dia` | 100 | 70–200 mm | Caracol: su diámetro mayor; la cremallera y las palancas lo siguen |
| `halves` | 0 | 0–1 | Medias horas: 1 agrega un golpe en cada media hora a la rueda contadora |
| `pins` | 8 | 4–8 | Pernos: en la rueda de pernos |
| `bell_dia` | 80 | 40–200 mm | Campana: su boca |
| `bell_wall` | 2 | 1.2–6 mm | Pared de la campana: espesor en el labio |
| `thickness` | 3 | 1.6–8 mm | Espesor: de ruedas y palancas |
| `gap` | 0.6 | 0.3–2 mm | Entre niveles: espacio entre una pieza y la siguiente |
| `post_dia` | 3.6 | 1.5–8 mm | Postes: donde giran ruedas y palancas |
| `play` | 0.2 | 0.1–0.5 mm | Juego: de los postes |
