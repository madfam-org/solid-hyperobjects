# Bassoon · Fagot

Baritone double reed with a curved crook and folded wooden tube.

Three finger holes share the first wooden branch with the upper vents. The curved boot joins two bores, 68 mm between axes. The crook has a separate thin wall. The line downstream of the head follows 2464.61 mm through 21 vents. Each hole is identified in order from the inlet. A seated pad indicates the closed state. Each contact locates the air seal. Linkages are omitted. The numbers describe an original bore study, before player and bench calibration.

[Assembly](assembly.json) · 48 components · 47 mates · CERN-OHL-W-2.0

## En español

Lengüeta doble grave con tudel curvo y un tubo de madera plegado.

Tres orificios directos comparten la primera rama de madera con los portavoces. La culata une dos conductos con ejes a 68 mm. El tudel tiene pared delgada propia. El eje después de la cabeza recorre 2464.61 mm con 21 orificios. Los orificios se numeran desde la entrada. Cada zapatilla muestra la posición cerrada. El contacto localiza el cierre de aire. Se omite el varillaje. El conducto es un estudio original pendiente de calibración con intérpretes y en banco.

## Air column · Columna de aire

Starting with all tone holes sealed, open one more hole from the bell toward the inlet at each step. Design targets in sounding MIDI numbers, A4 = 440 Hz, follow below. The model uses the first resonance of a lossy, tapered air column at 347 m/s, including the side cavities and radiation at the outlets. This is one simulated fingering sequence. The pressure, embouchure and a physical build may move the pitch.

Con todos los orificios cerrados, abrir uno más en cada paso desde la salida hacia la entrada. Las cifras son notas MIDI de sonido real con la4 = 440 Hz. La simulación usa la primera resonancia de un conducto con pérdidas a 347 m/s, incluidas las cavidades laterales y la radiación. La presión, la embocadura y la construcción pueden cambiar la afinación.

34, 35, 36, 37, 38, 39, 40, 41, 42, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 2 | [bore-bend](../../bore-bend/docs/README.md) | Make · Fabricar |
| 5 | [bore-section](../../bore-section/docs/README.md) | Make · Fabricar |
| 1 | [double-reed](../../double-reed/docs/README.md) | Buy · Comprar |
| 1 | [flared-bell](../../flared-bell/docs/README.md) | Make · Fabricar |
| 21 | [tone-vent](../../tone-vent/docs/README.md) | Make · Fabricar |
| 18 | [wind-pad](../../wind-pad/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Bassoon · Fagot](https://www.metmuseum.org/art/collection/search/503178) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [UNSW, woodwind bores and tone holes](https://www.phys.unsw.edu.au/music/woodwind.html)
- [UNSW, cutoff frequencies and cross fingerings](https://www.phys.unsw.edu.au/jw/reprints/crossfingering.pdf#page=2)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/bassoon/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/bassoon/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/bassoon-model"
```
