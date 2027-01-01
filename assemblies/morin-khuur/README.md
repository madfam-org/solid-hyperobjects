# Morin khuur · Morin khuur

Two bowed strings above a trapezoidal wooden box. The strings are stopped from the side and stand well clear of the neck.

F3 and B-flat3 over 678 mm projected. Each bundle is represented by its effective outer envelope. An offset post reaches the back. The model uses two oval ports, a geometric horse profile and a modern wooden table. Bow hair, string bundles, local side pressure and tail lengths need measurements.

The 2 [individual nuts](../../start-rider/docs/README.md#rising-strings) support the low rims of the inclined string ends. Match the gauges and speaking lines when changing strings.

[Assembly](assembly.json) · 14 components · 13 mates · CERN-OHL-W-2.0

## En español

Dos cuerdas frotadas sobre caja trapezoidal de madera. Los dedos acortan las cuerdas por el lado y queda espacio sobre el mástil.

Fa3 y si bemol3 sobre 678 mm proyectados. Cada haz se representa por su envolvente exterior. Un alma desplazada llega al fondo. El modelo lleva dos aberturas ovales, caballo geométrico y tapa moderna de madera. Se deben medir crin, haces, presión lateral y tramos posteriores.

Las 2 [cejuelas individuales](../../start-rider/docs/README.md#cuerdas-ascendentes) apoyan los bordes inferiores de los extremos inclinados. Al cambiar las cuerdas, ajusta los calibres y las líneas vibrantes.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 2 | `instrument-string` · catalogue | Buy · Comprar |
| 1 | [bowed-bridge](../../bowed-bridge/docs/README.md) | Make · Fabricar |
| 1 | [course-neck](../../course-neck/docs/README.md) | Make · Fabricar |
| 2 | [end-rider](../../end-rider/docs/README.md) | Make · Fabricar |
| 1 | [horse-pegbox](../../horse-pegbox/docs/README.md) | Make · Fabricar |
| 1 | [morin-box](../../morin-box/docs/README.md) | Make · Fabricar |
| 1 | [morin-plate](../../morin-plate/docs/README.md) | Make · Fabricar |
| 1 | [sound-post](../../sound-post/docs/README.md) | Make · Fabricar |
| 2 | [start-rider](../../start-rider/docs/README.md) | Make · Fabricar |
| 2 | [string-peg](../../string-peg/docs/README.md) | Buy · Comprar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Morin Khuur](https://www.metmuseum.org/art/collection/search/503992) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Morin Khuur](https://www.metmuseum.org/art/collection/search/503800) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Museum, Würzburg, DE 543](https://www.musikwissenschaft.uni-wuerzburg.de/musikinstrumente/bestand/inventarliste/de543-morin-khuur/)
- [Tuning and setup](https://uuguul.com/learn/morin-khuur/)
- [Pitch and technique](https://morinkhuursg.wordpress.com/2025/04/08/styles-of-the-morin-khuur/)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/morin-khuur/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/morin-khuur/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/morin-khuur-model"
```
