# Seven-string lyre · Lira de siete cuerdas

Seven unfretted strings fan from a curved frame to a three-foot bridge resting on a covered bowl.

A bowl instrument with a separate folded skin and an original seven-note setting from G3 to F4. The crossbar stands 8 mm above the rim. The speaking lines fan over the aperture and end 26 mm past its centre. The model leaves out the thongs, string tails and tuning knots. The pitch row is a test of an unfretted mechanism and makes no claim about historical tuning.

The 7 [individual nuts](../../start-rider/docs/README.md#rising-strings) support the low rims of the inclined string ends. Match the gauges and speaking lines when changing strings.

[Assembly](assembly.json) · 25 components · 24 mates · CERN-OHL-W-2.0

## En español

Siete cuerdas sin trastes convergen desde un marco curvo hasta un puente de tres pies sobre un cuenco cubierto.

Instrumento de cuenco con parche independiente y un ajuste original de siete notas de sol3 a fa4. El yugo se encuentra a 8 mm sobre el borde. El abanico de cuerdas cruza la abertura y termina 26 mm más allá del centro. Se omiten correas, colas y nudos de afinación. Las notas sirven para ensayar el mecanismo libre y no indican una afinación histórica.

Las 7 [cejuelas individuales](../../start-rider/docs/README.md#cuerdas-ascendentes) apoyan los bordes inferiores de los extremos inclinados. Al cambiar las cuerdas, ajusta los calibres y las líneas vibrantes.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 7 | `instrument-string` · catalogue | Buy · Comprar |
| 1 | [banjo-bridge](../../banjo-bridge/docs/README.md) | Make · Fabricar |
| 1 | [banjo-film](../../banjo-film/docs/README.md) | Buy · Comprar |
| 7 | [end-rider](../../end-rider/docs/README.md) | Make · Fabricar |
| 1 | [lyre-arms](../../lyre-arms/docs/README.md) | Make · Fabricar |
| 1 | [lyre-bowl](../../lyre-bowl/docs/README.md) | Make · Fabricar |
| 7 | [start-rider](../../start-rider/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Lyre · Lira](https://www.metmuseum.org/art/collection/search/500530) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Bowl lyre · Lira de cuenco](https://www.metmuseum.org/art/collection/search/501155) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [The acoustics of the Chelys](https://www.sciencedirect.com/science/article/pii/S0003682X11003069)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/lyre/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/lyre/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/lyre-model"
```
