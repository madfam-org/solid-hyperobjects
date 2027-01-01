# Brass valve housing · Camisa de válvula

One straight bore and two lateral sockets for the tuning loop.

Measure along the bore to the next station. The two branch seats face sideways. At rest the inlet and outlet communicate. In the sounding model a pressed control puts both side branches and the external loop in series. Detailed piston drilling is outside this stationary drawing.

The finger seat has a blind cylindrical guide for the [button stem](../../valve-button/docs/README.md). The four instruments use stems up to 8.5 mm in diameter. The 9 mm default leaves at least 0.25 mm radial clearance. The cut ends one wall above the straight bore. The blind return socket also ends one wall short of the guide. The outside port centres and the distance to the switching axis remain unchanged. The closed seat does not model the passages in a moving piston. Check clearance and sealing on a physical prototype.

[Native graph](../valve.graph.json) · [CadQuery](../main.py) · [Controls and seats](../project.json)

## En español

Un paso recto y dos asientos laterales para la bomba.

Mide a lo largo del tubo hasta la siguiente posición. Los asientos miran al costado. En reposo la entrada y la salida se comunican. Al pulsar, el modelo sonoro incluye los dos ramales y la bomba externa en serie. Se omite el taladro interno móvil.

El asiento tiene una guía cilíndrica ciega para el [vástago del pulsador](../../valve-button/docs/README.md). Los cuatro instrumentos usan vástagos de hasta 8,5 mm de diámetro. La guía de 9 mm deja al menos 0,25 mm de holgura radial. Entre la guía y el paso recto queda un espesor de pared. El alojamiento ciego del retorno conserva la misma separación. Se mantienen los centros de las bocas y la distancia hasta el eje de conmutación. El alojamiento cerrado no representa los pasos internos del pistón móvil. Verifica la holgura y la estanqueidad en un prototipo físico.

## Verify motion · Verificación del movimiento

[Travel and wall tests · Pruebas de recorrido y espesor](../tests/test_geometry.py)

```sh
y4d-spec check ./brass-valve --render --require-openscad --parity --openscad-path libs --openscad-path .
python -m pytest -q brass-valve/tests
```

## References · Referencias

- [Valve trumpet · Trompeta de válvulas](https://www.metmuseum.org/art/collection/search/501421) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [Euphonium · Bombardino](https://www.metmuseum.org/art/collection/search/501670) · The Metropolitan Museum of Art · [Open Access, CC0](https://github.com/metmuseum/openaccess/tree/458df4faa08b38e44f80d36396c7153914f7e15a)
- [UNSW, brass acoustics](https://newt.phys.unsw.edu.au/jw/brassacoustics.html)

Dimensions in millimetres. Original parametric design. No physical specimen has been measured. Check material, clearance and loads separately.

Dimensiones en milímetros. Diseño paramétrico original sin medición de un ejemplar físico. Verifica el material, las holguras y las cargas por separado.
