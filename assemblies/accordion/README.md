# Accordion · Acordeón

Twenty-five piano keys, a two-way bellows and twelve single basses.

A single voice in each direction. Twelve low buttons follow fifths from D flat through F sharp. Each button sounds one bass. Reeds use a first bending estimate for steel, 202 GPa and 7850 kg/m³ assumed. Both exterior rows are exposed for study. The open bellows sets reservoir volume. The model omits covers, valves, straps and chord linkages.

The bass case uses twelve blind [stem guides](../../reed-chest/docs/README.md). Each leaves 3 mm of the wall intact behind the seat. The treble case keeps a plain face.

[Assembly](assembly.json) · 189 components · 188 mates · CERN-OHL-W-2.0

## En español

Veinticinco teclas, un fuelle de doble acción y doce bajos simples.

Una voz en cada sentido. Doce botones ordenados por quintas desde re bemol hasta fa sostenido. Cada botón toca un bajo. Las lengüetas usan una estimación de flexión del acero con 202 GPa y 7850 kg/m³ supuestos. Las dos filas exteriores quedan a la vista. La apertura del fuelle determina el volumen. El modelo omite cubiertas, válvulas, correas y mecanismos de acordes.

La caja de bajos lleva doce [guías ciegas para los vástagos](../../reed-chest/docs/README.md). Tras cada alojamiento se conservan 3 mm de pared. La cara de la caja de agudos queda lisa.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 1 | [accordion-bellows](../../accordion-bellows/docs/README.md) | Make · Fabricar |
| 12 | [bass-button](../../bass-button/docs/README.md) | Make · Fabricar |
| 74 | [free-reed](../../free-reed/docs/README.md) | Buy · Comprar |
| 1 | [keyboard-bed](../../keyboard-bed/docs/README.md) | Make · Fabricar |
| 25 | [piano-key](../../piano-key/docs/README.md) | Make · Fabricar |
| 2 | [reed-chest](../../reed-chest/docs/README.md) | Make · Fabricar |
| 74 | [reed-plate](../../reed-plate/docs/README.md) | Buy · Comprar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Accordion · Acordeón](https://www.metmuseum.org/art/collection/search/502324) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Accordion · Acordeón](https://www.metmuseum.org/art/collection/search/500935) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Grinnell College Musical Instrument Collection, accordion](https://omeka-s.grinnell.edu/s/MusicalInstruments/item/2384)
- [Euphonics, free reeds and slot clearances](https://euphonics.org/11-6-free-reeds/)
- [ASEE, cantilever beam experiment](https://peer.asee.org/cantilever-beam-experiment.pdf#page=7) · First bending root / Primera raíz de flexión

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/accordion/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/accordion/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/accordion-model"
```
