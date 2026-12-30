# Concert cimbalom · Címbalo de concierto

Thirty-nine courses carry a chromatic range from C2 to A6. Distinct speaking lengths share each subdivided steel string. One pedal controls damping.

Buy 133 strings. The 209 catalogue instances are the speaking spans between successive bearings. For one complete wire join all spans with the same course and wire number in string_COURSE_SPAN_WIRE. Tune successive spans by their length ratios. The two bearing blocks at each internal division meet at the common contact. A single, doubles, triples and four-wire courses follow the register. This study uses its own treble divisions and alternating heights. It omits inactive tails, tuning pins and pedal linkage.

[Assembly](assembly.json) · 747 components · 746 mates · CERN-OHL-W-2.0

## En español

Treinta y nueve órdenes dan una escala cromática de do2 a la6. Cada cuerda de acero dividida comparte longitudes vibrantes diferentes. Un pedal controla los apagadores.

Compra 133 cuerdas. Las 209 instancias de catálogo representan tramos entre apoyos sucesivos. Para una cuerda completa une los tramos del mismo orden e hilo en string_ORDEN_TRAMO_HILO. Afina los tramos por sus razones de longitud. Los dos apoyos de cada división se juntan en el contacto común. Uno, dos, tres o cuatro hilos según el registro. Divisiones agudas y alturas alternas propias del estudio. Se omiten colas inactivas, clavijas y enlace del pedal.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 209 | `instrument-string` · catalogue | Spans on 133 wires · Tramos en 133 cuerdas |
| 1 | [cimbalom-stand](../../cimbalom-stand/docs/README.md) | Make · Fabricar |
| 1 | [cimbalom-table](../../cimbalom-table/docs/README.md) | Make · Fabricar |
| 116 | [course-block](../../course-block/docs/README.md) | Make · Fabricar |
| 1 | [damper-pedal](../../damper-pedal/docs/README.md) | Make · Fabricar |
| 209 | [end-rider](../../end-rider/docs/README.md) | Make · Fabricar |
| 209 | [start-rider](../../start-rider/docs/README.md) | Make · Fabricar |
| 1 | [table-zither-rim](../../table-zither-rim/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Cimbalom · Címbalo](https://www.metmuseum.org/art/collection/search/504386) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [The cimbál in Moravia, 2008](https://deepblue.lib.umich.edu/bitstream/2027.42/60835/1/jajohnst_1.pdf#page=107)
- [Cimbalom guide for composers](https://www.nicholastolle.com/composer-s-guide)
- [Course map and bridge divisions, Matěj Číp](https://www.cimbalomguy.com/cimbalom-string-layout/)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/cimbalom/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/cimbalom/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/cimbalom-model"
```
