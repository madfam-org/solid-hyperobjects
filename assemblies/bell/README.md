# Handbell · Campana de mano

A turned handle, a profiled casting and a round clapper.

The representative bell can be excited by an external mallet or by the clapper. The unmachined profile uses thirteen radial stations up to the shoulder. The nominal keyboard key is a control mapping. Bell modes are inharmonic and the perceived strike pitch may differ.

[Assembly](assembly.json) · 3 components · 2 mates · CERN-OHL-W-2.0

## En español

Mango torneado, vaso perfilado y badajo redondo.

La campana de referencia admite mazo exterior y badajo. El perfil sin rectificar usa trece estaciones radiales hasta el hombro. La tecla nominal sirve de control. Los modos son inarmónicos y el tono percibido del golpe puede variar.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 1 | [bell-casting](../../bell-casting/docs/README.md) | Make · Fabricar |
| 1 | [bell-clapper](../../bell-clapper/docs/README.md) | Make · Fabricar |
| 1 | [bell-grip](../../bell-grip/docs/README.md) | Make · Fabricar |

## Dimensions · Dimensiones

- [Bell · Campana](https://www.metmuseum.org/art/collection/search/500722) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Geometry of an English church bell](https://www.mdpi.com/2673-8392/5/4/161) · Reference intervals / Intervalos de referencia

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/bell/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/bell/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/bell-model"
```
