# Trumpet · Trompeta

Lip cup, leadpipe, three valve loops and a flaring bell.

A high brass voice in B flat. The second valve adds the shortest loop. The valve order along the air stream runs back toward the player. The centre line at rest is 1371.17 mm. Each valve has two closed assembly joints. The added centre line includes both sockets, the straight runs and all circular arcs. Simultaneous valve lengths add, so combinations need fine tuning. The finger stem controls flow. Detailed internal valve motion, braces and water keys are omitted. Valve loops in playing order are 1 (+179.90 mm), 2 (+87.35 mm), 3 (+277.95 mm).

[Assembly](assembly.json) · 21 components · 23 mates · CERN-OHL-W-2.0

## En español

Copa, tubo de entrada, tres bombas y un pabellón ensanchado.

Voz aguda en si bemol. La segunda válvula agrega el tramo menor. El aire vuelve hacia el intérprete en el paso por las válvulas. El eje mide 1371.17 mm en reposo. Cada válvula tiene dos uniones cerradas. La longitud añadida incluye ambos asientos, los tramos rectos y todos los arcos circulares. Las longitudes se suman y las combinaciones necesitan afinación fina. El pulsador controla el paso de aire. Se omiten el movimiento interno detallado, los refuerzos y las llaves de desagüe. Las bombas en orden de digitación son 1 (+179.90 mm), 2 (+87.35 mm), 3 (+277.95 mm).

## Air column · Columna de aire

Two joined tapers in each straight section let its middle diameter change without moving the neighbouring bends. The mouthpiece, bore and bell were adjusted together. The table gives predicted impedance maxima in hertz for the open path at 348.4 m/s. Positions 2 through 7 refer to the harmonics of the design pitch. The player's lips can pull the oscillation away from a maximum. No peak here is a measurement.

Dos tramos cónicos en cada sección recta permiten ajustar el diámetro central sin desplazar las curvas vecinas. Se ajustaron la boquilla, el conducto y la campana en conjunto. La tabla indica los máximos simulados de impedancia en hercios para el recorrido abierto a 348,4 m/s. Las posiciones 2 a 7 corresponden a armónicos del tono de diseño. La embocadura puede desplazar el sonido respecto a estos valores.

| Harmonic · Armónico | Open bore · Conducto abierto (Hz) |
| ---: | ---: |
| 2 | 233.08 |
| 3 | 349.62 |
| 4 | 466.16 |
| 5 | 582.71 |
| 6 | 699.25 |
| 7 | 815.78 |

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 2 | [bore-bend](../../bore-bend/docs/README.md) | Make · Fabricar |
| 8 | [bore-section](../../bore-section/docs/README.md) | Make · Fabricar |
| 1 | [brass-mouthpiece](../../brass-mouthpiece/docs/README.md) | Make · Fabricar |
| 3 | [brass-valve](../../brass-valve/docs/README.md) | Make · Fabricar |
| 1 | [flared-bell](../../flared-bell/docs/README.md) | Make · Fabricar |
| 3 | [tuning-loop](../../tuning-loop/docs/README.md) | Make · Fabricar |
| 3 | [valve-button](../../valve-button/docs/README.md) | Make · Fabricar |

## Dimensions · Dimensiones

- [Valve trumpet · Trompeta de válvulas](https://www.metmuseum.org/art/collection/search/501421) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [UNSW, brass acoustics](https://newt.phys.unsw.edu.au/jw/brassacoustics.html)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/trumpet/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/trumpet/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/trumpet-model"
```
