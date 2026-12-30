# Synthesizer · Sintetizador

Three octaves and a dual oscillator control surface.

Thirty-seven pivoting keys from C3 to C6 and 24 indexed knobs. The key spacing, dip and control layout set hand travel. Electronic oscillators generate pitch. Circuit behaviour belongs to the voice model.

[Assembly](assembly.json) · 63 components · 62 mates · CERN-OHL-W-2.0

## En español

Tres octavas y un panel para dos osciladores.

Treinta y siete teclas de do3 a do6 y 24 perillas con índice. La separación, el calado y la disposición determinan el recorrido de la mano. Los osciladores electrónicos generan el tono. El circuito se representa en el modelo de voz.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 24 | [indexed-dial](../../indexed-dial/docs/README.md) | Make · Fabricar |
| 1 | [keyboard-bed](../../keyboard-bed/docs/README.md) | Make · Fabricar |
| 1 | [oscillator-panel](../../oscillator-panel/docs/README.md) | Make · Fabricar |
| 37 | [piano-key](../../piano-key/docs/README.md) | Make · Fabricar |

## Dimensions · Dimensiones

- [PASK, keyboard sizes](https://paskpiano.org/about/). A conventional octave spans about 165 mm. / Una octava convencional mide unos 165 mm.

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/synthesizer/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/synthesizer/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/synthesizer-model"
```
