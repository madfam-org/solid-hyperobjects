# Paint roller

Compare the reach of a trim roller, a wall roller and a wide sleeve. This CadQuery model separates the sleeve, bent wire frame and grip so an illustration can show the sleeve turning while the handle stays still.

## Coordinate system

All distances are in millimetres. The origin is the centre of the sleeve. Its axle runs along X. The handle points down the negative Y axis. The front view looks along negative Z. All three parts use that same origin. Render each part once and rotate only the sleeve about X.

| Parameter | Default | Range |
| --- | ---: | ---: |
| Sleeve width | 180 | 90–270 |
| Outside diameter | 48 | 30–70 |
| Grip length | 112 | 80–160 |

The spindle radius is 3 mm. Both sockets have 0.4 mm of radial clearance. The handle receives 35 mm of wire and leaves 3 mm at the bottom of its socket. For a rolling illustration with no slip, the magnitude of the rotation in radians is the distance travelled divided by the outer radius.

This is a layout study. The assembly omits the retaining cage, fasteners and fabric compression. It has no load rating. Check print volume for the wider presets, including the extra reach of the wire frame.

## Reproduction

From the repository root with the pinned specification tools installed, run the geometry gate.

```sh
y4d-spec check ./paint-roller --render --require-openscad --parity --openscad-path libs --openscad-path .
```

CadQuery is the only kernel supplied. The check renders three individual solids at the defaults and each preset. No second-kernel comparison is available.
