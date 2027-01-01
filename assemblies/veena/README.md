# Sarasvati veena · Vina Sarasvati

Four playing strings over twenty-four frets, three pulse strings along the side and a second resonator below the neck.

Sa at D3. D3 A2 D2 A1 and three pulse strings D3 A3 D4. The four main lengths project to 830 mm. Twenty-four brass crowns start at semitone positions. The lower resonator is a turned approximation with an air opening. The main bridge has a separate extended contact per string. The equivalent round port, fixed attachment, upper rest, wall sections, bracing, bridge relief and omissions of knots and peg tails define a numerical study. Compare with a maker’s instrument before inferring directional radiation or individual string tension.

The crown heights follow the open strings. They leave a progressively larger clearance toward the bridge and reduce the extra tension from pressing a string. The longitudinal positions retain the stated interval plan.

The 7 [individual nuts](../../start-rider/docs/README.md#rising-strings) support the low rims of the inclined string ends. Match the gauges and speaking lines when changing strings.

[Assembly](assembly.json) · 61 components · 60 mates · CERN-OHL-W-2.0

## En español

Cuatro cuerdas melódicas sobre veinticuatro trastes, tres de pulso al costado y un resonador secundario bajo el mástil.

Sa en re3. Re3 la2 re2 la1 y pulso re3 la3 re4. Las cuatro longitudes principales proyectan 830 mm. Veinticuatro coronas metálicas parten de semitonos. El resonador auxiliar se aproxima por un cuerpo torneado con abertura de aire. El puente tiene un contacto extendido para cada cuerda. El puerto redondo equivalente, unión fija, apoyo superior, espesores, barras, curvatura y omisión de nudos y tramos de clavijas definen el estudio numérico. Compara con un instrumento real antes de inferir radiación direccional o tensión.

Las alturas de los trastes siguen la línea de las cuerdas al aire. La holgura aumenta hacia el puente para limitar la tensión adicional al pisar la cuerda. Las posiciones a lo largo del mástil conservan los intervalos indicados.

Las 7 [cejuelas individuales](../../start-rider/docs/README.md#cuerdas-ascendentes) apoyan los bordes inferiores de los extremos inclinados. Al cambiar las cuerdas, ajusta los calibres y las líneas vibrantes.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 7 | `instrument-string` · catalogue | Buy · Comprar |
| 24 | [arched-stop](../../arched-stop/docs/README.md) | Make · Fabricar |
| 1 | [course-head](../../course-head/docs/README.md) | Make · Fabricar |
| 1 | [gourd-chamber](../../gourd-chamber/docs/README.md) | Make · Fabricar |
| 1 | [gourd-plate](../../gourd-plate/docs/README.md) | Make · Fabricar |
| 3 | [guitar-brace](../../guitar-brace/docs/README.md) | Make · Fabricar |
| 7 | [jawari-face](../../jawari-face/docs/README.md) | Make · Fabricar |
| 1 | [long-bridge](../../long-bridge/docs/README.md) | Make · Fabricar |
| 1 | [neck-gourd](../../neck-gourd/docs/README.md) | Make · Fabricar |
| 7 | [start-rider](../../start-rider/docs/README.md) | Make · Fabricar |
| 7 | [string-peg](../../string-peg/docs/README.md) | Buy · Comprar |
| 1 | [veena-beam](../../veena-beam/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Study of the Sarasvati Veena](https://www.extrica.com/article/16930)
- [Vina · Veena](https://www.metmuseum.org/art/collection/search/500773) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Extended bridge](https://www.extrica.com/article/21712)
- [Veena dimensions](https://raiithold.iith.ac.in/1812/1/ME13M1002.pdf#page=18)
- [String order](https://guitarsocialclub.com/en/blog/tuning/veena-tuning/)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/veena/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/veena/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/veena-model"
```
