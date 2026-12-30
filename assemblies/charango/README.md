# Charango · Charango

One Andean tuning with an octave in the middle pair and unisons in the other four courses. This study uses a waisted wooden body with an integral back.

Projected scale 336 mm. MIDI courses 67+67 / 72+72 / 64+76 / 69+69 / 76+76. A plus joins strings within one course. Every string has its own gauge in the assembly and a separate line from nut to bridge. Dimensions and material choices describe this numerical study. Pickup of local practices, fine compensation, tension, tie locations and neck reinforcement require direct observation.

[Assembly](assembly.json) · 68 components · 67 mates · CERN-OHL-W-2.0

## En español

Una afinación andina con octava en el par central y unísonos en los otros cuatro órdenes. Este estudio usa una caja de madera entallada con fondo integrado.

Escala proyectada de 336 mm. Órdenes MIDI 67+67 / 72+72 / 64+76 / 69+69 / 76+76. El signo más une cuerdas del mismo orden. Cada cuerda tiene calibre propio y una línea independiente de cejuela a puente. Medidas y materiales corresponden al estudio numérico. Prácticas locales, compensación, tensión, ligaduras y refuerzos requieren observación directa.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 17 | `fret-wire` · catalogue | Buy · Comprar |
| 10 | `instrument-string` · catalogue | Buy · Comprar |
| 1 | [course-head](../../course-head/docs/README.md) | Make · Fabricar |
| 1 | [course-neck](../../course-neck/docs/README.md) | Make · Fabricar |
| 10 | [end-rider](../../end-rider/docs/README.md) | Make · Fabricar |
| 1 | [fingerboard](../../fingerboard/docs/README.md) | Make · Fabricar |
| 5 | [guitar-brace](../../guitar-brace/docs/README.md) | Make · Fabricar |
| 1 | [saddle-rail](../../saddle-rail/docs/README.md) | Make · Fabricar |
| 10 | [start-rider](../../start-rider/docs/README.md) | Make · Fabricar |
| 10 | [string-peg](../../string-peg/docs/README.md) | Buy · Comprar |
| 1 | [waist-chamber](../../waist-chamber/docs/README.md) | Make · Fabricar |
| 1 | [waist-plate](../../waist-plate/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Charango, Grinnell College](https://omeka-s.grinnell.edu/s/MusicalInstruments/item/2116)
- [Charango](https://www.metmuseum.org/art/collection/search/501320) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/charango/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/charango/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/charango-model"
```
