# Transverse flute · Flauta travesera

Side-blown concert flute with a closed crown and cylindrical body.

The blowing edge lies 17.1 mm from the stopper. The head is 211 mm long with a 19 mm bore and an oval window. The body includes offset keys and a foot extension. The line downstream of the head follows 436.25 mm through 15 vents. Each hole is identified in order from the inlet. A seated pad indicates the closed state. Each contact locates the air seal. Linkages are omitted. The numbers describe an original bore study, before player and bench calibration.

[Assembly](assembly.json) · 33 components · 32 mates · CERN-OHL-W-2.0

## En español

Flauta de concierto de soplo lateral con corona cerrada y cuerpo cilíndrico.

El orificio queda a 17,1 mm del tapón. La cabeza mide 211 mm con diámetro interior de 19 mm y ventana oval. El cuerpo incluye llaves desplazadas y una pata final. El eje después de la cabeza recorre 436.25 mm con 15 orificios. Los orificios se numeran desde la entrada. Cada zapatilla muestra la posición cerrada. El contacto localiza el cierre de aire. Se omite el varillaje. El conducto es un estudio original pendiente de calibración con intérpretes y en banco.

## Air column · Columna de aire

Starting with all tone holes sealed, open one more hole from the bell toward the inlet at each step. Design targets in sounding MIDI numbers, A4 = 440 Hz, follow below. The model uses the first resonance of a lossy, tapered air column at 347 m/s, including the side cavities and radiation at the outlets. This is one simulated fingering sequence. The pressure, embouchure and a physical build may move the pitch.

Con todos los orificios cerrados, abrir uno más en cada paso desde la salida hacia la entrada. Las cifras son notas MIDI de sonido real con la4 = 440 Hz. La simulación usa la primera resonancia de un conducto con pérdidas a 347 m/s, incluidas las cavidades laterales y la radiación. La presión, la embocadura y la construcción pueden cambiar la afinación.

60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 2 | [bore-section](../../bore-section/docs/README.md) | Make · Fabricar |
| 15 | [tone-vent](../../tone-vent/docs/README.md) | Make · Fabricar |
| 1 | [transverse-head](../../transverse-head/docs/README.md) | Make · Fabricar |
| 15 | [wind-pad](../../wind-pad/docs/README.md) | Make · Fabricar |

## Dimensions · Dimensiones

- [Flute · Flauta](https://www.metmuseum.org/art/collection/search/500789) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [UNSW, how the flute measurements were made](https://www.phys.unsw.edu.au/music/flute/methods.html)
- [UNSW, woodwind bores and tone holes](https://www.phys.unsw.edu.au/music/woodwind.html)
- [UNSW, cutoff frequencies and cross fingerings](https://www.phys.unsw.edu.au/jw/reprints/crossfingering.pdf#page=2)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/flute/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/flute/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/flute-model"
```
