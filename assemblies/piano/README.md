# Piano · Piano

Seven octaves and a minor third. Straight strings, an open rim and one hammer per key.

88 keys, MIDI 21–108, 230 wires. The bottom 12 notes use a single wire each, the next 10 a pair and the upper 66 three. Head diameter and strike position vary along the row. For frequency f in hertz the scale in millimetres is 1 / hypot(1/1990, 2f/366000). Each independent termination shares the same plate. The model represents the speaking mechanism at rest. It omits string tails, linkages, tuning pins, dampers, legs and load-bearing reinforcement. The geometry alone cannot establish tension or material losses.

[Assembly](assembly.json) · 497 components · 496 mates · CERN-OHL-W-2.0

## En español

Siete octavas y una tercera menor. Cuerdas rectas, aro abierto y un macillo por tecla.

88 teclas, MIDI 21–108, 230 cuerdas. Las doce notas graves llevan una cuerda, las diez siguientes dos y las 66 agudas tres. El diámetro del macillo y la posición del golpe cambian a lo largo de la fila. Para la frecuencia f en hercios la longitud en milímetros es 1 / hypot(1/1990, 2f/366000). Los apoyos comparten una misma tabla. El modelo representa el mecanismo sonoro en reposo. Omite las colas de cuerda, transmisiones, clavijas, apagadores, patas y refuerzos de carga. La geometría por sí sola no determina la tensión ni las pérdidas del material.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 230 | `instrument-string` · catalogue | Buy · Comprar |
| 88 | [course-bearing](../../course-bearing/docs/README.md) | Make · Fabricar |
| 88 | [hammer-head](../../hammer-head/docs/README.md) | Make · Fabricar |
| 1 | [keyboard-bed](../../keyboard-bed/docs/README.md) | Make · Fabricar |
| 88 | [piano-key](../../piano-key/docs/README.md) | Make · Fabricar |
| 1 | [wing-rim](../../wing-rim/docs/README.md) | Make · Fabricar |
| 1 | [wing-soundboard](../../wing-soundboard/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [PASK, keyboard sizes](https://paskpiano.org/about/). A conventional octave spans about 165 mm. / Una octava convencional mide unos 165 mm.
- [Yamaha, string courses](https://www.yamaha.com/en/musical_instrument_guide/piano/mechanism/mechanism004.html)
- [Historical grand piano · Piano histórico](https://www.metmuseum.org/art/collection/search/503202) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Yamaha, hammer and bridge](https://www.yamaha.com/en/musical_instrument_guide/piano/mechanism/mechanism002.html)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/piano/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/piano/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/piano-model"
```
