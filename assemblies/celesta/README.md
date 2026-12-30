# Celesta · Celesta

A keyboard sounds 56 steel bars in two tiers. An individual wooden resonator sits beneath each bar.

Sounding MIDI 53–108, A4 = 440 Hz. Each bar is tuned independently as a free Timoshenko beam, with shear correction 5/6 and rotary inertia. The finite elements use quintic displacement and quartic rotation. The section is linear on every facet. The model assumes E = 198 GPa, G = 76.1538 GPa and density 7820 kg/m³. Only the fundamental is tuned. The supports follow the first transverse mode’s two zeros. Material spread, suspension losses and air loading need bench tests. Successive pairs of semitones alternate between decks. The felt clears the bar by 5.5 mm. Air volumes use 343.2 m/s and a round port correction of 1.65 radii for both ends together. The frames omit key linkages, dampers and their return springs.

[Assembly](assembly.json) · 227 components · 226 mates · CERN-OHL-W-2.0

## En español

Un teclado hace sonar 56 láminas de acero en dos niveles. Debajo de cada lámina hay un resonador de madera independiente.

MIDI sonoro 53–108, la4 = 440 Hz. Cada lámina se afina por separado como viga libre de Timoshenko con corrección de cortadura 5/6 e inercia rotatoria. Los elementos finitos usan desplazamiento de grado cinco y giro de grado cuatro. La sección es lineal en cada cara. El modelo supone E = 198 GPa, G = 76.1538 GPa y densidad 7820 kg/m³. Solo se afina la fundamental. Los apoyos siguen los dos ceros del primer modo transversal. La variación del material, la suspensión y la carga de aire requieren ensayos físicos. Cada par de semitonos alterna de nivel. El fieltro queda a 5.5 mm de la lámina. Las cavidades usan 343.2 m/s y una corrección total de 1.65 radios para el puerto. Se omiten transmisiones, apagadores y resortes de retorno.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 1 | [celesta-case](../../celesta-case/docs/README.md) | Make · Fabricar |
| 56 | [celesta-cell](../../celesta-cell/docs/README.md) | Make · Fabricar |
| 1 | [damper-pedal](../../damper-pedal/docs/README.md) | Make · Fabricar |
| 56 | [hammer-head](../../hammer-head/docs/README.md) | Make · Fabricar |
| 1 | [keyboard-bed](../../keyboard-bed/docs/README.md) | Make · Fabricar |
| 56 | [piano-key](../../piano-key/docs/README.md) | Make · Fabricar |
| 56 | [tuned-bar](../../tuned-bar/docs/README.md) | Make · Fabricar |

## Dimensions · Dimensiones

- [Beaton et al., idiophone bar tuning · Afinación de láminas](https://caml.music.mcgill.ca/lib/exe/fetch.php?media=publications%3Abeaton_idiophonebartuning_jasa_2021.pdf#page=1)
- [Beam equations · Ecuaciones de viga](https://docu.ngsolve.org/ngs24/SaS/Timoschenko_Bernoulli_beam.html)
- [PASK, keyboard sizes](https://paskpiano.org/about/). A conventional octave spans about 165 mm. / Una octava convencional mide unos 165 mm.
- [Yamaha, celesta layout and hammer direction · Disposición y golpe](https://www.yamaha.com/en/musical_instrument_guide/celesta/mechanism/)
- [Yamaha, tuned boxes · Cajas afinadas](https://www.yamaha.com/en/musical_instrument_guide/celesta/mechanism/mechanism005.html)
- [Yamaha, bar widths and registers · Ancho de las láminas y registros](https://www.yamaha.com/en/musical_instrument_guide/celesta/mechanism/mechanism004.html)
- [J. Woodhouse, Euphonics 3.3](https://euphonics.org/3-3-marimbas-and-xylophones/) · Undercuts and bending modes / Rebajes y modos de flexión

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/celesta/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/celesta/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/celesta-model"
```
