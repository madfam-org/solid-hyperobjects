# Five-string banjo · Banjo de cinco cuerdas

Four long strings and a short high string drive a floating bridge on an open cylindrical pot.

Open G. D3 G3 B3 D4 and a high G4 bearing on the fifth fret. Board frets one through five provide no additional notes for that drone. The membrane spans a 279.4 mm rim and transmits bridge motion through three discrete feet. This study omits tension hardware, a back resonator and the length after the bridge.

Individual saddle heights and wire lengths set a low action for the model. The setup limits the pitch rise from fretting. A real instrument still requires adjustment of relief and compensation.

The 4 [individual nuts](../../start-rider/docs/README.md#rising-strings) support the low rims of the inclined string ends. Match the gauges and speaking lines when changing strings. The short fifth string still starts at fret five.

[Assembly](assembly.json) · 48 components · 47 mates · CERN-OHL-W-2.0

## En español

Cuatro cuerdas largas y una quinta corta y aguda excitan un puente flotante sobre una caja cilíndrica abierta.

Sol abierto. Re3 sol3 si3 re4 y un sol4 agudo que descansa en el quinto traste. Los trastes uno a cinco no dan notas adicionales al bordón. El parche cubre un aro de 279.4 mm y recibe movimiento en tres pies distintos. Se omiten tensores, resonador posterior y tramo tras el puente.

Las alturas de las selletas y las longitudes de las cuerdas definen una acción baja que limita la subida de tono al pisar los trastes. Un instrumento real aún requiere ajustes de curvatura y compensación.

Las 4 [cejuelas individuales](../../start-rider/docs/README.md#cuerdas-ascendentes) apoyan los bordes inferiores de los extremos inclinados. Al cambiar las cuerdas, ajusta los calibres y las líneas vibrantes. La quinta cuerda corta sigue apoyada en el quinto traste.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 22 | `fret-wire` · catalogue | Buy · Comprar |
| 5 | `instrument-string` · catalogue | Buy · Comprar |
| 1 | [banjo-bridge](../../banjo-bridge/docs/README.md) | Make · Fabricar |
| 1 | [banjo-film](../../banjo-film/docs/README.md) | Buy · Comprar |
| 1 | [banjo-neck](../../banjo-neck/docs/README.md) | Make · Fabricar |
| 1 | [counterhoop](../../counterhoop/docs/README.md) | Make · Fabricar |
| 1 | [course-head](../../course-head/docs/README.md) | Make · Fabricar |
| 5 | [end-rider](../../end-rider/docs/README.md) | Make · Fabricar |
| 1 | [fingerboard](../../fingerboard/docs/README.md) | Make · Fabricar |
| 1 | [open-pot](../../open-pot/docs/README.md) | Make · Fabricar |
| 4 | [start-rider](../../start-rider/docs/README.md) | Make · Fabricar |
| 5 | [string-peg](../../string-peg/docs/README.md) | Buy · Comprar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Five-string banjo, Grinnell College](https://omeka-s.grinnell.edu/s/MusicalInstruments/item/653)
- [Banjo](https://www.metmuseum.org/art/collection/search/501167) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Circular membranes, HyperPhysics](https://www.hyperphysics.gsu.edu/hbase/Music/cirmem.html) · Modes / Modos

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/banjo/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/banjo/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/banjo-model"
```
