# Tambourine · Pandereta

Eight pairs of dished jingles on a single-headed frame.

The frame diameter is 254 mm. Slight changes in disc diameter, thickness and clearance spread the attacks of sixteen jingles. Strike the skin or excite the jingles by changing direction in air. A rest pose bounds their movement. No attachment hardware other than the hoop and pins is modelled.

[Assembly](assembly.json) · 11 components · 10 mates · CERN-OHL-W-2.0

## En español

Ocho pares de sonajas en un marco de un parche.

El marco mide 254 mm de diámetro. Las diferencias pequeñas de diámetro, espesor y separación distribuyen los ataques de dieciséis sonajas. Golpea la piel o excita los discos con un cambio de dirección en el aire. La posición de reposo delimita su recorrido. Solo se modelan los herrajes del aro y los pasadores.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 1 | [counterhoop](../../counterhoop/docs/README.md) | Make · Fabricar |
| 1 | [drum-film](../../drum-film/docs/README.md) | Buy · Comprar |
| 8 | [jingle-pair](../../jingle-pair/docs/README.md) | Buy · Comprar |
| 1 | [slotted-rim](../../slotted-rim/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Tambourine · Pandereta](https://www.metmuseum.org/art/collection/search/501455) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Circular membranes, HyperPhysics](https://www.hyperphysics.gsu.edu/hbase/Music/cirmem.html) · Modes / Modos
- [Tambourine · Pandereta](https://www.metmuseum.org/art/collection/search/501170) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/tambourine/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/tambourine/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/tambourine-model"
```
