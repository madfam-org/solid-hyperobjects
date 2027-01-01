# Concert zither · Cítara de concierto

Five melody strings cross twenty-nine crowns beside a bank of twenty-seven open strings. Both banks drive a common table.

Munich arrangement. The melody bank carries A4 A4 D4 G3 C3. The first twelve open strings follow fifths within the accompaniment register. Twelve bass strings run an octave below, followed by F1 E1 E-flat1. The narrow board takes separate movable crowns so that only the five strings above it change pitch. The projected lengths span 366 to 662 mm. Pegs, winding details and tail lengths are external.

The crown heights follow the open strings. They leave a progressively larger clearance toward the bridge and reduce the extra tension from pressing a string. The longitudinal positions retain the stated interval plan.

The 32 [individual nuts](../../start-rider/docs/README.md#rising-strings) support the low rims of the inclined string ends. Match the gauges and speaking lines when changing strings.

[Assembly](assembly.json) · 156 components · 155 mates · CERN-OHL-W-2.0

## En español

Cinco cuerdas melódicas cruzan veintinueve coronas junto a veintisiete cuerdas libres. Ambos bancos excitan la misma tapa.

Distribución de Múnich. Melodía en la4 la4 re4 sol3 do3. Las doce cuerdas de acompañamiento avanzan por quintas dentro de su registro. Las doce graves suenan una octava más abajo, seguidas de fa1 mi1 mi bemol1. Las coronas independientes del diapasón angosto sólo afectan las cinco cuerdas superiores. Longitudes proyectadas de 366 a 662 mm. Se omiten clavijas, entorchado y tramos posteriores.

Las alturas de los trastes siguen la línea de las cuerdas al aire. La holgura aumenta hacia el puente para limitar la tensión adicional al pisar la cuerda. Las posiciones a lo largo del mástil conservan los intervalos indicados.

Las 32 [cejuelas individuales](../../start-rider/docs/README.md#cuerdas-ascendentes) apoyan los bordes inferiores de los extremos inclinados. Al cambiar las cuerdas, ajusta los calibres y las líneas vibrantes.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 32 | `instrument-string` · catalogue | Buy · Comprar |
| 28 | [course-block](../../course-block/docs/README.md) | Make · Fabricar |
| 32 | [end-rider](../../end-rider/docs/README.md) | Make · Fabricar |
| 1 | [plain-fingerboard](../../plain-fingerboard/docs/README.md) | Make · Fabricar |
| 32 | [start-rider](../../start-rider/docs/README.md) | Make · Fabricar |
| 1 | [table-zither-rim](../../table-zither-rim/docs/README.md) | Make · Fabricar |
| 29 | [tied-crown](../../tied-crown/docs/README.md) | Make · Fabricar |
| 1 | [zither-table](../../zither-table/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Zither · Cítara](https://www.metmuseum.org/art/collection/search/501596) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Munich tuning](https://www.zither.us/index.php/zither.tuning)
- [Zither repair and construction](https://www.zither-virtuose.de/media/files/schwarzer-repair-log.pdf#page=31)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/zither/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/zither/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/zither-model"
```
