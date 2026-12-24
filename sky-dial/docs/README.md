# Sky Dial

The night sky as a clock shows it. A disc with the brightest stars turns once in a sidereal day behind a plate whose opening is the horizon of a chosen latitude, so what stands in the opening stands in the sky. A second dial tells the tide: its hand goes round in twelve hours and twenty-five minutes.

**Unmeasured.** No unit has been built from this cartridge. 

| Mode | What it is |
| --- | --- |
| `star_disc` | The brightest stars, larger for brighter, and the months round the rim |
| `horizon_plate` | An opening shaped by the latitude, and the hours round it |
| `tide_dial` | High water at the top, low water at the bottom, the hours between |

The frame: millimetres, +z toward the viewer, the celestial pole at the origin: the star disc lies on z = 0 and the horizon plate over it. South is up on the northern plate and north is up on the southern one, as the sky is seen when facing the higher half of it. The tide dial stands alone, on z = 0.

## How the parts go together

**Setting it by hand.** The months stand on the rim of the star disc, outside the plate; the hours on the rim of the plate. Turn the disc until today's place among the months meets the hour, and the opening shows the sky of that moment.

**Driving it.** The disc turns once in 23 hours, 56 minutes and 4 seconds, anticlockwise for the north and clockwise for the south. A pair of wheels with 366 and 365 teeth on a day arbor does that to within a second a day; the clock gears family cuts them.

**What the map keeps.** The pole is at the middle and every star at its true distance from it, so shapes far from the pole are stretched sideways. The map ends sixty degrees beyond the celestial equator, and the opening is cut there too. Positions are for the year 2000 and move by less than a hair on this scale in a lifetime.

**The tide dial.** On an open coast high water comes about every twelve hours and twenty-five minutes. The marks divide that time in twelve. A hand set at one high water will be near the truth for a week or two, then needs setting again: the moon is not that regular, and each harbour has a delay of its own. It is no help for a boat.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `latitude` | 20 | -65–65° | Latitude: north is positive: Mexico City 19, Madrid 40, Buenos Aires -35 |
| `faintest` | 2.5 | 0.5–3.4 mm | Faintest star: a larger number shows more stars |
| `star_size` | 2.4 | 0.8–8 mm | Star size: of the brightest |
| `dial_dia` | 120 | 50–300 mm | Diameter: of plate and dials |
| `rim` | 9 | 4–30 mm | Rim: width of the ring with months or hours |
| `thickness` | 2 | 1–6 mm | Thickness: of every disc |
| `relief` | 0.8 | 0.3–2 mm | Relief: of stars, marks and figures |
| `bore` | 5 | 1.5–14 mm | Bore: of star disc and tide dial |
| `screw_dia` | 3 | 1.5–6 mm | Screws: of plate and tide dial |

## Reproduction

```sh
y4d-spec check ./sky-dial --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_wheels`, `clock_marks`).

## En español

El cielo de noche como lo muestra un reloj. Un disco con las estrellas más brillantes da una vuelta por día sidéreo detrás de una placa cuya abertura es el horizonte de la latitud elegida: lo que se ve en la abertura está en el cielo. Otra carátula dice la marea: su manecilla da una vuelta en doce horas y veinticinco minutos.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. 

| Modo | Qué es |
| --- | --- |
| `star_disc` | Las estrellas más brillantes, más grandes las que más brillan, y los meses en la orilla |
| `horizon_plate` | Una abertura con la forma que da la latitud, y las horas alrededor |
| `tide_dial` | Pleamar arriba, bajamar abajo, y las horas entre las dos |

El marco: milímetros, +z hacia quien mira, el polo celeste en el origen: el disco de estrellas descansa en z = 0 y la placa del horizonte encima. En la placa del norte el sur queda arriba, y en la del sur queda arriba el norte: así se ve el cielo de frente a su mitad más alta. La carátula de mareas va aparte, en z = 0.

### Cómo van juntas las piezas

**Ponerlo a mano.** Los meses van en la orilla del disco de estrellas, por fuera de la placa; las horas en la orilla de la placa. Gira el disco hasta que el lugar de hoy entre los meses quede frente a la hora, y la abertura muestra el cielo de ese momento.

**Moverlo.** El disco da una vuelta en 23 horas, 56 minutos y 4 segundos, al revés de las manecillas en el norte y como ellas en el sur. Un par de ruedas de 366 y 365 dientes en un eje de un día lo logra con menos de un segundo de error al día; la familia de engranes de reloj las corta.

**Qué conserva el mapa.** El polo está en medio y cada estrella a su distancia verdadera de él, así que las figuras lejos del polo se ven estiradas a los lados. El mapa termina sesenta grados más allá del ecuador celeste, y ahí se corta también la abertura. Las posiciones son del año 2000 y en esta escala se mueven menos de un pelo en toda una vida.

**La carátula de mareas.** En una costa abierta la pleamar llega más o menos cada doce horas y veinticinco minutos. Las marcas parten ese tiempo en doce. Una manecilla puesta en una pleamar anda cerca de la verdad una semana o dos y luego hay que ponerla otra vez: la luna no es tan pareja y cada puerto tiene su propio retraso. No sirve para salir en lancha.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `latitude` | 20 | -65–65° | Latitud: norte es positivo: Ciudad de México 19, Madrid 40, Buenos Aires -35 |
| `faintest` | 2.5 | 0.5–3.4 mm | Estrella más tenue: un número más grande muestra más estrellas |
| `star_size` | 2.4 | 0.8–8 mm | Tamaño de estrella: de la más brillante |
| `dial_dia` | 120 | 50–300 mm | Diámetro: de la placa y las carátulas |
| `rim` | 9 | 4–30 mm | Orilla: ancho del aro con los meses o las horas |
| `thickness` | 2 | 1–6 mm | Espesor: de cada disco |
| `relief` | 0.8 | 0.3–2 mm | Relieve: de estrellas, marcas y números |
| `bore` | 5 | 1.5–14 mm | Orificio: del disco de estrellas y la carátula de mareas |
| `screw_dia` | 3 | 1.5–6 mm | Tornillos: de la placa y la carátula de mareas |
