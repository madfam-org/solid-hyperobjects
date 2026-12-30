# Oboe · Oboe

Double reed with a slender diverging bore and a short bell.

Two small upper vents and fifteen larger holes run along a taper from 3.45 mm at the socket to 17 mm at the bell joint. The line downstream of the head follows 578.97 mm through 17 vents. Each hole is identified in order from the inlet. A seated pad indicates the closed state. Each contact locates the air seal. Linkages are omitted. The numbers describe an original bore study, before player and bench calibration.

[Assembly](assembly.json) · 38 components · 37 mates · CERN-OHL-W-2.0

## En español

Lengüeta doble con un tubo cónico estrecho y un pabellón corto.

Dos orificios de registro y quince mayores recorren el cono desde 3,45 mm en el encaje hasta 17 mm al unirse con el pabellón. El eje después de la cabeza recorre 578.97 mm con 17 orificios. Los orificios se numeran desde la entrada. Cada zapatilla muestra la posición cerrada. El contacto localiza el cierre de aire. Se omite el varillaje. El conducto es un estudio original pendiente de calibración con intérpretes y en banco.

## Air column · Columna de aire

Starting with all tone holes sealed, open one more hole from the bell toward the inlet at each step. Design targets in sounding MIDI numbers, A4 = 440 Hz, follow below. The model uses the first resonance of a lossy, tapered air column at 347 m/s, including the side cavities and radiation at the outlets. This is one simulated fingering sequence. The pressure, embouchure and a physical build may move the pitch.

Con todos los orificios cerrados, abrir uno más en cada paso desde la salida hacia la entrada. Las cifras son notas MIDI de sonido real con la4 = 440 Hz. La simulación usa la primera resonancia de un conducto con pérdidas a 347 m/s, incluidas las cavidades laterales y la radiación. La presión, la embocadura y la construcción pueden cambiar la afinación.

58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 2 | [bore-section](../../bore-section/docs/README.md) | Make · Fabricar |
| 1 | [double-reed](../../double-reed/docs/README.md) | Buy · Comprar |
| 1 | [flared-bell](../../flared-bell/docs/README.md) | Make · Fabricar |
| 17 | [tone-vent](../../tone-vent/docs/README.md) | Make · Fabricar |
| 17 | [wind-pad](../../wind-pad/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Oboe · Oboe](https://www.metmuseum.org/art/collection/search/500533) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [UNSW, woodwind bores and tone holes](https://www.phys.unsw.edu.au/music/woodwind.html)
- [UNSW, cutoff frequencies and cross fingerings](https://www.phys.unsw.edu.au/jw/reprints/crossfingering.pdf#page=2)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/oboe/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/oboe/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/oboe-model"
```
