# Prima balalaika · Balalaica prima

Two strings in unison and one a fourth above drive a triangular plate. The lower seam is straight and the back is flat in this cavity experiment.

Projected scale 441 mm. MIDI courses 64 / 64 / 69. A plus joins strings within one course. Every string has its own gauge in the assembly and a separate line from nut to bridge. Dimensions and material choices describe this numerical study. Pickup of local practices, fine compensation, tension, tie locations and neck reinforcement require direct observation.

The 3 [individual nuts](../../start-rider/docs/README.md#rising-strings) support the low rims of the inclined string ends. Match the gauges and speaking lines when changing strings.

[Assembly](assembly.json) · 44 components · 43 mates · CERN-OHL-W-2.0

## En español

Dos cuerdas al unísono y una a la cuarta superior excitan una tapa triangular. La costura inferior es recta y el fondo plano en este experimento de cavidad.

Escala proyectada de 441 mm. Órdenes MIDI 64 / 64 / 69. El signo más une cuerdas del mismo orden. Cada cuerda tiene calibre propio y una línea independiente de cejuela a puente. Medidas y materiales corresponden al estudio numérico. Prácticas locales, compensación, tensión, ligaduras y refuerzos requieren observación directa.

Las 3 [cejuelas individuales](../../start-rider/docs/README.md#cuerdas-ascendentes) apoyan los bordes inferiores de los extremos inclinados. Al cambiar las cuerdas, ajusta los calibres y las líneas vibrantes.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 23 | `fret-wire` · catalogue | Buy · Comprar |
| 3 | `instrument-string` · catalogue | Buy · Comprar |
| 1 | [course-head](../../course-head/docs/README.md) | Make · Fabricar |
| 1 | [course-neck](../../course-neck/docs/README.md) | Make · Fabricar |
| 1 | [delta-chamber](../../delta-chamber/docs/README.md) | Make · Fabricar |
| 1 | [delta-plate](../../delta-plate/docs/README.md) | Make · Fabricar |
| 3 | [end-rider](../../end-rider/docs/README.md) | Make · Fabricar |
| 1 | [fingerboard](../../fingerboard/docs/README.md) | Make · Fabricar |
| 3 | [guitar-brace](../../guitar-brace/docs/README.md) | Make · Fabricar |
| 1 | [saddle-rail](../../saddle-rail/docs/README.md) | Make · Fabricar |
| 3 | [start-rider](../../start-rider/docs/README.md) | Make · Fabricar |
| 3 | [string-peg](../../string-peg/docs/README.md) | Buy · Comprar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Prima balalaika dimensions](https://mid-east.com.pk/products/prima-balalaika)
- [Balalaika · Balalaica](https://www.metmuseum.org/art/collection/search/500937) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/balalaika/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/balalaika/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/balalaika-model"
```
