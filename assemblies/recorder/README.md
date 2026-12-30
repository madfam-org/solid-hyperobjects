# Recorder · Flauta dulce

Duct flute with a reverse taper, a thumb vent and seven front holes.

The thumb covers the first vent. The bore contracts toward the foot before opening slightly. This layout uses single finger holes. The line downstream of the head follows 237.74 mm through 8 vents. Each hole is identified in order from the inlet. A seated pad indicates the closed state. Each contact locates the air seal. Linkages are omitted. The numbers describe an original bore study, before player and bench calibration.

[Assembly](assembly.json) · 11 components · 10 mates · CERN-OHL-W-2.0

## En español

Flauta de conducto con cono inverso, orificio de pulgar y siete orificios frontales.

El pulgar tapa el primer orificio. El conducto se estrecha antes de ensancharse al pie. Este diseño utiliza orificios simples. El eje después de la cabeza recorre 237.74 mm con 8 orificios. Los orificios se numeran desde la entrada. Cada zapatilla muestra la posición cerrada. El contacto localiza el cierre de aire. Se omite el varillaje. El conducto es un estudio original pendiente de calibración con intérpretes y en banco.

## Air column · Columna de aire

Starting with all tone holes sealed, open one more hole from the bell toward the inlet at each step. Design targets in sounding MIDI numbers, A4 = 440 Hz, follow below. The model uses the first resonance of a lossy, tapered air column at 347 m/s, including the side cavities and radiation at the outlets. This is one simulated fingering sequence. The pressure, embouchure and a physical build may move the pitch.

Con todos los orificios cerrados, abrir uno más en cada paso desde la salida hacia la entrada. Las cifras son notas MIDI de sonido real con la4 = 440 Hz. La simulación usa la primera resonancia de un conducto con pérdidas a 347 m/s, incluidas las cavidades laterales y la radiación. La presión, la embocadura y la construcción pueden cambiar la afinación.

72, 74, 76, 77, 79, 81, 83, 84

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 2 | [bore-section](../../bore-section/docs/README.md) | Make · Fabricar |
| 1 | [duct-flute-head](../../duct-flute-head/docs/README.md) | Make · Fabricar |
| 8 | [tone-vent](../../tone-vent/docs/README.md) | Make · Fabricar |

## Dimensions · Dimensiones

- [Bass recorder · Flauta dulce baja](https://www.metmuseum.org/art/collection/search/501517) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [UNSW, woodwind bores and tone holes](https://www.phys.unsw.edu.au/music/woodwind.html)
- [UNSW, cutoff frequencies and cross fingerings](https://www.phys.unsw.edu.au/jw/reprints/crossfingering.pdf#page=2)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/recorder/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/recorder/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/recorder-model"
```
