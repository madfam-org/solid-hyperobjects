# Euphonium · Bombardino

Four-valve tenor brass with conical returns.

An ascending final branch, wider than the first turn, feeds the flared bell. Each valve has a dedicated path. Compensation tubing is omitted. The centre line at rest is 2814.25 mm. Each valve has two closed assembly joints. The added centre line includes both sockets, the straight runs and all circular arcs. Simultaneous valve lengths add, so combinations need fine tuning. The finger stem controls flow. Detailed internal valve motion, braces and water keys are omitted. Valve loops in playing order are 1 (+359.92 mm), 2 (+174.76 mm), 3 (+556.08 mm), 4 (+984.09 mm).

[Assembly](assembly.json) · 30 components · 33 mates · CERN-OHL-W-2.0

## En español

Metal tenor de cuatro válvulas y vueltas cónicas.

Un tramo ascendente más ancho que la primera curva desemboca en el pabellón. Cada válvula tiene un paso propio. Se omite la tubería compensadora. El eje mide 2814.25 mm en reposo. Cada válvula tiene dos uniones cerradas. La longitud añadida incluye ambos asientos, los tramos rectos y todos los arcos circulares. Las longitudes se suman y las combinaciones necesitan afinación fina. El pulsador controla el paso de aire. Se omiten el movimiento interno detallado, los refuerzos y las llaves de desagüe. Las bombas en orden de digitación son 1 (+359.92 mm), 2 (+174.76 mm), 3 (+556.08 mm), 4 (+984.09 mm).

## Air column · Columna de aire

Two joined tapers in each straight section let its middle diameter change without moving the neighbouring bends. The mouthpiece, bore and bell were adjusted together. The table gives predicted impedance maxima in hertz for the open path at 348.4 m/s. Positions 2 through 7 refer to the harmonics of the design pitch. The player's lips can pull the oscillation away from a maximum. No peak here is a measurement.

Dos tramos cónicos en cada sección recta permiten ajustar el diámetro central sin desplazar las curvas vecinas. Se ajustaron la boquilla, el conducto y la campana en conjunto. La tabla indica los máximos simulados de impedancia en hercios para el recorrido abierto a 348,4 m/s. Las posiciones 2 a 7 corresponden a armónicos del tono de diseño. La embocadura puede desplazar el sonido respecto a estos valores.

| Harmonic · Armónico | Open bore · Conducto abierto (Hz) |
| ---: | ---: |
| 2 | 116.53 |
| 3 | 174.80 |
| 4 | 233.10 |
| 5 | 291.35 |
| 6 | 349.62 |
| 7 | 407.90 |

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 4 | [bore-bend](../../bore-bend/docs/README.md) | Make · Fabricar |
| 12 | [bore-section](../../bore-section/docs/README.md) | Make · Fabricar |
| 1 | [brass-mouthpiece](../../brass-mouthpiece/docs/README.md) | Make · Fabricar |
| 4 | [brass-valve](../../brass-valve/docs/README.md) | Make · Fabricar |
| 1 | [flared-bell](../../flared-bell/docs/README.md) | Make · Fabricar |
| 2 | [folded-loop](../../folded-loop/docs/README.md) | Make · Fabricar |
| 2 | [tuning-loop](../../tuning-loop/docs/README.md) | Make · Fabricar |
| 4 | [valve-button](../../valve-button/docs/README.md) | Make · Fabricar |

## Dimensions · Dimensiones

- [Euphonium · Bombardino](https://www.metmuseum.org/art/collection/search/501670) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Grinnell College, euphonium](https://omeka-s.grinnell.edu/s/MusicalInstruments/item/1255)
- [UNSW, brass acoustics](https://newt.phys.unsw.edu.au/jw/brassacoustics.html)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/euphonium/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/euphonium/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/euphonium-model"
```
