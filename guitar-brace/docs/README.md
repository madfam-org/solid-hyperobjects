# Guitar brace · Vareta de guitarra

One piece of wood, grain along x. The [graph](../brace.graph.json) extrudes the same six-point side section as the [script](../main.py). The origin is the centre of the glue face at z = 0. Height increases toward +z. A top brace is turned over by its mate. No negative scale is used.

Choose length, width, middle height, ramp length and tip height in millimetres. Each end keeps some material. To check stock volume independently, subtract the two triangular wedges from a rectangular blank.

```text
volume = width × (length × height − ramp_length × (height − tip_height))
```

[A luthier’s description](https://www.guitarrasfuentes.com/en/luthier-guitars/classical/classical/) documents a seven-member fan. The bar dimensions, additional bars, tapers and locations in our assembly are design choices. The graph can supply longitudinal fan members, closing strips and the larger cross braces on either plate.

**Unmeasured.** No glue thickness or strength prediction.

## En español

Una pieza de madera con la veta en x y el origen en el centro de la cara de encolado. La altura aumenta en z. Dos rebajes dejan material en las puntas. El volumen equivale al del bloque menos las dos cuñas triangulares. La fuente documenta un abanico de siete varetas. Las medidas, las posiciones y los demás refuerzos son decisiones de diseño. Sin medir y sin cálculo de resistencia.
