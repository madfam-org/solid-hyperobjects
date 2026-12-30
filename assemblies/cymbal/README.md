# Hand cymbal · Platillo de choque

A bronze shell with a central through-hole and a flexible grip.

A 381 mm outside diameter follows one museum example. Axial thickness varies from 1.91 to 1.21 mm. Suspend one assembly by its loop for a mallet stroke. For a clash, use a second independent instance and bring their edges into contact. The player’s two hands are free boundaries. The assembly holds no spacer between the plates.

[Assembly](assembly.json) · 2 components · 1 mates · CERN-OHL-W-2.0

## En español

Plato de bronce con un ojal central y un asa flexible.

El diámetro de 381 mm sigue un ejemplo de museo. El espesor axial varía de 1.91 a 1.21 mm. Cuelga un ensamble para el golpe con maza. Para el choque usa dos instancias independientes y junta los bordes. Las manos del intérprete quedan libres y no hay separador entre platos.

## Parts · Piezas

| Count · Cantidad | Source · Fuente | Supply · Obtención |
| ---: | --- | --- |
| 1 | [crash-plate](../../crash-plate/docs/README.md) | Buy · Comprar |
| 1 | [cymbal-strap](../../cymbal-strap/docs/README.md) | Buy · Comprar |

The table covers modelled components. Buy formed heads, reeds, strings and other items marked for purchase to the dimensions in the assembly. Their models carry contact or vibration geometry. Keep them out of print lists.

La tabla cubre los componentes modelados. Adquiere los parches formados, lengüetas, cuerdas y demás piezas de compra según las medidas del ensamble. Sus modelos describen el contacto o la vibración. Exclúyelos de la lista de impresión.

## Dimensions · Dimensiones

- [Cymbals · Platillos](https://www.metmuseum.org/art/collection/search/504922) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [VSL, hand cymbals · Platillos de mano](https://www.vsl.co.at/academy/percussion/cymbals)
- [Bao et al., tapered shells · Platos de espesor variable](https://researchportal.ip-paris.fr/en/publications/nonlinear-vibrations-of-thin-plates-with-variable-thickness-appli/)

These unmeasured design values describe one numerical example. The cited examples inform the proportions. Component parameters in the assembly give the actual dimensions in millimetres. Verify fits, loads and materials before fabrication.

Los valores sin medir describen un ejemplo numérico. Las referencias orientan sus proporciones. Los parámetros de cada pieza indican las dimensiones del ensamble en milímetros. Verifica los ajustes, las cargas y los materiales antes de fabricar.

## Rebuild · Reconstrucción

```sh
parts=$(python -c 'import hyperobjects_standard_parts as p; print(p.__path__[0] + "/parts")')
y4d-spec assembly check assemblies/cymbal/assembly.json --commons . --standard-parts "$parts" --collision
y4d-spec twin build assemblies/cymbal/assembly.json --commons . --analysis --tolerance 0.018 --angular-tolerance 0.09 --out "/tmp/cymbal-model"
```
