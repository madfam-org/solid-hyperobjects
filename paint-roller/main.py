"""Paint roller study. All parts share a frame in mm. The sleeve spins about X.

One body per part. The handle extends towards -Y. The wire is modelled with
rounded joints, without retention hardware. This is a layout model.
"""
import cadquery as cq


def param(read, fallback):
    try:
        return read()
    except NameError:
        return fallback


span = float(param(lambda: sleeve_width, 180))
diameter = float(param(lambda: sleeve_diameter, 48))
handle_length = float(param(lambda: grip_length, 112))
part_id = param(lambda: target_part, "sleeve")
radius = diameter / 2
arm = span / 2 + 16
drop = radius + 38
wire_r = 3.0
bore = wire_r + 0.4


def sleeve():
    # The length is centred on the origin to keep the paint patch symmetric.
    tube = (cq.Workplane("YZ", origin=(-span / 2, 0, 0))
            .circle(radius).extrude(span).edges("%Circle").fillet(2))
    return tube.cut(cq.Workplane("YZ", origin=(-span / 2 - 1, 0, 0))
                    .circle(bore).extrude(span + 2))


def frame():
    # Continuous wire from the free end of the spindle to the handle socket.
    points = [(-span / 2 - 2, 0, 0), (arm, 0, 0), (arm, -drop, 0),
              (0, -drop - 20, 0), (0, -drop - 75, 0)]
    # Round each bend in the centreline before sweeping the circular section.
    # The arc starts and ends 10 mm from the virtual corner along each leg.
    path = cq.Workplane("XY").moveTo(*points[0][:2])
    for a, b, c in zip(points, points[1:], points[2:]):
        start, vertex, end = cq.Vector(*a), cq.Vector(*b), cq.Vector(*c)
        entering = vertex + (start - vertex).normalized() * 10
        leaving = vertex + (end - vertex).normalized() * 10
        path = path.lineTo(entering.x, entering.y)
        path = path.tangentArcPoint((leaving.x, leaving.y), relative=False)
    path = path.lineTo(*points[-1][:2])
    return cq.Workplane("YZ", origin=points[0]).circle(wire_r).sweep(path)


def grip():
    # XZ workplanes extrude down -Y. A blind socket surrounds 35 mm of wire.
    start = -drop - 40
    body = (cq.Workplane("XZ", origin=(0, start, 0)).circle(14)
            .extrude(handle_length).edges("%Circle").fillet(5))
    socket = cq.Workplane("XZ", origin=(0, start + 1, 0)).circle(bore).extrude(39)
    loop = (cq.Workplane("XY", origin=(0, start - handle_length + 14, -16))
            .circle(4.5).extrude(32))
    return body.cut(socket).cut(loop)


result = {"sleeve": sleeve, "frame": frame, "grip": grip}[part_id]()
