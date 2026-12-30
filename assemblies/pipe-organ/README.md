# Pipe organ · Órgano de tubos

A four-octave manual driving a single open rank.

Forty-nine pipes, C2 to C6. The speaking segment from the centre of the mouth to the rim uses 343200 / (2 f) minus 0.3d and 0.6d² / √(wh) in millimetres. Width w and height h are mouth dimensions. The assumed air speed and the approximate corrections permit tuning experiments. Valve timing and wind supply are external.

[Assembly](assembly.json) · 100 components · 99 mates · CERN-OHL-W-2.0

## En español

Un teclado de cuatro octavas acciona un juego de tubos abiertos.

Cuarenta y nueve tubos de do2 a do6. El tramo desde el centro de la boca al borde se calcula con 343200 / (2 f) menos 0,3d y 0,6d² / √(wh) en milímetros. Ancho w y altura h corresponden a la boca. La velocidad del aire supuesta y las correcciones aproximadas permiten experimentar con la afinación. El suministro y las válvulas son externos.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 49 | [flue-pipe](../../flue-pipe/docs/README.md) | Make · Fabricar |
| 1 | [keyboard-bed](../../keyboard-bed/docs/README.md) | Make · Fabricar |
| 1 | [organ-chest](../../organ-chest/docs/README.md) | Make · Fabricar |
| 49 | [piano-key](../../piano-key/docs/README.md) | Make · Fabricar |

## Dimensions · Dimensiones

- [N. H. Fletcher, Organ pipes, a physicist’s view, p. 2](https://www.phys.unsw.edu.au/music/people/publications/Fletcher1998b.pdf#page=2) · First-order mouth and end corrections / Correcciones de boca y extremo de primer orden
- [Pipe organ · Órgano de tubos](https://www.metmuseum.org/art/collection/search/500527) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [PASK, keyboard sizes](https://paskpiano.org/about/). A conventional octave spans about 165 mm. / Una octava convencional mide unos 165 mm.

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/pipe-organ/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/pipe-organ/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/pipe-organ-model"
```
