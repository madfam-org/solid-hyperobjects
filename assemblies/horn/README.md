# French horn · Corno francés

Single F tube coiled around a three-valve section.

Alternating radii keep the turns apart. The last branch opens away from the coil. The air path is that of a single instrument. Three direct plungers stand in for a rotary linkage. The centre line at rest is 3720.52 mm. Each valve has two closed assembly joints. The added centre line includes both sockets, the straight runs and all circular arcs. Simultaneous valve lengths add, so combinations need fine tuning. The finger stem controls flow. Detailed internal valve motion, braces and water keys are omitted. Valve loops in playing order are 1 (+481.03 mm), 2 (+233.57 mm), 3 (+743.21 mm).

[Assembly](assembly.json) · 28 components · 30 mates · CERN-OHL-W-2.0

## En español

Tubo sencillo en fa enrollado en torno a tres válvulas.

Los radios alternados separan las vueltas. El último tramo sale de la espiral. El conducto es de corno sencillo. Tres pulsadores directos representan el mando de válvulas rotativas. El eje mide 3720.52 mm en reposo. Cada válvula tiene dos uniones cerradas. La longitud añadida incluye ambos asientos, los tramos rectos y todos los arcos circulares. Las longitudes se suman y las combinaciones necesitan afinación fina. El pulsador controla el paso de aire. Se omiten el movimiento interno detallado, los refuerzos y las llaves de desagüe. Las bombas en orden de digitación son 1 (+481.03 mm), 2 (+233.57 mm), 3 (+743.21 mm).

## Air column · Columna de aire

Two joined tapers in each straight section let its middle diameter change without moving the neighbouring bends. The mouthpiece, bore and bell were adjusted together. The table gives predicted impedance maxima in hertz for the open path at 348.4 m/s. Positions 2 through 8 refer to the harmonics of the design pitch. The player's lips can pull the oscillation away from a maximum. No peak here is a measurement.

Dos tramos cónicos en cada sección recta permiten ajustar el diámetro central sin desplazar las curvas vecinas. Se ajustaron la boquilla, el conducto y la campana en conjunto. La tabla indica los máximos simulados de impedancia en hercios para el recorrido abierto a 348,4 m/s. Las posiciones 2 a 8 corresponden a armónicos del tono de diseño. La embocadura puede desplazar el sonido respecto a estos valores.

| Harmonic · Armónico | Open bore · Conducto abierto (Hz) |
| ---: | ---: |
| 2 | 86.26 |
| 3 | 131.20 |
| 4 | 174.60 |
| 5 | 214.73 |
| 6 | 262.47 |
| 7 | 307.18 |
| 8 | 355.13 |

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 5 | [bore-bend](../../bore-bend/docs/README.md) | Make · Fabricar |
| 12 | [bore-section](../../bore-section/docs/README.md) | Make · Fabricar |
| 1 | [brass-mouthpiece](../../brass-mouthpiece/docs/README.md) | Make · Fabricar |
| 3 | [brass-valve](../../brass-valve/docs/README.md) | Make · Fabricar |
| 1 | [flared-bell](../../flared-bell/docs/README.md) | Make · Fabricar |
| 3 | [tuning-loop](../../tuning-loop/docs/README.md) | Make · Fabricar |
| 3 | [valve-button](../../valve-button/docs/README.md) | Make · Fabricar |

## Dimensions · Dimensiones

- [French horn · Corno francés](https://www.metmuseum.org/art/collection/search/504674) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [UNSW, brass acoustics](https://newt.phys.unsw.edu.au/jw/brassacoustics.html)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/horn/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/horn/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/horn-model"
```
