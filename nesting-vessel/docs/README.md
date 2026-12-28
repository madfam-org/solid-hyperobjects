# Matryoshka nesting vessel / Muñeca rusa encajable

Last Updated: 2026-12-27

Two open shells make a hollow figure with a flat foot, a flat crown and a sliding waist.
One member of a graded family is one cartridge instance. An original profile of revolution
gives each diameter the same proportions. The five front elevations are original painting guides. Printed geometry stays smooth.

Dos mitades abiertas forman una figura hueca con base y coronilla planas. La unión de la
cintura es deslizante. Cada tamaño de la serie corresponde a una instancia. El perfil de
revolución es original. Imprime ambas mitades con la abertura hacia arriba y prueba los
aros con el material definitivo antes de imprimir la serie.

## Five paint studies / Cinco guías de pintura

| Diameter × height (mm) | Front elevation | Bead-sized compartment |
| --- | --- | --- |
| 32 × 48 | [Mouse / Ratón](projections/mouse-front.svg) | Smallest / Menor |
| 44 × 66 | [Fox / Zorro](projections/fox-front.svg) | 2 |
| 56 × 84 | [Jaguar](projections/jaguar-front.svg) | 3 |
| 68 × 102 | [Zebra / Cebra](projections/zebra-front.svg) | 4 |
| 80 × 120 | [White elephant / Elefante blanco](projections/elephant-front.svg) | Largest / Mayor |

The SVGs are orthographic finish references, framed to the whole diameter and height.
Their gold seam sits at 41% of the height from the foot. Keep paint off the joint.
Empty the five dolls before nesting them smallest first. Use the two ring presets
to test the same material at both ends of the series.

Los dibujos muestran el acabado de frente. Deja libre de pintura la unión dorada.
Vacía las cinco figuras antes de guardarlas una dentro de otra. Empieza por el ratón.
Prueba los aros de 32 y 80 mm en el material definitivo.

## Making a pair

- Choose the diameter in millimetres. Height is 1.5 times diameter. The joint lies at 41%
  of the full height from the foot. Each part is already oriented for its own print.
- Select `coupon` for two open test rings. The lower ring keeps the 4 mm tongue and its
  tapered support. Match the material, orientation and settings of the full part. Try
  several radial clearances on the printer. A diametral gap is twice the slider value.
- Keep both mating surfaces bare. A slip joint needs two-handed handling. It has no
  catch and is not intended to support the weight of the lower half.
- For assembly move the base right and the cap left by half the diameter plus 2 mm
  to centre each part. Turn the cap 180° about X and raise it by the full height. The shell wall is a 1.8 mm radial inset with 1.8 mm flat ends.
  The tongue has a 1.2 mm radial wall before the tip bevel.
- The small decorative vessels are for adult handling. Keep loose parts together.

## Checking a series

For an initial graded set, start 12 mm apart in diameter. Closer sizes need their own
assessment. Place the smaller closed vessel upright on the larger one's interior floor.
The receiving mouth, the throat of the descending cap and the final headroom all matter.
The [section test](../tests/fit.py) checks the paths against the profile used in the actual
cartridge. It includes impossible neighbours as negative controls. The radial finish
allowance is an extra outer envelope on the child. No tilt, warpage, friction, flex,
surface wear or added axial thickness is modelled.

```sh
python3 nesting-vessel/tests/fit.py
y4d-spec check ./nesting-vessel --render --require-openscad --parity --openscad-path libs --openscad-path .
```

CadQuery source, one connected body per part. See the [manifest](../project.json) and
[licence](../LICENSE). This is a prototype. Measure the finished fit before reuse.

## Four-colour plates / Placas de cuatro colores

Each front elevation uses four solid swatches, including its ground. Make
one animal per print session. Match the ground to the base filament, then
use up to three accents. Use that same ground for the bare bore and mating
faces. The SVG is a registration and colour guide. An STL carries no paint
assignments. Check the slicer's filament list or apply the accents by hand.
Keep the joint clean.

Cada alzado usa cuatro tintas, incluido el fondo. Imprime una figura por sesión
con el color base y hasta tres acentos. El SVG guía el acabado. El STL no
asigna filamentos. Revisa la lista de materiales en el laminador o pinta los
acentos a mano. Deja la unión y el interior sin pintura.
