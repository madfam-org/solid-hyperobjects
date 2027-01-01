# Drum pedal · Pedal de batería

Foot plate hinged at the heel.

The transmitted stroke triggers a bass beater or closes the hi-hat. The linkage beyond the plate belongs to the stage mechanism.

A flat heel extending past the pivot would dig into its support when pressed. The forward edge now follows a 6 mm arc centred on the hinge. The underside runs tangent from that arc to the toe. The fixed axis and the vertical stroke at 83% of reach stay unchanged. The toe plate thickness varies with the geometry.

[Native graph](../pedal.graph.json) · [CadQuery](../main.py) · [Controls and seats](../project.json)

## En español

Placa de pie articulada en el talón.

La pisada mueve el mazo del bombo o cierra los contratiempos. El enlace posterior a la placa corresponde al mecanismo de escena.

Un talón plano que se prolongara por delante del pivote invadiría el apoyo al pisar el pedal. El borde delantero sigue un arco de 6 mm de radio centrado en el eje. La cara inferior sale tangente del arco hasta la punta. Se conservan el eje y el recorrido vertical al 83 % del alcance. El espesor en la punta varía con la geometría.

## Verify travel · Verificación del recorrido

Let `u = 0.4 × rise / reach`. At the end of the arc, the rotation is `2 atan(u)`. The toe has fallen by `(0.664 × rise + 2u² × (rise − 6)) / (1 + u²)`. This exceeds the declared `0.61 × rise` stroke throughout the parameter range. The heel stays seated during the rigid sweep. Pin clearances, bearings, friction and external linkages are outside this check.

Con `u = 0,4 × altura / alcance`, el ángulo al final del arco es `2 atan(u)`. La punta ha bajado `(0,664 × altura + 2u² × (altura − 6)) / (1 + u²)`. Este descenso supera el recorrido de `0,61 × altura` en todo el intervalo de parámetros. El talón mantiene el apoyo durante el giro rígido. La prueba excluye holguras del pasador, cojinetes, fricción y enlaces externos.

[Travel tests · Pruebas del recorrido](../tests/test_geometry.py)

```sh
y4d-spec check ./drum-pedal --render --require-openscad --parity --openscad-path libs --openscad-path .
python -m pytest -q drum-pedal/tests
```

## References · Referencias

- [Drum set configuration, Yamaha](https://hub.yamaha.com/music-educators/instruments/perc/drum-set-configuration/) · Layout / Distribución

Dimensions in millimetres. Original parametric design. No physical specimen has been measured. Check material, clearance and loads separately.

Dimensiones en milímetros. Diseño paramétrico original sin medición de un ejemplar físico. Verifica el material, las holguras y las cargas por separado.
