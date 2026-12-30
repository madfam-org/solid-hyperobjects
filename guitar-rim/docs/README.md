# Guitar rim · Aros de guitarra

A single continuous wooden shell with integral linings and two blocks. Its [native graph](../rim.graph.json) and [CAD script](../main.py) share the millimetre frame. The origin is the centre of the heel end on the outer face of the soundboard. Positive x points toward the tail, y toward string 1 and z out of the top.

For the full-size preset, [one instrument manufacturer](https://usa.yamaha.com/musical-instruments/guitars-basses-amps/products/classical-nylon-guitars/c-cx/specs.html) and [an independent maker](https://www.salaguitars.com/en/classical-guitares/diane/) both give a 490 mm body length, 370 mm lower bout and 650 mm scale. [Other builds](https://www.andyculpepper.com/contactorder) include 485 × 371 mm at that scale. Only the shared dimensions name the preset. The rest are original design choices. No outline or plan was traced.

## Construction

The two convex radii are 103/490 and 140/490 of the length L. Their horizontal radii land on the end flats. Common normals at 31° and 48° from the transverse direction fix the waist radius R by

```text
L = u + v + (u + R) sin(31°) + (v + R) sin(48°)
```

The lower half-width sets the transverse centre of the lower circle. Follow the same normals to recover the other centres. Each inset keeps those centres and shifts all radii by the same amount, inward on the bouts and outward at the waist.

At the defaults the box is 99 mm deep including the 2.7 mm top and 2.6 mm back. The 2.1 mm wall carries an extra 5.5 mm of bearing width over the first and last 9 mm of height. The blocks extend 20 and 14 mm inside the wall. The heel datum sits 30 mm below the fingerboard glue plane. Match plate gauges, outline and heel height before joining. The single shell describes finished material, with no allowance for bending, glue or tools.

**Unmeasured.** This design has no built specimen or load rating.

## En español

Pieza continua de madera con pestañas y dos tacos integrados. El origen está en el centro del extremo del talón, a la altura exterior de la tapa. El eje x apunta a la culata, y a la primera cuerda y z al exterior de la tapa. Los arcos de los lóbulos y la cintura se unen tangencialmente. Los contornos interiores conservan sus centros. Las dos fuentes citadas coinciden en 490 × 370 mm y una escala de 650 mm. Las demás medidas son de diseño.

La profundidad de 99 mm incluye las dos placas. Los aros de 2.1 mm se ensanchan otros 5.5 mm durante 9 mm en cada borde. Comprueba los espesores, el perfil y la altura del talón antes de unirlos. Sin medir, sin márgenes de mecanizado y sin ensayo de carga.
