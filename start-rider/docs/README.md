# Individual nut · Cejuela individual

One string seat with a declared speaking line.

Mount a bought string at the line interface. The projected run locates the opposite bearing. Add splay and rise in quadrature for the true speaking length. The line describes a note before any shortening by the hand. Each assembly selects the playing technique.

[Native graph](../rider.graph.json) · [CadQuery](../main.py) · [Controls and seats](../project.json)

## Rising strings

The default profile keeps the original witness edge. Select `fit_strings` for an upward speaking line with a perpendicular end cut. A short horizontal seat then reaches the lowest point of that cut. Its underside slopes at 45° above the original foot. The seat spans the original width. It needs no side tilt because the wire rises away from its lowest point.

In millimetres, let `L` be `scale_length`, `s` be `splay`, `h` be `rise`, `r` be half the outside gauge and `H` be `height`. The line still starts at `(0, 0, H + r)`. Project the downward vertical onto the plane normal to `(L, s, h)`. With `F = sqrt(L² + s²)` and `N = sqrt(F² + h²)`, the contact lies at

```
x = r h L / (F N)
y = x s / L
z = H + r h² / (N (N + F))
```

The fitted profile requires a wider seat than the wire and a positive rise smaller than the run. The upper bound `r h / L < 0.09 H` keeps the bevel above the rear shoulder. The minimum reach of 0.00001 mm is a numerical check for STEP exchange. The seat may be much smaller than a practical machining allowance. These are unloaded contacts in a drawing. Check the adjacent fingerboard, tension, wear and practical setup separately.

The [tests](../tests/test_geometry.py) compare the original and fitted seats against the purchased wire solids in their assembly poses. Run both checks from the commons root.

```sh
y4d-spec check ./start-rider --render --require-openscad --parity --openscad-path libs --openscad-path .
python -m pytest -q start-rider/tests
```

## En español

Apoyo individual con una línea vibrante declarada.

Monta una cuerda comprada sobre la línea. El largo proyectado ubica el otro apoyo. Combina el desplazamiento y el desnivel en cuadratura para el largo vibrante. La línea describe la nota antes de acortarla con la mano. El ensamble determina la técnica.

## Cuerdas ascendentes

El perfil predeterminado conserva el borde original. Activa `fit_strings` cuando la cuerda ascienda y su extremo tenga un corte perpendicular al eje. Un apoyo horizontal a todo el ancho alcanza el punto más bajo del corte. El bisel inferior a 45° conserva la base y deja sitio al diapasón.

En las ecuaciones anteriores, `L` representa la escala proyectada, `s` el desplazamiento lateral, `h` el ascenso, `r` el radio exterior y `H` la altura nominal. El eje conserva su origen en `(0, 0, H + r)`. El punto de contacto se obtiene al proyectar la vertical descendente en el plano perpendicular a la cuerda.

El apoyo debe ser más ancho que la cuerda. El ascenso debe ser positivo e inferior al largo proyectado. La condición `r h / L < 0.09 H` deja el bisel por encima del hombro posterior. El avance mínimo de 0.00001 mm sirve para verificar el intercambio STEP. Algunas cotas del dibujo son menores que las tolerancias de fabricación. Las pruebas comparan los dos perfiles con las cuerdas del ensamble sin carga. Comprueba el diapasón, la tensión, el desgaste y el ajuste físico aparte.

## References · Referencias

- [Pirastro, vibrating string length](https://www.pirastro.com/public_pirastro/pages/en/Vibrating-String-Length/) · Length at working pitch / Longitud vibrante
- [Ruschil, workshop averages](https://www.ruschil.com/violin-measurements) · Violin / Violín
- [Instrument measurements, Lashof Violins](https://www.lashofviolins.com/useful-measurements.htm) · Neck and body stops / Mensura del cuello y caja

Dimensions in millimetres. Original parametric design. No physical specimen has been measured. Check material, clearance and loads separately.

Dimensiones en milímetros. Diseño paramétrico original sin medición de un ejemplar físico. Verifica el material, las holguras y las cargas por separado.
