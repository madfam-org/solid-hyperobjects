# Drum kit · Batería

Five vented shells with separate heads, snare wires, two pedals and four cymbals.

Shell diameters of 22, 14, 16, 12 and 10 inches are converted at 25.4 mm per inch. Each shell couples an active film to a passive one. The thin snare side sits 0.19 mm from the strands. At the rims of the two opposed 14-inch plates the outer faces are 6.97 mm apart. The air gap between the inner faces is 4.87 mm. Pedal drives act remotely. The kick pad and its foot control share percussion key 36. Hit position, tension and damping are continuous performance inputs. The deck simplifies the stand feet. Fasteners, springs and linkage paths remain outside this study.

[Assembly](assembly.json) · 42 components · 41 mates · CERN-OHL-W-2.0

## En español

Cinco cascos ventilados con parches independientes, bordonera, dos pedales y cuatro platillos.

Los diámetros de 22, 14, 16, 12 y 10 pulgadas se convierten a 25,4 mm por pulgada. Cada casco acopla un parche activo y otro pasivo. El parche inferior de la caja queda a 0,19 mm de los bordones. En el borde de los dos platillos opuestos de 14 pulgadas hay 6,97 mm entre las caras exteriores. El espacio de aire entre las caras interiores mide 4,87 mm. Los pedales accionan el mecanismo a distancia. El parche del bombo y su pedal comparten la tecla de percusión 36. Posición de golpe, tensión y amortiguación admiten cambios continuos. La tarima simplifica los pies. Se omiten fijaciones, resortes y enlaces.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 10 | [counterhoop](../../counterhoop/docs/README.md) | Make · Fabricar |
| 4 | [cymbal-disc](../../cymbal-disc/docs/README.md) | Buy · Comprar |
| 5 | [drum-cylinder](../../drum-cylinder/docs/README.md) | Make · Fabricar |
| 10 | [drum-film](../../drum-film/docs/README.md) | Buy · Comprar |
| 2 | [drum-pedal](../../drum-pedal/docs/README.md) | Make · Fabricar |
| 1 | [drum-riser](../../drum-riser/docs/README.md) | Make · Fabricar |
| 8 | [drum-stand](../../drum-stand/docs/README.md) | Make · Fabricar |
| 1 | [hat-spacer](../../hat-spacer/docs/README.md) | Make · Fabricar |
| 1 | [snare-strands](../../snare-strands/docs/README.md) | Buy · Comprar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Drum set configuration, Yamaha](https://hub.yamaha.com/music-educators/instruments/perc/drum-set-configuration/) · Layout / Distribución
- [Shell sizes, Yamaha](https://usa.yamaha.com/musical-instruments/drums/products/drum-sets/rydeen/) · Five diameters / Cinco diámetros
- [Remo, one ply of film](https://remo.com/product/ambassador-coated) · 10 mil = 0.254 mm
- [Circular membranes, HyperPhysics](https://www.hyperphysics.gsu.edu/hbase/Music/cirmem.html) · Modes / Modos

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/drum-kit/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/drum-kit/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/drum-kit-model"
```
