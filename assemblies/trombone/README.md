# Trombone · Trombón

A tenor slide instrument with a separate bell return.

The bore follows a close slide turn and a wider return oriented almost at right angles. The closed position provides a B flat reference. The centre line at rest is 2785.49 mm. The playable slide moves parallel to both tubes. Each millimetre of travel adds two millimetres of path. The drawing leaves out sleeves, seals and braces beyond the hand grip.

[Assembly](assembly.json) · 12 components · 11 mates · CERN-OHL-W-2.0

## En español

Instrumento tenor con vara y curva de pabellón independiente.

El tubo sigue la curva de la vara y una vuelta más amplia casi perpendicular. La posición cerrada da una referencia en si bemol. El eje mide 2785.49 mm en reposo. La vara se mueve en paralelo a los dos tubos. Cada milímetro de recorrido agrega dos milímetros de trayectoria. Se omiten fundas, sellos y los refuerzos aparte del travesaño de la mano.

## Air column · Columna de aire

Two joined tapers in each straight section let its middle diameter change without moving the neighbouring bends. The mouthpiece, bore and bell were adjusted together. The table gives predicted impedance maxima in hertz for the open path at 348.4 m/s. Positions 2 through 7 refer to the harmonics of the design pitch. The player's lips can pull the oscillation away from a maximum. No peak here is a measurement.

Dos tramos cónicos en cada sección recta permiten ajustar el diámetro central sin desplazar las curvas vecinas. Se ajustaron la boquilla, el conducto y la campana en conjunto. La tabla indica los máximos simulados de impedancia en hercios para el recorrido abierto a 348,4 m/s. Las posiciones 2 a 7 corresponden a armónicos del tono de diseño. La embocadura puede desplazar el sonido respecto a estos valores.

| Harmonic · Armónico | Open bore · Conducto abierto (Hz) |
| ---: | ---: |
| 2 | 115.67 |
| 3 | 174.89 |
| 4 | 235.09 |
| 5 | 290.80 |
| 6 | 345.95 |
| 7 | 410.75 |

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 1 | [bore-bend](../../bore-bend/docs/README.md) | Make · Fabricar |
| 8 | [bore-section](../../bore-section/docs/README.md) | Make · Fabricar |
| 1 | [brass-mouthpiece](../../brass-mouthpiece/docs/README.md) | Make · Fabricar |
| 1 | [flared-bell](../../flared-bell/docs/README.md) | Make · Fabricar |
| 1 | [trombone-slide](../../trombone-slide/docs/README.md) | Make · Fabricar |

## Dimensions · Dimensiones

- [Tenor trombone · Trombón tenor](https://www.metmuseum.org/art/collection/search/503274) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Trombone mouthpiece · Boquilla de trombón](https://www.metmuseum.org/art/collection/search/504384) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [UNSW, brass acoustics](https://newt.phys.unsw.edu.au/jw/brassacoustics.html)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/trombone/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/trombone/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/trombone-model"
```
