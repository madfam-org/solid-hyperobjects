# Tenor saxophone · Saxofón tenor

A bent neck and a returning flared bell on a conical tenor air column.

The neck changes direction twice. The low return turns through 163 degrees. Two low key cups stand on the rising branch. The final inside diameter is 126 mm. The line downstream of the head follows 1336.19 mm through 20 vents. Each hole is identified in order from the inlet. A seated pad indicates the closed state. Each contact locates the air seal. Linkages are omitted. The numbers describe an original bore study, before player and bench calibration.

[Assembly](assembly.json) · 49 components · 48 mates · CERN-OHL-W-2.0

## En español

Cuello curvado y campana de retorno en un tubo cónico tenor.

El cuello cambia de dirección dos veces. La curva grave gira 163 grados. Dos cazoletas quedan sobre el tramo ascendente. El diámetro interior final mide 126 mm. El eje después de la cabeza recorre 1336.19 mm con 20 orificios. Los orificios se numeran desde la entrada. Cada zapatilla muestra la posición cerrada. El contacto localiza el cierre de aire. Se omite el varillaje. El conducto es un estudio original pendiente de calibración con intérpretes y en banco.

## Air column · Columna de aire

Starting with all tone holes sealed, open one more hole from the bell toward the inlet at each step. Design targets in sounding MIDI numbers, A4 = 440 Hz, follow below. The model uses the first resonance of a lossy, tapered air column at 347 m/s, including the side cavities and radiation at the outlets. This is one simulated fingering sequence. The pressure, embouchure and a physical build may move the pitch.

Con todos los orificios cerrados, abrir uno más en cada paso desde la salida hacia la entrada. Las cifras son notas MIDI de sonido real con la4 = 440 Hz. La simulación usa la primera resonancia de un conducto con pérdidas a 347 m/s, incluidas las cavidades laterales y la radiación. La presión, la embocadura y la construcción pueden cambiar la afinación.

44, 45, 46, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 3 | [bore-bend](../../bore-bend/docs/README.md) | Make · Fabricar |
| 4 | [bore-section](../../bore-section/docs/README.md) | Make · Fabricar |
| 1 | [flared-bell](../../flared-bell/docs/README.md) | Make · Fabricar |
| 1 | [reed-mouthpiece](../../reed-mouthpiece/docs/README.md) | Buy · Comprar |
| 20 | [tone-vent](../../tone-vent/docs/README.md) | Make · Fabricar |
| 20 | [wind-pad](../../wind-pad/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Tenor saxophone · Saxofón tenor](https://www.metmuseum.org/art/collection/search/503876) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [UNSW, woodwind bores and tone holes](https://www.phys.unsw.edu.au/music/woodwind.html)
- [UNSW, cutoff frequencies and cross fingerings](https://www.phys.unsw.edu.au/jw/reprints/crossfingering.pdf#page=2)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/saxophone/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/saxophone/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/saxophone-model"
```
