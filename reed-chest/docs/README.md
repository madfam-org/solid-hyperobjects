# Reed chest · Caja de lengüetas

A two-faced wind block coupled to one end of a bellows.

The upper and lower rails carry two sets of plates. The open side faces the bellows. Mount a keyboard or a bass button row on the outer face. The plenum represents the air supply. Valve linkages and pallets are omitted.

Enable **Bass button guides** only for a bank of twelve [bass buttons](../../bass-button/docs/README.md). The holes are halfway up the outer face at the centre of each twelfth of its width. A 6.2 mm diameter and 3 mm depth give the accordion’s 5.76 mm stems 0.22 mm radial clearance and 0.4 mm beyond their full stroke. The 6 mm bass wall retains 3 mm behind each seat. The keyboard and organ faces remain plain. The design omits springs and valve linkage.

[Native graph](../chest.graph.json) · [CadQuery](../main.py) · [Controls and seats](../project.json)

## En español

Caja de aire de dos caras conectada a un extremo del fuelle.

Los bordes superior e inferior reciben las placas. El extremo abierto mira al fuelle. Monta un teclado o una fila de bajos en la cara externa. El hueco representa el suministro de aire. Se omiten las transmisiones y ventillas.

Activa **Guías de los botones de bajo** solo para una fila de doce [botones de bajo](../../bass-button/docs/README.md). Los alojamientos quedan a media altura, centrados en doce divisiones iguales del ancho. Con 6,2 mm de diámetro y 3 mm de profundidad, los vástagos de 5,76 mm tienen 0,22 mm de holgura radial y 0,4 mm adicionales al final del recorrido. Quedan 3 mm de la pared de 6 mm tras cada alojamiento. Las caras del teclado y del órgano quedan lisas. Se omiten los resortes y el enlace a las válvulas.

## Verify motion · Verificación del movimiento

[Travel and wall tests · Pruebas de recorrido y espesor](../tests/test_geometry.py)

```sh
y4d-spec check ./reed-chest --render --require-openscad --parity --openscad-path libs --openscad-path .
python -m pytest -q reed-chest/tests
```

## References · Referencias

- [Grinnell College Musical Instrument Collection, accordion](https://omeka-s.grinnell.edu/s/MusicalInstruments/item/2384)
- [Accordion · Acordeón](https://www.metmuseum.org/art/collection/search/502324) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)

Dimensions in millimetres. Original parametric design. No physical specimen has been measured. Check material, clearance and loads separately.

Dimensiones en milímetros. Diseño paramétrico original sin medición de un ejemplar físico. Verifica el material, las holguras y las cargas por separado.
