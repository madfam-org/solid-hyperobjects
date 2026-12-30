# Timpani · Timbales sinfónicos

A single 26-inch kettle with a variable tension head.

A thin bowl loads a single membrane. Change the head tension for pitch. Diameter and the bowl profile set the air loading. The stem indicates the support point. Cradle, pedal, threaded hardware and vent are simplified.

[Assembly](assembly.json) · 4 components · 3 mates · CERN-OHL-W-2.0

## En español

Timbal de 26 pulgadas con parche de tensión variable.

Una caldera delgada carga un parche. Cambia la tensión para afinarlo. El diámetro y el perfil definen la carga de aire. El poste indica el apoyo. Se simplifican la cuna, el pedal, los herrajes y la ventilación.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 1 | [closed-drum](../../closed-drum/docs/README.md) | Make · Fabricar |
| 1 | [counterhoop](../../counterhoop/docs/README.md) | Make · Fabricar |
| 1 | [drum-film](../../drum-film/docs/README.md) | Buy · Comprar |
| 1 | [drum-stand](../../drum-stand/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Kettledrum · Timbal](https://www.metmuseum.org/art/collection/search/503406) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Remo, one ply of film](https://remo.com/product/ambassador-coated) · 10 mil = 0.254 mm
- [Circular membranes, HyperPhysics](https://www.hyperphysics.gsu.edu/hbase/Music/cirmem.html) · Modes / Modos

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/timpani/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/timpani/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/timpani-model"
```
