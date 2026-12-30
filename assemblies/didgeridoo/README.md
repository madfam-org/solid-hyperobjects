# Didgeridoo · Didyeridú

A lip-driven column with gently wandering bore.

The air column after the lip seat follows 1189.10 mm with three shallow bends. Bore changes and the vocal tract influence the drone and overblown tones. This is an undecorated acoustic study inspired by a wind instrument of northern Aboriginal Australia. No community designs, performances or ceremonial materials are included.

[Assembly](assembly.json) · 10 components · 9 mates · CERN-OHL-W-2.0

## En español

Columna de aire de trazo irregular excitada por los labios.

La columna después del aro recorre 1189.10 mm con tres curvas leves. El diámetro y el tracto vocal influyen en el bordón y los sobreagudos. Estudio acústico sin adornos inspirado en un instrumento de los pueblos aborígenes del norte de Australia. Se omiten diseños comunitarios, interpretaciones y materiales ceremoniales.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 3 | [bore-bend](../../bore-bend/docs/README.md) | Make · Fabricar |
| 5 | [bore-section](../../bore-section/docs/README.md) | Make · Fabricar |
| 1 | [flared-bell](../../flared-bell/docs/README.md) | Make · Fabricar |
| 1 | [lip-ring](../../lip-ring/docs/README.md) | Make · Fabricar |

## Dimensions · Dimensiones

- [Didjeridu · Didyeridú](https://www.metmuseum.org/art/collection/search/503270) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [UNSW, air column and vocal tract of the didjeridu](https://newt.phys.unsw.edu.au/jw/dij/dij.html)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/didgeridoo/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/didgeridoo/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/didgeridoo-model"
```
