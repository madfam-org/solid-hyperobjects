# Damper pedal · Pedal de resonancia

A foot-operated damper lift.

The pedal lifts dampers through a remote linkage. Use pedal position to control residual ringing across the string bank. The mechanism beyond the toe is outside the model.

A flat heel extending past the pivot would dig into its support when pressed. The forward edge now follows a 6 mm arc centred on the hinge. The underside runs tangent from that arc to the toe. The fixed axis and the vertical stroke at 83% of reach stay unchanged. The toe plate thickness varies with the geometry.

[Native graph](../pedal.graph.json) · [CadQuery](../main.py) · [Controls and seats](../project.json)

## En español

Elevador de apagadores de pie.

El pedal levanta los apagadores por un enlace externo. Su posición controla la resonancia de las cuerdas. Se omite el mecanismo tras la punta.

Un talón plano que se prolongara por delante del pivote invadiría el apoyo al pisar el pedal. El borde delantero sigue un arco de 6 mm de radio centrado en el eje. La cara inferior sale tangente del arco hasta la punta. Se conservan el eje y el recorrido vertical al 83 % del alcance. El espesor en la punta varía con la geometría.

## Verify travel · Verificación del recorrido

Let `u = 0.4 × rise / reach`. At the end of the arc, the rotation is `2 atan(u)`. The toe has fallen by `(0.664 × rise + 2u² × (rise − 6)) / (1 + u²)`. This exceeds the declared `0.61 × rise` stroke throughout the parameter range. The heel stays seated during the rigid sweep. Pin clearances, bearings, friction and external linkages are outside this check.

Con `u = 0,4 × altura / alcance`, el ángulo al final del arco es `2 atan(u)`. La punta ha bajado `(0,664 × altura + 2u² × (altura − 6)) / (1 + u²)`. Este descenso supera el recorrido de `0,61 × altura` en todo el intervalo de parámetros. El talón mantiene el apoyo durante el giro rígido. La prueba excluye holguras del pasador, cojinetes, fricción y enlaces externos.

[Travel tests · Pruebas del recorrido](../tests/test_geometry.py)

```sh
y4d-spec check ./damper-pedal --render --require-openscad --parity --openscad-path libs --openscad-path .
python -m pytest -q damper-pedal/tests
```

## References · Referencias

- [Cimbalom · Címbalo](https://www.metmuseum.org/art/collection/search/504386) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [The cimbál in Moravia, 2008](https://deepblue.lib.umich.edu/bitstream/2027.42/60835/1/jajohnst_1.pdf#page=107)
- [Cimbalom guide for composers](https://www.nicholastolle.com/composer-s-guide)
- [Course map and bridge divisions, Matěj Číp](https://www.cimbalomguy.com/cimbalom-string-layout/)

Dimensions in millimetres. Original parametric design. No physical specimen has been measured. Check material, clearance and loads separately.

Dimensiones en milímetros. Diseño paramétrico original sin medición de un ejemplar físico. Verifica el material, las holguras y las cargas por separado.
