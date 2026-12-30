# Vibraphone · Vibráfono

A three-octave aluminium rank with open mouths, rotor parked.

Sounding MIDI 53–89, A4 = 440 Hz. Each bar is tuned independently as a free Timoshenko beam, with shear correction 5/6 and rotary inertia. The finite elements use quintic displacement and quartic rotation. The section is linear on every facet. The model assumes E = 69 GPa, G = 25.9398 GPa and density 2700 kg/m³. Target multiples of the fundamental are 1, 4 and 10. The supports follow the first transverse mode’s two zeros. Material spread, suspension losses and air loading need bench tests. Each duct follows a quarter wavelength at 343.2 m/s less 0.30 equivalent mouth diameters.

[Assembly](assembly.json) · 75 components · 74 mates · CERN-OHL-W-2.0

## En español

Juego de aluminio de tres octavas con bocas abiertas y rotor detenido.

MIDI sonoro 53–89, la4 = 440 Hz. Cada lámina se afina por separado como viga libre de Timoshenko con corrección de cortadura 5/6 e inercia rotatoria. Los elementos finitos usan desplazamiento de grado cinco y giro de grado cuatro. La sección es lineal en cada cara. El modelo supone E = 69 GPa, G = 25.9398 GPa y densidad 2700 kg/m³. Los modos afinados guardan los múltiplos 1, 4 y 10 de la fundamental. Los apoyos siguen los dos ceros del primer modo transversal. La variación del material, la suspensión y la carga de aire requieren ensayos físicos. Cada conducto sigue un cuarto de onda a 343.2 m/s menos 0.30 diámetros equivalentes de boca.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 1 | [bar-stand](../../bar-stand/docs/README.md) | Make · Fabricar |
| 37 | [bar-tube](../../bar-tube/docs/README.md) | Make · Fabricar |
| 37 | [tuned-bar](../../tuned-bar/docs/README.md) | Make · Fabricar |

## Dimensions · Dimensiones

- [Beaton et al., idiophone bar tuning · Afinación de láminas](https://caml.music.mcgill.ca/lib/exe/fetch.php?media=publications%3Abeaton_idiophonebartuning_jasa_2021.pdf#page=1)
- [Beam equations · Ecuaciones de viga](https://docu.ngsolve.org/ngs24/SaS/Timoschenko_Bernoulli_beam.html)
- [J. Woodhouse, Euphonics 3.3](https://euphonics.org/3-3-marimbas-and-xylophones/) · Undercuts and bending modes / Rebajes y modos de flexión

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/vibraphone/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/vibraphone/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/vibraphone-model"
```
