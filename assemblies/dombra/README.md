# Dombra · Dombra

Two strings a fourth apart. The nineteen movable ties start at equally spaced semitones in pitch as one test setting. Retie them at documented local intervals for a particular practice. The board permits continuous position measurement.

Projected scale 715 mm. MIDI courses 50 / 55. A plus joins strings within one course. Every string has its own gauge in the assembly and a separate line from nut to bridge. Dimensions and material choices describe this numerical study. Pickup of local practices, fine compensation, tension, tie locations and neck reinforcement require direct observation.

The 2 [individual nuts](../../start-rider/docs/README.md#rising-strings) support the low rims of the inclined string ends. Match the gauges and speaking lines when changing strings.

[Assembly](assembly.json) · 37 components · 36 mates · CERN-OHL-W-2.0

## En español

Dos cuerdas a distancia de cuarta. Las diecinueve ligaduras móviles parten de semitonos iguales como prueba. Ajusta las ligaduras a los intervalos documentados de la práctica local. El diapasón permite medir posiciones continuas.

Escala proyectada de 715 mm. Órdenes MIDI 50 / 55. El signo más une cuerdas del mismo orden. Cada cuerda tiene calibre propio y una línea independiente de cejuela a puente. Medidas y materiales corresponden al estudio numérico. Prácticas locales, compensación, tensión, ligaduras y refuerzos requieren observación directa.

Las 2 [cejuelas individuales](../../start-rider/docs/README.md#cuerdas-ascendentes) apoyan los bordes inferiores de los extremos inclinados. Al cambiar las cuerdas, ajusta los calibres y las líneas vibrantes.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 2 | `instrument-string` · catalogue | Buy · Comprar |
| 1 | [course-head](../../course-head/docs/README.md) | Make · Fabricar |
| 1 | [course-neck](../../course-neck/docs/README.md) | Make · Fabricar |
| 2 | [end-rider](../../end-rider/docs/README.md) | Make · Fabricar |
| 4 | [guitar-brace](../../guitar-brace/docs/README.md) | Make · Fabricar |
| 1 | [pear-chamber](../../pear-chamber/docs/README.md) | Make · Fabricar |
| 1 | [pear-plate](../../pear-plate/docs/README.md) | Make · Fabricar |
| 1 | [plain-fingerboard](../../plain-fingerboard/docs/README.md) | Make · Fabricar |
| 1 | [saddle-rail](../../saddle-rail/docs/README.md) | Make · Fabricar |
| 2 | [start-rider](../../start-rider/docs/README.md) | Make · Fabricar |
| 2 | [string-peg](../../string-peg/docs/README.md) | Buy · Comprar |
| 19 | [tied-crown](../../tied-crown/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Kazakh dombra, WMIC](https://wmic.net/kazakhstan-dombra/)
- [Kazakh dombra, pitch and scale](https://rmebrk.kz/journals/5231/8634.pdf#page=199)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/dombra/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/dombra/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/dombra-model"
```
