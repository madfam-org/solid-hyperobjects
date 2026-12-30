# Theremin · Theremín

Two control fields for two hands in free space.

Play at the right of the rod and above the loop. Their radius and reach affect the distance response of the two fields. Circuit and body capacitance require calibration. Fixed oscillators do not appear in the drawing.

[Assembly](assembly.json) · 3 components · 2 mates · CERN-OHL-W-2.0

## En español

Dos campos de control para dos manos en el aire.

Toca a la derecha de la varilla y arriba del aro. El radio y la extensión afectan la respuesta de ambos campos a la distancia. El circuito y la capacitancia del cuerpo requieren calibración. Los osciladores fijos se omiten del dibujo.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 1 | [heterodyne-case](../../heterodyne-case/docs/README.md) | Make · Fabricar |
| 1 | [pitch-aerial](../../pitch-aerial/docs/README.md) | Make · Fabricar |
| 1 | [volume-loop](../../volume-loop/docs/README.md) | Make · Fabricar |

## Dimensions · Dimensiones

- [Physics Today, fields and control of pitch and amplitude](https://physicstoday.aip.org/news/playing-with-electromagnetic-waves-the-science-of-the-theremin)
- [UC Santa Barbara, demonstration 60.17](https://web.physics.ucsb.edu/~lecturedemonstrations/Composer/Pages/60.17.html)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/theremin/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/theremin/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/theremin-model"
```
