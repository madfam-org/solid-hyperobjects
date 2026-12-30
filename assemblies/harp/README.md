# Pedal harp · Arpa de pedales

Forty-seven different string lengths load an inclined board in front of five rear ports. A row of seven pedals changes the scale.

Natural row C1 through G7, 1362 to 84 mm. This study combines historical size ranges with a modern note count. It uses an original curved scaling law between its end stations. A flat, natural or sharp pedal state acts on the corresponding pitches. The two lowest strings are hand tuned. The pedals model toe travel, with rod, disc, pin and knot details omitted. Verify strings, breaks, prestress and case losses on an instrument before drawing conclusions about a build.

[Assembly](assembly.json) · 152 components · 151 mates · CERN-OHL-W-2.0

## En español

Cuarenta y siete longitudes de cuerda cargan una tabla inclinada delante de cinco aberturas. Siete pedales cambian la escala.

Fila natural de do1 a sol7, entre 1362 y 84 mm. El estudio combina intervalos de tamaño históricos con un número moderno de cuerdas. Usa una ley curva original entre estaciones extremas. Cada pedal impone bemol, natural o sostenido a sus notas. Las dos cuerdas más graves se afinan a mano. Se representa el recorrido del pie sin varillas, discos, clavijas ni nudos. Verifica cuerdas, transiciones, tensión inicial y pérdidas de la caja en un instrumento real.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 47 | `instrument-string` · catalogue | Buy · Comprar |
| 7 | [damper-pedal](../../damper-pedal/docs/README.md) | Make · Fabricar |
| 1 | [harp-case](../../harp-case/docs/README.md) | Make · Fabricar |
| 47 | [harp-eye](../../harp-eye/docs/README.md) | Make · Fabricar |
| 1 | [harp-frame](../../harp-frame/docs/README.md) | Make · Fabricar |
| 1 | [harp-plinth](../../harp-plinth/docs/README.md) | Make · Fabricar |
| 1 | [harp-table](../../harp-table/docs/README.md) | Make · Fabricar |
| 47 | [start-rider](../../start-rider/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Pedal harp · Arpa de pedales](https://www.metmuseum.org/art/collection/search/501663) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Harp · Arpa](https://www.metmuseum.org/art/collection/search/501659) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Soundboard and soundbox, SMAC](https://www.speech.kth.se/music/smac83/SMAC83_Volume2.pdf#page=168)
- [Harp Spectrum, concert grand](https://www.harpspectrum.org/harpworks/composing_for_harp/composing_for_harp.shtml)
- [Pitch properties and pedal order](https://mtosmt.org/issues/mto.16.22.4/mto.16.22.4.gotham.html)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/harp/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/harp/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/harp-model"
```
