# Violin · Violín

A four-string instrument with a graduated arch, fitted post, bass bar and two-foot bridge.

The body is 355 mm long. Its two arches use 35 transverse sections, with a 15 mm front rise and a 15.5 mm back rise. The neck and body stops are 130 and 195 mm. Four fanned lines measure 328.22 to 328.60 mm between the bearing axes. Designed clearance to the string underside at the end of the board runs from 4.8 mm on the bass side to 3.12 mm on the treble side. Open MIDI keys run 55, 62, 69, 76. The second string from the treble side crosses the bridge at 158 degrees including its lateral displacement. The four short lengths beyond the bridge are extensions of the same strings. A narrow flat area at the arch crest sets the post and bridge seats. The shaft envelopes omit winding, strings beyond the nut, fine tuners and any support for the player.

The 4 [individual nuts](../../start-rider/docs/README.md#rising-strings) support the low rims of the inclined string ends. Match the gauges and speaking lines when changing strings.

[Assembly](assembly.json) · 34 components · 34 mates · CERN-OHL-W-2.0

## En español

Instrumento de cuatro cuerdas con bóveda graduada, alma ajustada, barra armónica y puente de dos pies.

La caja mide 355 mm. Las dos bóvedas usan 35 secciones, con elevaciones de 15 mm en la tapa y 15.5 mm en el fondo. Las mensuras del cuello y de la caja son 130 y 195 mm. Las cuatro líneas abiertas en abanico miden de 328.22 a 328.60 mm entre apoyos. La separación prevista al final del diapasón va de 4.8 mm en los graves a 3.12 mm en los agudos. Las cuerdas al aire usan las notas MIDI 55, 62, 69, 76. La segunda cuerda desde el lado agudo forma un ángulo de 158 grados sobre el puente con el desplazamiento lateral incluido. Los cuatro tramos cortos tras el puente prolongan las mismas cuerdas. Una franja plana en la corona permite asentar alma y puente. Se omiten el entorchado, las cuerdas tras la cejuela, los microafinadores y los apoyos del intérprete.

Las 4 [cejuelas individuales](../../start-rider/docs/README.md#cuerdas-ascendentes) apoyan los bordes inferiores de los extremos inclinados. Al cambiar las cuerdas, ajusta los calibres y las líneas vibrantes.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 8 | `instrument-string` · catalogue | Buy · Comprar |
| 1 | [bass-bar](../../bass-bar/docs/README.md) | Make · Fabricar |
| 1 | [bowed-back](../../bowed-back/docs/README.md) | Make · Fabricar |
| 1 | [bowed-belly](../../bowed-belly/docs/README.md) | Make · Fabricar |
| 1 | [bowed-bridge](../../bowed-bridge/docs/README.md) | Make · Fabricar |
| 1 | [bowed-fingerboard](../../bowed-fingerboard/docs/README.md) | Make · Fabricar |
| 1 | [bowed-neck](../../bowed-neck/docs/README.md) | Make · Fabricar |
| 1 | [bowed-ribs](../../bowed-ribs/docs/README.md) | Make · Fabricar |
| 4 | [end-rider](../../end-rider/docs/README.md) | Make · Fabricar |
| 1 | [raised-tailpiece](../../raised-tailpiece/docs/README.md) | Make · Fabricar |
| 1 | [scrolled-box](../../scrolled-box/docs/README.md) | Make · Fabricar |
| 1 | [sound-post](../../sound-post/docs/README.md) | Make · Fabricar |
| 4 | [start-rider](../../start-rider/docs/README.md) | Make · Fabricar |
| 4 | [string-peg](../../string-peg/docs/README.md) | Buy · Comprar |
| 4 | [tail-stud](../../tail-stud/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [String and stop lengths, Violectra](https://www.violectra.co.uk/specifications/) · Dimensional references / Referencias de longitud
- [Instrument measurements, Lashof Violins](https://www.lashofviolins.com/useful-measurements.htm) · Neck and body stops / Mensura del cuello y caja
- [Ruschil, workshop averages](https://www.ruschil.com/violin-measurements) · Violin / Violín
- [Table of useful measurements, angle over bridge](https://manuals.plus/m/d418cdfeb38b9cabfe3b37eed35080e0e4351c8230459dd9de79a44f2b8664c8.pdf#page=1)
- [J. Woodhouse, Euphonics 7.6](https://euphonics.org/7-6-tonal-adjustment-in-the-violin-the-soundpost/) · Post position / Posición del alma
- [J. Woodhouse, Euphonics 5.3](https://euphonics.org/5-3-signature-modes-and-formants/) · Body modes / Modos de caja
- [Shell and solid violin model](https://vibsys.put.poznan.pl/_journal/2020-31-3/articles/vibsys_2020308.pdf) · Plates / Placas

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/violin/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/violin/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/violin-model"
```
