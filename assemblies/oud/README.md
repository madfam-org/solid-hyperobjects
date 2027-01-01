# Oud · Laúd árabe

A single bass and five paired courses cross a continuous unfretted board. This configuration uses one large open soundhole. A maker can study the effect of a rose separately.

Projected scale 606 mm. MIDI courses 36 / 41+41 / 45+45 / 50+50 / 55+55 / 60+60. A plus joins strings within one course. Every string has its own gauge in the assembly and a separate line from nut to bridge. Dimensions and material choices describe this numerical study. Pickup of local practices, fine compensation, tension, tie locations and neck reinforcement require direct observation.

The 11 [individual nuts](../../start-rider/docs/README.md#rising-strings) support the low rims of the inclined string ends. Match the gauges and speaking lines when changing strings.

[Assembly](assembly.json) · 53 components · 52 mates · CERN-OHL-W-2.0

## En español

Un bajo sencillo y cinco órdenes dobles recorren el diapasón sin trastes. Esta configuración usa una sola boca grande abierta. La influencia de la roseta se puede estudiar por separado.

Escala proyectada de 606 mm. Órdenes MIDI 36 / 41+41 / 45+45 / 50+50 / 55+55 / 60+60. El signo más une cuerdas del mismo orden. Cada cuerda tiene calibre propio y una línea independiente de cejuela a puente. Medidas y materiales corresponden al estudio numérico. Prácticas locales, compensación, tensión, ligaduras y refuerzos requieren observación directa.

Las 11 [cejuelas individuales](../../start-rider/docs/README.md#cuerdas-ascendentes) apoyan los bordes inferiores de los extremos inclinados. Al cambiar las cuerdas, ajusta los calibres y las líneas vibrantes.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 11 | `instrument-string` · catalogue | Buy · Comprar |
| 1 | [course-head](../../course-head/docs/README.md) | Make · Fabricar |
| 1 | [course-neck](../../course-neck/docs/README.md) | Make · Fabricar |
| 11 | [end-rider](../../end-rider/docs/README.md) | Make · Fabricar |
| 3 | [guitar-brace](../../guitar-brace/docs/README.md) | Make · Fabricar |
| 1 | [pear-chamber](../../pear-chamber/docs/README.md) | Make · Fabricar |
| 1 | [pear-plate](../../pear-plate/docs/README.md) | Make · Fabricar |
| 1 | [plain-fingerboard](../../plain-fingerboard/docs/README.md) | Make · Fabricar |
| 1 | [saddle-rail](../../saddle-rail/docs/README.md) | Make · Fabricar |
| 11 | [start-rider](../../start-rider/docs/README.md) | Make · Fabricar |
| 11 | [string-peg](../../string-peg/docs/README.md) | Buy · Comprar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Oud string set and gauges](https://www.daddario.com/products/arabic-oud-strings-ej95a)
- [Oud · Laúd árabe](https://www.metmuseum.org/art/collection/search/500526) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/oud/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/oud/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/oud-model"
```
