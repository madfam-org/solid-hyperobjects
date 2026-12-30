# Glockenspiel · Glockenspiel

32 tuned bars with individual closed-end resonators.

Sounding MIDI 77–108, A4 = 440 Hz. Each bar is tuned independently as a free Timoshenko beam, with shear correction 5/6 and rotary inertia. The finite elements use quintic displacement and quartic rotation. The section is linear on every facet. The model assumes E = 198 GPa, G = 76.1538 GPa and density 7820 kg/m³. Only the fundamental is tuned. The supports follow the first transverse mode’s two zeros. Material spread, suspension losses and air loading need bench tests. Each duct follows a quarter wavelength at 343.2 m/s less 0.30 equivalent mouth diameters.

[Assembly](assembly.json) · 65 components · 64 mates · CERN-OHL-W-2.0

## En español

32 láminas afinadas con resonadores individuales de fondo cerrado.

MIDI sonoro 77–108, la4 = 440 Hz. Cada lámina se afina por separado como viga libre de Timoshenko con corrección de cortadura 5/6 e inercia rotatoria. Los elementos finitos usan desplazamiento de grado cinco y giro de grado cuatro. La sección es lineal en cada cara. El modelo supone E = 198 GPa, G = 76.1538 GPa y densidad 7820 kg/m³. Solo se afina la fundamental. Los apoyos siguen los dos ceros del primer modo transversal. La variación del material, la suspensión y la carga de aire requieren ensayos físicos. Cada conducto sigue un cuarto de onda a 343.2 m/s menos 0.30 diámetros equivalentes de boca.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 1 | [bar-stand](../../bar-stand/docs/README.md) | Make · Fabricar |
| 32 | [bar-tube](../../bar-tube/docs/README.md) | Make · Fabricar |
| 32 | [tuned-bar](../../tuned-bar/docs/README.md) | Make · Fabricar |

## Dimensions · Dimensiones

- [Beaton et al., idiophone bar tuning · Afinación de láminas](https://caml.music.mcgill.ca/lib/exe/fetch.php?media=publications%3Abeaton_idiophonebartuning_jasa_2021.pdf#page=1)
- [Beam equations · Ecuaciones de viga](https://docu.ngsolve.org/ngs24/SaS/Timoschenko_Bernoulli_beam.html)
- [J. Woodhouse, Euphonics 3.3](https://euphonics.org/3-3-marimbas-and-xylophones/) · Undercuts and bending modes / Rebajes y modos de flexión
- [Glockenspiel · Lira](https://www.metmuseum.org/art/collection/search/500558) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/glockenspiel/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/glockenspiel/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/glockenspiel-model"
```
