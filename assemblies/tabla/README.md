# Tabla · Tabla

A pair of hand drums with a centred load on the dayan and an offset load on the bayan.

The wooden treble shell and thin metal bass shell have different air volumes. The central load radius on the treble is 0.414 of the free radius. With assumed skin and paste densities of 1100 and 1980 kg/m³ the plateau is 8.91 times the unloaded areal mass. The offset on the bass breaks rotational symmetry. Each skin has separate ring and patch strikes. The rigid edge represents a tied bearing. Study the actual player, tuning, stroke position and pressure before using a model for a particular tradition.

[Assembly](assembly.json) · 9 components · 8 mates · CERN-OHL-W-2.0

## En español

Par de tambores con carga centrada en el dayan y excéntrica en el bayan.

El casco agudo de madera y el grave de metal delgado tienen diferentes volúmenes de aire. El radio de carga del agudo es 0,414 del radio libre. Con densidades supuestas de piel y pasta de 1100 y 1980 kg/m³ la meseta tiene 8,91 veces la masa superficial sin carga. El desplazamiento del grave rompe la simetría axial. Cada parche admite golpes en el anillo y la carga. El aro rígido representa el borde atado. Estudia la interpretación, afinación, posición y presión de los golpes antes de usar el modelo en una tradición concreta.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 2 | [closed-drum](../../closed-drum/docs/README.md) | Make · Fabricar |
| 2 | [counterhoop](../../counterhoop/docs/README.md) | Make · Fabricar |
| 1 | [drum-pair](../../drum-pair/docs/README.md) | Make · Fabricar |
| 2 | [loaded-membrane](../../loaded-membrane/docs/README.md) | Buy · Comprar |
| 2 | [syahi-layer](../../syahi-layer/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Tabla and Bhaya · Tabla y Bhaya](https://www.metmuseum.org/art/collection/search/504453) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Vibrations of a membrane with a central load](https://www.sciencedirect.com/science/article/abs/pii/S0022460X05004025) · Mode tuning / Afinación modal
- [Tiwari & Gupta, air loading](https://home.iitk.ac.in/~ag/papers/TiwariGupta17.pdf) · Coupling of membrane and air / Acoplamiento de membrana y aire

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/tabla/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/tabla/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/tabla-model"
```
