# Bagpipe · Gaita

A nine-note chanter, two tenor drones and one bass drone sharing a reservoir.

Eight chanter holes and an open foot. The bass line is 861.43 mm and the two tenors are 435.01 and 434.46 mm from reed tip to bell. Their vibrating reeds are visible outside the air bag. The chanter reed and the inlet check valve are functional boundaries in the sound model. Air pressure, leakage, ratios and beating need performance measurements.

[Assembly](assembly.json) · 28 components · 27 mates · CERN-OHL-W-2.0

## En español

Un puntero de nueve notas y tres bordones con un mismo depósito.

Ocho orificios de puntero y un pie abierto. El bordón grave mide 861.43 mm y los tenores 435.01 y 434.46 mm desde la punta de la caña. Sus lengüetas quedan a la vista. La caña del puntero y la válvula de entrada son condiciones del modelo sonoro. La presión, las fugas, las proporciones y los batimientos necesitan mediciones durante la interpretación.

## Air column · Columna de aire

Starting with all tone holes sealed, open one more hole from the bell toward the inlet at each step. Design targets in sounding MIDI numbers, A4 = 440 Hz, follow below. The model uses the first resonance of a lossy, tapered air column at 347 m/s, including the side cavities and radiation at the outlets. This is one simulated fingering sequence. The pressure, embouchure and a physical build may move the pitch.

Con todos los orificios cerrados, abrir uno más en cada paso desde la salida hacia la entrada. Las cifras son notas MIDI de sonido real con la4 = 440 Hz. La simulación usa la primera resonancia de un conducto con pérdidas a 347 m/s, incluidas las cavidades laterales y la radiación. La presión, la embocadura y la construcción pueden cambiar la afinación.

68, 70, 72, 74, 75, 77, 79, 80, 82

Drone targets · Bordones (Hz): 233.08, 233.41, 116.54.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 11 | [bore-section](../../bore-section/docs/README.md) | Make · Fabricar |
| 3 | [drone-reed](../../drone-reed/docs/README.md) | Buy · Comprar |
| 4 | [flared-bell](../../flared-bell/docs/README.md) | Make · Fabricar |
| 1 | [lip-ring](../../lip-ring/docs/README.md) | Make · Fabricar |
| 1 | [pipe-bag](../../pipe-bag/docs/README.md) | Make · Fabricar |
| 8 | [tone-vent](../../tone-vent/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Highland bagpipe · Gaita de las Tierras Altas](https://www.metmuseum.org/art/collection/search/501474) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [UNSW, woodwind bores and tone holes](https://www.phys.unsw.edu.au/music/woodwind.html)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/bagpipe/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/bagpipe/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/bagpipe-model"
```
