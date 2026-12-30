# Ocarina · Ocarina

Ten holes on a hollow elliptical vessel.

The eight finger holes and two thumb holes share a single air volume. A separate duct aims at the circular voicing aperture. Include the window when summing the acoustic conductance of all open holes. The ten drills and the window were varied jointly against all 1,024 open or closed combinations for a nominal B3 to G5 compass. Each open port contributes its area divided by the sum of wall depth and 1.57 radii. Tuning a fired body requires measured volume, wind pressure and edge adjustment.

[Assembly](assembly.json) · 3 components · 2 mates · CERN-OHL-W-2.0

## En español

Diez orificios en un cuerpo elíptico hueco.

Ocho orificios de dedo y dos de pulgar comparten una cámara. Un conducto independiente apunta a la ventana circular. Incluye la ventana al sumar la conductancia acústica de los orificios abiertos. Se ajustaron los diez diámetros y la ventana en las 1.024 combinaciones posibles para cubrir de si3 a sol5. Para cada abertura se divide el área por la suma del espesor y 1.57 radios. Para afinar un cuerpo cocido hacen falta el volumen medido, la presión y el ajuste del borde.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 1 | [ocarina-back](../../ocarina-back/docs/README.md) | Make · Fabricar |
| 1 | [ocarina-top](../../ocarina-top/docs/README.md) | Make · Fabricar |
| 1 | [ocarina-windway](../../ocarina-windway/docs/README.md) | Make · Fabricar |

## Dimensions · Dimensiones

- [Ocarina · Ocarina](https://www.metmuseum.org/art/collection/search/500541) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [ISMA, simulation of airflow and sound in an ocarina](https://pub.dega-akustik.de/ISMA2019/data/articles/000010.pdf#page=2)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/ocarina/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/ocarina/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/ocarina-model"
```
