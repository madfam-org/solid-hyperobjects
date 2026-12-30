# Guitar saddle · Selleta de guitarra

A removable saddle with six independent lands. Both the [native graph](../saddle.graph.json) and [CAD script](../main.py) place the origin on the centre of the slot floor. The speaking lengths end on the ridge at x = 0. String 1 is at positive y.

The [fretted neck](../../fretted-neck/docs/README.md) puts the string axes at 7.7 and 13.5 mm. The [bridge](../../guitar-bridge/docs/README.md) puts the floor at 5 mm. Each land drops below the 8.5 mm axis by its string radius times √(1 + (5.8/650)²). This is the lower envelope at fixed x of the inclined cylinder. The two sides of the ridge fall away with a slope of one half. The six default gauges come from the [instrument string catalogue](https://github.com/madfam-org/hyperobjects-spec/blob/3d7e5ca6e16f62cd55ca50760d870ec8d8178c58/src/hyperobjects_standard_parts/parts/instrument-string.json).

This design fits that rise and run. It does not compensate intonation. Recheck contact when changing the geometry. **Unmeasured.** Allow for finishing and fit in a real slot.

## En español

Selleta desmontable con seis apoyos. El origen está en el centro del fondo de la ranura. Cada cuerda toca la cresta en x = 0, la primera del lado y positivo. El eje se sitúa 8.5 mm sobre el fondo. Se descuenta el radio proyectado de cada cuerda para respetar la inclinación de 5.8 mm en 650 mm. Los calibres proceden del catálogo de cuerdas citado. Diseño sin medir ni compensación de afinación. Vuelve a revisar los contactos si cambian la altura o la escala.
