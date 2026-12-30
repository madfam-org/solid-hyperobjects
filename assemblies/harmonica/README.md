# Harmonica · Armónica

Ten holes with separate blow and draw reeds.

Twenty brass tongues in a ten-channel layout. The tongue thickness varies with register. A first estimate of span uses the first cantilever resonance, 104 GPa and 8500 kg/m³ as modelling inputs. Each cell has a separate note under positive and negative pressure. The drawing places both banks outside to expose the reeds. Inside mounting, covers, rivets, valve behaviour and bends need separate treatment.

[Assembly](assembly.json) · 41 components · 40 mates · CERN-OHL-W-2.0

## En español

Diez celdas con lengüetas distintas para soplar y aspirar.

Veinte lengüetas de latón en diez canales. El espesor cambia según el registro. La estimación de longitud usa la primera resonancia en voladizo con 104 GPa y 8500 kg/m³ como hipótesis. Cada celda tiene una nota para presión positiva y otra para negativa. Ambas filas se muestran por fuera para ver las lengüetas. El montaje interior, las cubiertas, los remaches, las válvulas y los cambios de tono requieren un estudio aparte.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 20 | [free-reed](../../free-reed/docs/README.md) | Buy · Comprar |
| 1 | [harmonica-comb](../../harmonica-comb/docs/README.md) | Make · Fabricar |
| 20 | [reed-plate](../../reed-plate/docs/README.md) | Buy · Comprar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Harmonica · Armónica](https://www.metmuseum.org/art/collection/search/501241) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Euphonics, free reeds and slot clearances](https://euphonics.org/11-6-free-reeds/)
- [Yonberg, Richter layout](https://www.yonberg-harmonica.com/wp-content/uploads/2020/05/Richter-and-Solo-Tunings-1.pdf#page=1)
- [ASEE, cantilever beam experiment](https://peer.asee.org/cantilever-beam-experiment.pdf#page=7) · First bending root / Primera raíz de flexión

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/harmonica/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/harmonica/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/harmonica-model"
```
