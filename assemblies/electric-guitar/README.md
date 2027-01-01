# Electric guitar · Guitarra eléctrica

A solid body with a tapered neck and two independently positioned blade pickups.

Projected length 647.7 mm, 22 equal-tempered frets, 52 mm bridge spread. Open MIDI notes 64, 59, 55, 50, 45, 40 run from the treble side. The nominal gauge sequence 10, 13, 17, 25, 35, 45 is in thousandths of an inch. Both twin-blade pickups sit below the actual fanned wires. Bridge offsets are 117.04 and 46.04 mm. Use the two blade positions and widths separately in the transduction calculation. The rear cavity is open for study. Electronics, shielding, fasteners and neck reinforcement stock need separate specifications.

Individual saddle heights and wire lengths set a low action for the model. The setup limits the pitch rise from fretting. A real instrument still requires adjustment of relief and compensation.

Each [nut slot](../../string-nut/docs/README.md#fitted-seats) supports the lower rim of its string at the nominal action. When changing the string set or neck, match the gauges, scale, endpoint heights, spreads and board thickness in the nut settings. Check the loaded action separately.

[Assembly](assembly.json) · 50 components · 49 mates · CERN-OHL-W-2.0

## En español

Cuerpo macizo con mástil ahusado y dos pastillas de cuchilla de posición independiente.

Longitud proyectada de 647.7 mm, 22 trastes temperados, separación total de 52 mm en el puente. Las notas MIDI al aire 64, 59, 55, 50, 45, 40 parten del lado agudo. La secuencia de calibres 10, 13, 17, 25, 35, 45 se indica en milésimas de pulgada. Las dos pastillas quedan bajo las cuerdas en abanico, a 117.04 y 46.04 mm del puente. Usa posición y ancho de cada cuchilla para calcular la captación. La cavidad trasera queda abierta. Electrónica, blindaje, tornillería y refuerzo del mástil requieren especificaciones aparte.

Las alturas de las selletas y las longitudes de las cuerdas definen una acción baja que limita la subida de tono al pisar los trastes. Un instrumento real aún requiere ajustes de curvatura y compensación.

Cada [ranura de la cejuela](../../string-nut/docs/README.md#apoyos-individuales) sostiene el borde inferior de su cuerda a la altura nominal. Si cambias el encordado o el mástil, ajusta los calibres, la escala, las alturas y separaciones de los extremos y el espesor del diapasón en la cejuela. Comprueba la acción bajo tensión por separado.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 22 | `fret-wire` · catalogue | Buy · Comprar |
| 6 | `instrument-string` · catalogue | Buy · Comprar |
| 6 | `tuning-machine` · catalogue | Buy · Comprar |
| 6 | [end-rider](../../end-rider/docs/README.md) | Make · Fabricar |
| 1 | [fingerboard](../../fingerboard/docs/README.md) | Make · Fabricar |
| 1 | [fretted-neck](../../fretted-neck/docs/README.md) | Make · Fabricar |
| 3 | [indexed-dial](../../indexed-dial/docs/README.md) | Make · Fabricar |
| 2 | [magnetic-pickup](../../magnetic-pickup/docs/README.md) | Buy · Comprar |
| 1 | [saddle-rail](../../saddle-rail/docs/README.md) | Make · Fabricar |
| 1 | [solidbody-slab](../../solidbody-slab/docs/README.md) | Make · Fabricar |
| 1 | [string-nut](../../string-nut/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Bass and guitar scale, Fender](https://www.fender.com/articles/instruments/bass-vs-guitar)
- [String gauges and loads, 10–45](https://www.daddario.com/en-gb/collections/electric-guitar-strings/products/epn110-pure-nickel-electric-guitar-strings-regular-light-10-45)
- [Pickup and plucking positions, DAFx](https://www.dafx17.eca.ed.ac.uk/papers/DAFx17_paper_43.pdf)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/electric-guitar/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/electric-guitar/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/electric-guitar-model"
```
