# Reed organ · Armonio

Two pressure ranks on a single four-octave manual.

Two banks of 49 brass reeds. At each key one sounds at concert pitch, the other an octave lower. The two row names identify the upper and lower mouths of a shared chest. Both ranks speak on pressure. A first estimate of reed span uses E = 104 GPa and ρ = 8500 kg/m³. Both rows are exposed. The valves, stops and pallet transmission are abstracted.

[Assembly](assembly.json) · 249 components · 248 mates · CERN-OHL-W-2.0

## En español

Dos juegos de presión con un teclado de cuatro octavas.

Dos juegos de 49 lengüetas de latón. Una suena al unísono y la otra una octava más grave. Las filas corresponden a las bocas superior e inferior de un secreto común. Ambas suenan por presión. La primera estimación usa E = 104 GPa y ρ = 8500 kg/m³. Ambas filas quedan a la vista. Se simplifican las válvulas, los registros y la transmisión de las ventillas.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 1 | [accordion-bellows](../../accordion-bellows/docs/README.md) | Make · Fabricar |
| 98 | [free-reed](../../free-reed/docs/README.md) | Buy · Comprar |
| 1 | [keyboard-bed](../../keyboard-bed/docs/README.md) | Make · Fabricar |
| 49 | [piano-key](../../piano-key/docs/README.md) | Make · Fabricar |
| 1 | [reed-chest](../../reed-chest/docs/README.md) | Make · Fabricar |
| 98 | [reed-plate](../../reed-plate/docs/README.md) | Buy · Comprar |
| 1 | [wind-pump](../../wind-pump/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Book harmonium · Armonio de libro](https://www.metmuseum.org/art/collection/search/500531) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [ASEE, cantilever beam experiment](https://peer.asee.org/cantilever-beam-experiment.pdf#page=7) · First bending root / Primera raíz de flexión
- [Euphonics, free reeds and slot clearances](https://euphonics.org/11-6-free-reeds/)
- [PASK, keyboard sizes](https://paskpiano.org/about/). A conventional octave spans about 165 mm. / Una octava convencional mide unos 165 mm.

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/reed-organ/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/reed-organ/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/reed-organ-model"
```
