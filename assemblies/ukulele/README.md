# Ukulele · Ukelele

A four-string re-entrant instrument with a 381 mm projected scale.

The 15 inch projected scale is 381 mm. Re-entrant G4, C4, E4 and A4 use nominal nylon gauges .028, .0403, .0322 and .028 inch. The speaking lengths account for the change of height and spread at the bridge. Three transverse bars and three short bridge braces stiffen the 1.96 mm plate. The body combines sides and back. The tuning machines and rail indicate fitting envelopes.

Each [nut slot](../../string-nut/docs/README.md#fitted-seats) supports the lower rim of its string at the nominal action. When changing the string set or neck, match the gauges, scale, endpoint heights, spreads and board thickness in the nut settings. Check the loaded action separately.

[Assembly](assembly.json) · 42 components · 41 mates · CERN-OHL-W-2.0

## En español

Instrumento de cuatro cuerdas con afinación reentrante y escala proyectada de 381 mm.

La escala proyectada de 15 pulgadas mide 381 mm. Las notas reentrantes sol4, do4, mi4 y la4 usan calibres nominales de nailon de 0,028, 0,0403, 0,0322 y 0,028 pulgadas. El largo vibrante incluye altura y separación en el puente. Tres travesaños y tres barras cortas refuerzan la tapa de 1,96 mm. La caja integra aros y fondo. Las clavijas y el puente indican envolventes de montaje.

Cada [ranura de la cejuela](../../string-nut/docs/README.md#apoyos-individuales) sostiene el borde inferior de su cuerda a la altura nominal. Si cambias el encordado o el mástil, ajusta los calibres, la escala, las alturas y separaciones de los extremos y el espesor del diapasón en la cejuela. Comprueba la acción bajo tensión por separado.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 18 | `fret-wire` · catalogue | Buy · Comprar |
| 4 | `instrument-string` · catalogue | Buy · Comprar |
| 4 | `tuning-machine` · catalogue | Buy · Comprar |
| 4 | [end-rider](../../end-rider/docs/README.md) | Make · Fabricar |
| 1 | [fingerboard](../../fingerboard/docs/README.md) | Make · Fabricar |
| 1 | [fretted-neck](../../fretted-neck/docs/README.md) | Make · Fabricar |
| 6 | [guitar-brace](../../guitar-brace/docs/README.md) | Make · Fabricar |
| 1 | [saddle-rail](../../saddle-rail/docs/README.md) | Make · Fabricar |
| 1 | [string-nut](../../string-nut/docs/README.md) | Make · Fabricar |
| 1 | [waist-chamber](../../waist-chamber/docs/README.md) | Make · Fabricar |
| 1 | [waist-plate](../../waist-plate/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Ukulele sizes and lengths](https://ukulelemagazine.com/lessons/which-size-ukulele-is-right-for-you)
- [Concert ukulele gauges and pitches](https://www.daddario.com/en-gb/products/ej65c-pro-arte-custom-extruded-ukulele-strings-concert)
- [Ukulele · Ukelele](https://www.metmuseum.org/art/collection/search/501343) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/ukulele/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/ukulele/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/ukulele-model"
```
