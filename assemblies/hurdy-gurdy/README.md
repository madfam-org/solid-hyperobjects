# Hurdy-gurdy · Zanfona

A rotating bow drives two chanters and four open wires. Twenty-four paired tangents change the playing length. A small rocking bridge responds to crank acceleration.

G/C layout. Both chanters sound G4. The trompette, mouche and two drones carry C4, G3, C3 and G2. A 174 mm wheel on a 360 mm scale sets a different height for each wire from the exact rim radius. Both tangent pins approach from the same side. The main journal carries a continuous revolute joint. The wetting, rosin, cotton, dressing and tension remain unmeasured. The geometry stops at the speaking lengths and omits tuning hardware.

[Assembly](assembly.json) · 50 components · 49 mates · CERN-OHL-W-2.0

## En español

Un arco giratorio excita dos cuerdas melódicas y cuatro libres. Veinticuatro tangentes dobles modifican el largo vibrante. Un pequeño puente basculante responde a la aceleración de manivela.

Distribución sol/do. Las dos cuerdas melódicas dan sol4. Trompette, mouche y bordones dan do4, sol3, do3 y sol2. Una rueda de 174 mm en escala de 360 mm fija la altura de cada cuerda desde el radio exacto. Las tangentes se acercan del mismo lado. El apoyo principal lleva articulación de giro continuo. Humedad, resina, algodón, acabado y tensión sin medir. El modelo se limita a los tramos vibrantes y omite clavijas.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 2 | `bearing-608` · catalogue | Buy · Comprar |
| 6 | `instrument-string` · catalogue | Buy · Comprar |
| 1 | [bow-wheel](../../bow-wheel/docs/README.md) | Make · Fabricar |
| 1 | [buzzing-bridge](../../buzzing-bridge/docs/README.md) | Make · Fabricar |
| 6 | [end-rider](../../end-rider/docs/README.md) | Make · Fabricar |
| 6 | [start-rider](../../start-rider/docs/README.md) | Make · Fabricar |
| 1 | [tangent-box](../../tangent-box/docs/README.md) | Make · Fabricar |
| 24 | [tangent-key](../../tangent-key/docs/README.md) | Make · Fabricar |
| 1 | [wheel-case](../../wheel-case/docs/README.md) | Make · Fabricar |
| 1 | [wheel-crank](../../wheel-crank/docs/README.md) | Make · Fabricar |
| 1 | [wheel-soundboard](../../wheel-soundboard/docs/README.md) | Make · Fabricar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Mechanism of the hurdy-gurdy](https://gurdyworld.com/gurdyblogs/what-is-the-hurdy-gurdy-a-complete-introduction/)
- [Register and pitch layout](https://gurdyworld.com/gurdyblogs/tuning/)
- [Scale and wheel diameter](https://drehleierwerkstatt.de/en/hurdygurdies/largo/properties/)
- [Hurdy-gurdy · Zanfona](https://www.metmuseum.org/art/collection/search/501642) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/hurdy-gurdy/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/hurdy-gurdy/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/hurdy-gurdy-model"
```
