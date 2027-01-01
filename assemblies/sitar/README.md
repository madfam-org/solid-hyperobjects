# Sitar · Sitar

Four playing strings, three rhythm strings and thirteen sympathetic strings. The two decks have separate curved bearings.

Kharaj pancham study at C sharp. Main order F♯3 C♯3 G♯2 C♯2 with G♯3 C♯4 C♯5 for pulse. The lower strings begin independently and pass under twenty movable raised frets to a second bridge. The initial stop positions offer one major-scale layout with additional chromatic notes. Retie by ear for the actual pitch system. Bend the principal wire to reach pitches between these stops. The equivalent round port, fixed attachment, upper rest, wall sections, bracing, bridge relief and omissions of knots and peg tails define a numerical study. Compare with a maker’s instrument before inferring directional radiation or individual string tension.

The crown heights follow the open strings. They leave a progressively larger clearance toward the bridge and reduce the extra tension from pressing a string. The longitudinal positions retain the stated interval plan.

The 20 [individual nuts](../../start-rider/docs/README.md#rising-strings) support the low rims of the inclined string ends. Match the gauges and speaking lines when changing strings.

[Assembly](assembly.json) · 110 components · 109 mates · CERN-OHL-W-2.0

## En español

Cuatro cuerdas melódicas, tres rítmicas y trece simpáticas. Los dos puentes tienen superficies curvas independientes.

Estudio kharaj pancham en do sostenido. Orden principal fa♯3 do♯3 sol♯2 do♯2 y pulso sol♯3 do♯4 do♯5. Las cuerdas inferiores tienen salidas independientes y pasan bajo veinte trastes móviles a un segundo puente. Se propone una colocación inicial de escala mayor con notas cromáticas adicionales. Ajusta las ligaduras de oído y desplaza la cuerda para las alturas intermedias. El puerto redondo equivalente, unión fija, apoyo superior, espesores, barras, curvatura y omisión de nudos y tramos de clavijas definen el estudio numérico. Compara con un instrumento real antes de inferir radiación direccional o tensión.

Las alturas de los trastes siguen la línea de las cuerdas al aire. La holgura aumenta hacia el puente para limitar la tensión adicional al pisar la cuerda. Las posiciones a lo largo del mástil conservan los intervalos indicados.

Las 20 [cejuelas individuales](../../start-rider/docs/README.md#cuerdas-ascendentes) apoyan los bordes inferiores de los extremos inclinados. Al cambiar las cuerdas, ajusta los calibres y las líneas vibrantes.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 20 | `instrument-string` · catalogue | Buy · Comprar |
| 20 | [arched-stop](../../arched-stop/docs/README.md) | Make · Fabricar |
| 1 | [course-head](../../course-head/docs/README.md) | Make · Fabricar |
| 1 | [gourd-chamber](../../gourd-chamber/docs/README.md) | Make · Fabricar |
| 1 | [gourd-plate](../../gourd-plate/docs/README.md) | Make · Fabricar |
| 3 | [guitar-brace](../../guitar-brace/docs/README.md) | Make · Fabricar |
| 20 | [jawari-face](../../jawari-face/docs/README.md) | Make · Fabricar |
| 2 | [long-bridge](../../long-bridge/docs/README.md) | Make · Fabricar |
| 1 | [neck-gourd](../../neck-gourd/docs/README.md) | Make · Fabricar |
| 1 | [sitar-beam](../../sitar-beam/docs/README.md) | Make · Fabricar |
| 20 | [start-rider](../../start-rider/docs/README.md) | Make · Fabricar |
| 20 | [string-peg](../../string-peg/docs/README.md) | Buy · Comprar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Sitar, Grinnell College](https://omeka-s.grinnell.edu/s/MusicalInstruments/item/631)
- [Sitar](https://www.metmuseum.org/art/collection/search/500750) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Pitch and gauges](https://www.india-instruments.com/tuning-strings.html)
- [Scale length and strings](https://ragajunglism.org/ragas/instruments/sitar/)
- [Movable frets](https://kksongs.org/sitar/note_names.html)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/sitar/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/sitar/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/sitar-model"
```
