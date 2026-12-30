# Qanun · Qanun

A trapezoidal table, four independent patches below the bridge and twenty-six triple courses. Each pitch lever has its own position and travel.

Twenty-six courses from G2 to D6 using the pitch plan described by Bassem Alkhouri. Each open pitch describes the longest available string with all levers lowered. For each course the natural pitch can require a mandal. Inner rows use steps of 50 cents. The lowest three adjustable rows and final D use whole semitones. Verify local lever intervals and membrane tension on the actual instrument. The study omits afterlengths and the linkage behind the moving crowns.

[Assembly](assembly.json) · 358 components · 357 mates · CERN-OHL-W-2.0

## En español

Tapa trapezoidal, cuatro parches independientes bajo el puente y veintiséis órdenes triples. Cada palanca tiene posición y recorrido propios.

Veintiséis órdenes de sol2 a re6 según la descripción de Bassem Alkhouri. La afinación al aire designa la longitud máxima con palancas bajas. La nota natural puede exigir palanca. Las filas interiores avanzan en pasos de 50 cents. Las tres primeras filas ajustables y el último re usan semitonos enteros. Verifica intervalos locales y tensión de membranas en el instrumento real. Se omiten tramos posteriores y mecanismos tras las coronas móviles.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 78 | `instrument-string` · catalogue | Buy · Comprar |
| 4 | [bridge-skin](../../bridge-skin/docs/README.md) | Buy · Comprar |
| 78 | [end-rider](../../end-rider/docs/README.md) | Make · Fabricar |
| 91 | [mandal](../../mandal/docs/README.md) | Buy · Comprar |
| 26 | [mandal-bed](../../mandal-bed/docs/README.md) | Make · Fabricar |
| 1 | [qanun-bridge](../../qanun-bridge/docs/README.md) | Make · Fabricar |
| 1 | [qanun-table](../../qanun-table/docs/README.md) | Make · Fabricar |
| 78 | [start-rider](../../start-rider/docs/README.md) | Make · Fabricar |
| 1 | [table-zither-rim](../../table-zither-rim/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Qānūn](https://www.metmuseum.org/art/collection/search/500573) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Qānūn](https://www.metmuseum.org/art/collection/search/500957) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Bassem Alkhouri, pitches and mandals](https://www.atlasensemble.nl/assets/files/instruments/Qanun/Qanun%20by%20Bassem%20Alkhouri.pdf#page=1)
- [Strings and membranes](https://themuslimpost.org/features-perspectives/qanun-instrument-how-strings-bridge-plectra-mandal-levers-work)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/qanun/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/qanun/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/qanun-model"
```
