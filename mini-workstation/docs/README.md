# Miniature workstation · Puesto de trabajo en miniatura

An original tabletop prop. The desktop is centred on the XY origin. The feet
rest at Z = 0, the screen looks toward −Y and the width runs along X.
The default envelope measures 48 × 24 × 36 mm.

Miniatura original para dioramas. El tablero está centrado en el origen XY.
Las patas apoyan en Z = 0, la pantalla mira hacia −Y y el ancho sigue el eje X.
La pieza mide 48 × 24 × 36 mm con los valores iniciales.

| Parameter · Parámetro | Range · Intervalo (mm) | Default · Inicial |
| --- | --- | --- |
| desk_width | 32–72 | 48 |
| desk_depth | 20–36 | 24 |
| desk_height | 12–28 | 16 |
| monitor_width | 20–36 | 26 |

Allow 3 mm on each side of the monitor. The total height in millimetres is
`desk_height + 4 + monitor_width * 8/13`.

Deja 3 mm a cada lado del monitor. La altura total en milímetros es
`desk_height + 4 + monitor_width * 8/13`.

## Rendering · Renderizado

From the cartridge directory · Desde el directorio del modelo

```sh
openscad --backend=Manifold -o workstation.stl main.scad
openscad --backend=Manifold -D render_mode=4 -o screen.stl main.scad
```

For another OpenSCAD scene · Para otra escena de OpenSCAD

```scad
use <mini-workstation/main.scad>
mini_workstation(part=0, desk_width=60, desk_height=26, monitor_width=36);
```

| render_mode / part | Material group · Grupo | Bodies · Sólidos |
| --- | --- | --- |
| 0 | Complete workstation · Puesto completo | 1 |
| 1 | Desktop · Tablero | 1 |
| 2 | Legs and apron · Patas y faldón | 1 |
| 3 | Monitor, keyboard base and mouse · Monitor, base del teclado y ratón | 3 |
| 4 | Screen · Pantalla | 1 |
| 5 | Keycaps · Teclas | 21 |
| 6 | Chart bars · Barras del gráfico | 5 |

Keep groups 1–6 in the same coordinate system when colouring a scene.
Their joints overlap. For printing use group 0 and plan support under the
desktop and display. Test small details on your printer first.

Conserva las coordenadas comunes de los grupos 1–6 al aplicar color a la escena.
Las uniones se solapan. Para imprimir, usa el grupo 0 y prevé soportes bajo el
tablero y la pantalla. Prueba los detalles pequeños en tu impresora.
