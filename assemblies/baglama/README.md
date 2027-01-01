# Short-neck bağlama · Bağlama de mástil corto

Three courses over nineteen movable ties. The lower and upper sets each include a wound octave string.

A projected scale of 700 mm. Top to bottom A2+A3, G3+G3 and D3+D4+D4 in one transposition of bağlama düzeni. Five extra crowns start at 150, 350, 650, 850 and 1050 cents. These are editable test points for the instrument. Retie to match a practice or a measured reference. The round port approximates one opening in a ribbed bowl.

The 7 [individual nuts](../../start-rider/docs/README.md#rising-strings) support the low rims of the inclined string ends. Match the gauges and speaking lines when changing strings.

[Assembly](assembly.json) · 56 components · 55 mates · CERN-OHL-W-2.0

## En español

Tres órdenes sobre diecinueve ligaduras móviles. Los órdenes inferior y superior incluyen una cuerda entorchada a la octava.

Escala proyectada de 700 mm. De arriba hacia abajo la2+la3, sol3+sol3 y re3+re4+re4 en una transposición de bağlama düzeni. Cinco coronas extra parten de 150, 350, 650, 850 y 1050 cents. Son puntos de prueba editables. Reubica las ligaduras según la práctica o las medidas. El puerto circular aproxima una abertura de caja de costillas.

Las 7 [cejuelas individuales](../../start-rider/docs/README.md#cuerdas-ascendentes) apoyan los bordes inferiores de los extremos inclinados. Al cambiar las cuerdas, ajusta los calibres y las líneas vibrantes.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 7 | `instrument-string` · catalogue | Buy · Comprar |
| 1 | [course-head](../../course-head/docs/README.md) | Make · Fabricar |
| 1 | [course-neck](../../course-neck/docs/README.md) | Make · Fabricar |
| 7 | [end-rider](../../end-rider/docs/README.md) | Make · Fabricar |
| 3 | [guitar-brace](../../guitar-brace/docs/README.md) | Make · Fabricar |
| 1 | [pear-chamber](../../pear-chamber/docs/README.md) | Make · Fabricar |
| 1 | [pear-plate](../../pear-plate/docs/README.md) | Make · Fabricar |
| 1 | [plain-fingerboard](../../plain-fingerboard/docs/README.md) | Make · Fabricar |
| 1 | [saddle-rail](../../saddle-rail/docs/README.md) | Make · Fabricar |
| 7 | [start-rider](../../start-rider/docs/README.md) | Make · Fabricar |
| 7 | [string-peg](../../string-peg/docs/README.md) | Buy · Comprar |
| 19 | [tied-crown](../../tied-crown/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Saz · Bağlama](https://www.metmuseum.org/art/collection/search/500968) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [String order and octave courses](https://starakor.com/en/blog/baglama-akort-duzenleri)
- [Perde layout](https://dizek.app/en/baglama-frets-chart/)
- [Turkish Ministry of Education, neck setup](https://megep.meb.gov.tr/mte_program_modul/moduller_pdf/Ba%C4%9Flama%20Ailesi%20Perde%20Ve%20Genel%20Ayarlar%C4%B1.pdf#page=12)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/baglama/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/baglama/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/baglama-model"
```
