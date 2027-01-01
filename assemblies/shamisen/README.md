# Shamisen · Shamisen

Three continuous playing lengths over two opposed skins, with an adjustable near-nut contact on the heaviest string.

Hon chōshi at C3 F3 C4 over a 760 mm projected run. The cross section assumes two skins of 0.546 mm. The ridge below the lowest wire is 12 mm from the nut. Its clearance controls the onset of buzzing. The bachi can also excite the front skin. The model excludes tail loops, the internal tenon and membrane pre-stress.

The 3 [individual nuts](../../start-rider/docs/README.md#rising-strings) support the low rims of the inclined string ends. Match the gauges and speaking lines when changing strings.

[Assembly](assembly.json) · 20 components · 19 mates · CERN-OHL-W-2.0

## En español

Tres longitudes continuas sobre dos membranas opuestas con contacto regulable bajo la cuerda grave cerca de la cejuela.

Hon chōshi en do3 fa3 do4 sobre 760 mm proyectados. Dos membranas de 0.546 mm. La corona bajo la cuerda grave se sitúa a 12 mm de la cejuela. Su holgura controla la vibración por contacto. El bachi puede golpear el parche. Se omiten lazadas, espiga interior y pretensión.

Las 3 [cejuelas individuales](../../start-rider/docs/README.md#cuerdas-ascendentes) apoyan los bordes inferiores de los extremos inclinados. Al cambiar las cuerdas, ajusta los calibres y las líneas vibrantes.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 3 | `instrument-string` · catalogue | Buy · Comprar |
| 1 | [course-head](../../course-head/docs/README.md) | Make · Fabricar |
| 1 | [course-neck](../../course-neck/docs/README.md) | Make · Fabricar |
| 3 | [end-rider](../../end-rider/docs/README.md) | Make · Fabricar |
| 1 | [plain-fingerboard](../../plain-fingerboard/docs/README.md) | Make · Fabricar |
| 1 | [sawari-contact](../../sawari-contact/docs/README.md) | Make · Fabricar |
| 1 | [shamisen-box](../../shamisen-box/docs/README.md) | Make · Fabricar |
| 2 | [shamisen-skin](../../shamisen-skin/docs/README.md) | Buy · Comprar |
| 1 | [skin-bridge](../../skin-bridge/docs/README.md) | Make · Fabricar |
| 3 | [start-rider](../../start-rider/docs/README.md) | Make · Fabricar |
| 3 | [string-peg](../../string-peg/docs/README.md) | Buy · Comprar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Shamisen](https://www.metmuseum.org/art/collection/search/500666) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Shamisen](https://www.metmuseum.org/art/collection/search/503054) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Grinnell College](https://omeka-s.grinnell.edu/s/MusicalInstruments/item/646)
- [Styles, Bachido](https://bachido.com/shamipedia/styles-of-shamisen/)
- [Tuning, Bachido](https://bachido.com/shamipedia/how-to-tune-the-shamisen/)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/shamisen/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/shamisen/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/shamisen-model"
```
