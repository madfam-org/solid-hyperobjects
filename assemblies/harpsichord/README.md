# Harpsichord · Clave

One manual and one plucked choir on a wooden wing.

61 keys, MIDI 29–89, 61 wires. One plucked string per key. The position of the jack determines the plucking fraction. For frequency f in hertz the scale in millimetres is 1 / hypot(1/2220, 2f/260000). Each independent termination shares the same plate. The model represents the speaking mechanism at rest. It omits string tails, linkages, tuning pins, dampers, legs and load-bearing reinforcement. The geometry alone cannot establish tension or material losses.

[Assembly](assembly.json) · 247 components · 246 mates · CERN-OHL-W-2.0

## En español

Un teclado y un coro pulsado sobre una tabla de cola.

61 teclas, MIDI 29–89, 61 cuerdas. Una cuerda por tecla. La posición del martinete define dónde se pulsa. Para la frecuencia f en hercios la longitud en milímetros es 1 / hypot(1/2220, 2f/260000). Los apoyos comparten una misma tabla. El modelo representa el mecanismo sonoro en reposo. Omite las colas de cuerda, transmisiones, clavijas, apagadores, patas y refuerzos de carga. La geometría por sí sola no determina la tensión ni las pérdidas del material.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 61 | `instrument-string` · catalogue | Buy · Comprar |
| 61 | [course-bearing](../../course-bearing/docs/README.md) | Make · Fabricar |
| 1 | [keyboard-bed](../../keyboard-bed/docs/README.md) | Make · Fabricar |
| 61 | [piano-key](../../piano-key/docs/README.md) | Make · Fabricar |
| 61 | [pluck-jack](../../pluck-jack/docs/README.md) | Make · Fabricar |
| 1 | [wing-rim](../../wing-rim/docs/README.md) | Make · Fabricar |
| 1 | [wing-soundboard](../../wing-soundboard/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Harpsichord · Clave](https://www.metmuseum.org/art/collection/search/501787) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [PASK, keyboard sizes](https://paskpiano.org/about/). A conventional octave spans about 165 mm. / Una octava convencional mide unos 165 mm.

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/harpsichord/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/harpsichord/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/harpsichord-model"
```
