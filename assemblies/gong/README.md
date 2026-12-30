# Gong · Gong

A shallow bossed gong on a two-point suspension.

The 508 mm outside diameter follows one collection example. Curvature, boss, wall and stand are an independent study. The annular return rests on two flexible ties represented at rest. A central blow selects axisymmetric responses. Exciting the edge admits modes with nodal diameters. No mallet or room is part of the object.

[Assembly](assembly.json) · 2 components · 2 mates · CERN-OHL-W-2.0

## En español

Gong de mamelón poco profundo con dos puntos de suspensión.

El diámetro exterior de 508 mm sigue una pieza de colección. La curvatura, el mamelón, la pared y el soporte son un diseño propio. Dos tirantes flexibles representados en reposo sostienen el retorno anular. El golpe central favorece respuestas de simetría axial. Al excitar el borde aparecen modos con diámetros nodales. No se incluyen mazo ni sala.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 1 | [gong-plate](../../gong-plate/docs/README.md) | Make · Fabricar |
| 1 | [gong-yoke](../../gong-yoke/docs/README.md) | Make · Fabricar |

## Dimensions · Dimensiones

- [Gong](https://www.metmuseum.org/art/collection/search/500822) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Modal control of Chinese gongs](https://www.ladhyx.polytechnique.fr/people/josserand/papier/Gong.pdf) · Pitch glide / Variación del tono
- [Legge & Fletcher, shallow gongs](https://www.phys.unsw.edu.au/music/people/publications/Leggeetal1989.pdf)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/gong/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/gong/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/gong-model"
```
