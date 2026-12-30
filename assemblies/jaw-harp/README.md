# Jaw harp · Birimbao

A bent spring passing through paired jaws with 0.16 mm clearance per side.

A full-length 89 mm spring with a 13.5 mm turn vibrates between two straight arms. The contact is on the turned end. Changing oral filtering selects different harmonics above the blade resonance. The air resonator belongs to the player and is excluded from the solid.

[Assembly](assembly.json) · 2 components · 1 mates · CERN-OHL-W-2.0

## En español

Fleje doblado con holgura de 0,16 mm a cada lado entre los brazos.

Un fleje libre de 89 mm con un doblez de 13,5 mm vibra entre los brazos. La punta doblada recibe el impulso. El filtro bucal destaca distintos armónicos de la lengüeta. El resonador de aire pertenece al intérprete y se excluye del sólido.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 1 | [jaw-fork](../../jaw-fork/docs/README.md) | Make · Fabricar |
| 1 | [jaw-tongue](../../jaw-tongue/docs/README.md) | Buy · Comprar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Mouth harp · Birimbao](https://www.metmuseum.org/art/collection/search/501362) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Grinnell College Musical Instrument Collection, jaw harp](https://omeka-s.grinnell.edu/s/MusicalInstruments/item/2707)
- [ASEE, cantilever beam experiment](https://peer.asee.org/cantilever-beam-experiment.pdf#page=7) · First bending root / Primera raíz de flexión

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/jaw-harp/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/jaw-harp/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/jaw-harp-model"
```
