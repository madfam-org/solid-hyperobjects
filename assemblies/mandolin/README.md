# Mandolin · Mandolina

Four pairs in unison. A rounded bowl and one transverse brace on each side of the port support the short steel courses.

Projected scale 350 mm. MIDI courses 55+55 / 62+62 / 69+69 / 76+76. A plus joins strings within one course. Every string has its own gauge in the assembly and a separate line from nut to bridge. Dimensions and material choices describe this numerical study. Pickup of local practices, fine compensation, tension, tie locations and neck reinforcement require direct observation.

Individual saddle heights and wire lengths set a low action for the model. The setup limits the pitch rise from fretting. A real instrument still requires adjustment of relief and compensation.

The 8 [individual nuts](../../start-rider/docs/README.md#rising-strings) support the low rims of the inclined string ends. Match the gauges and speaking lines when changing strings.

[Assembly](assembly.json) · 61 components · 60 mates · CERN-OHL-W-2.0

## En español

Cuatro órdenes al unísono. Un fondo curvo y un travesaño a cada lado de la boca sostienen los órdenes cortos de acero.

Escala proyectada de 350 mm. Órdenes MIDI 55+55 / 62+62 / 69+69 / 76+76. El signo más une cuerdas del mismo orden. Cada cuerda tiene calibre propio y una línea independiente de cejuela a puente. Medidas y materiales corresponden al estudio numérico. Prácticas locales, compensación, tensión, ligaduras y refuerzos requieren observación directa.

Las alturas de las selletas y las longitudes de las cuerdas definen una acción baja que limita la subida de tono al pisar los trastes. Un instrumento real aún requiere ajustes de curvatura y compensación.

Las 8 [cejuelas individuales](../../start-rider/docs/README.md#cuerdas-ascendentes) apoyan los bordes inferiores de los extremos inclinados. Al cambiar las cuerdas, ajusta los calibres y las líneas vibrantes.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 19 | `fret-wire` · catalogue | Buy · Comprar |
| 8 | `instrument-string` · catalogue | Buy · Comprar |
| 1 | [course-head](../../course-head/docs/README.md) | Make · Fabricar |
| 1 | [course-neck](../../course-neck/docs/README.md) | Make · Fabricar |
| 8 | [end-rider](../../end-rider/docs/README.md) | Make · Fabricar |
| 1 | [fingerboard](../../fingerboard/docs/README.md) | Make · Fabricar |
| 4 | [guitar-brace](../../guitar-brace/docs/README.md) | Make · Fabricar |
| 1 | [pear-chamber](../../pear-chamber/docs/README.md) | Make · Fabricar |
| 1 | [pear-plate](../../pear-plate/docs/README.md) | Make · Fabricar |
| 1 | [saddle-rail](../../saddle-rail/docs/README.md) | Make · Fabricar |
| 8 | [start-rider](../../start-rider/docs/README.md) | Make · Fabricar |
| 8 | [string-peg](../../string-peg/docs/README.md) | Buy · Comprar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Mandolin gauges and pitches](https://www.daddario.com/en-gb/products/ej74-mandolin-strings-phosphor-bronze-medium-11-40)
- [Mandolin · Mandolina](https://www.metmuseum.org/art/collection/search/500548) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/mandolin/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/mandolin/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/mandolin-model"
```
