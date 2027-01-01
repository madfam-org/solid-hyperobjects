# Piano key · Tecla de piano

A stepped wooden lever with space to turn over the balance rail.

The naturals widen at the front. Raised keys sit between their shoulders. The finger lands at 86% of the forward reach. Key dip is the vertical travel in millimetres at that contact. The drawing omits cap, bushing and pin.

A flat underside would press into the front half of the [balance rail](../../keyboard-bed/docs/README.md) as soon as the key moves. This lever keeps a flat seat behind the pivot and a ramp in front. The cut reaches its deepest point 13 mm toward the player, clearing the widest centred rail (25 mm), and returns to the full section over 3 mm.

Let `r = 0.86 × reach` and `t = thickness`. Turning through an angle `θ` drops the finger contact by `r sin(θ) + t (1 − cos(θ))`. For the allowed travel, `dip / r ≤ 14 / (0.86 × 54)`, so `tan(θ) ≤ 1.049 × dip / r`. The cut uses a slope of `1.1 × dip / r`. The resulting margin applies only to this rigid, centred hinge. Check the bed, lever and action together when changing dimensions.

[Native graph](../key.graph.json) · [CadQuery](../main.py) · [Controls and seats](../project.json)

## En español

Palanca de madera escalonada con espacio para girar sobre el travesaño de apoyo.

Las teclas naturales se ensanchan al frente. Las elevadas encajan entre los hombros. El dedo pulsa al 86 % del tramo delantero. El calado es el recorrido vertical en milímetros en ese punto. El modelo omite chapa, casquillo y pasador.

Una cara inferior plana invadiría la mitad delantera del [travesaño de apoyo](../../keyboard-bed/docs/README.md) al pulsar la tecla. Esta palanca conserva un asiento plano detrás del pivote y una rampa delante. El rebaje alcanza su profundidad máxima a 13 mm del pivote hacia el intérprete, más allá del borde del travesaño centrado más ancho (25 mm). Recupera la sección completa en 3 mm.

Con `r = 0.86 × reach` y `t = thickness`, al girar un ángulo `θ` el punto de contacto desciende `r sin(θ) + t (1 − cos(θ))`. Para el recorrido admitido, `dip / r ≤ 14 / (0.86 × 54)`, de modo que `tan(θ) ≤ 1.049 × dip / r`. La pendiente del rebaje es `1.1 × dip / r`. El margen solo vale para este pivote rígido y centrado. Al cambiar las medidas, verifica el bastidor, la palanca y la mecánica en conjunto.

## Check travel · Verificación del recorrido

From the repository root with the [pinned geometry tools](../../CONTRIBUTING.md), run

Desde la raíz del repositorio con las [herramientas de geometría indicadas](../../CONTRIBUTING.md), ejecuta

```sh
y4d-spec check ./piano-key --render --require-openscad --parity --openscad-path libs --openscad-path .
python -m pytest -q piano-key/tests
```

The [test](../tests/test_geometry.py) intersects every key with its keyboard bed at 25%, 50%, 75% and 100% dip. Its scope is the lever and bed. Pin friction, bushings, wear and moving neighbours require additional tests.

La [prueba](../tests/test_geometry.py) comprueba la intersección de cada tecla con su bastidor al 25 %, 50 %, 75 % y 100 % del calado. Solo abarca la palanca y el bastidor. La fricción del pasador, los casquillos, el desgaste y el movimiento de teclas vecinas requieren pruebas adicionales.

## References · Referencias

- [PASK, keyboard sizes](https://paskpiano.org/about/). A conventional octave spans about 165 mm. / Una octava convencional mide unos 165 mm.
- [Yamaha, hammer and bridge](https://www.yamaha.com/en/musical_instrument_guide/piano/mechanism/mechanism002.html)

Dimensions in millimetres. Original parametric design. No physical specimen has been measured. Check material, clearance and loads separately.

Dimensiones en milímetros. Diseño paramétrico original sin medición de un ejemplar físico. Verifica el material, las holguras y las cargas por separado.
