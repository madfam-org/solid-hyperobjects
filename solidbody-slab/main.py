"""Two-pickup body · Cuerpo de dos pastillas · CERN-OHL-W-2.0

A solid slab with two through-grain pickup wells and a control route on the underside. The asymmetrical outline is built from independent functional arcs.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 405))
width = float(PARAM(lambda: width, 329))
thickness = float(PARAM(lambda: thickness, 44))
joint_width = float(PARAM(lambda: joint_width, 57))
near_x = float(PARAM(lambda: near_x, 147))
far_x = float(PARAM(lambda: far_x, 216))
pocket_depth = float(PARAM(lambda: pocket_depth, 16))
socket = float(PARAM(lambda: socket, 23))
pocket_width = float(PARAM(lambda: pocket_width, 78))

body_length = length
half = width / 2
neck = joint_width / 2
perimeter = (
    cq.Workplane("XY")
    .moveTo(*(0, -neck))
    .lineTo(*(0, neck))
    .threePointArc(
        ((body_length) * (0.154), (half) * (0.309)),
        ((body_length) * (0.157), (half) * (0.54)),
    )
    .threePointArc(
        ((body_length) * (0.072), (half) * (0.615)),
        ((body_length) * (0.023), (half) * (0.703)),
    )
    .threePointArc(
        ((body_length) * (0.103), (half) * (0.866)),
        ((body_length) * (0.218), (half) * (0.849)),
    )
    .threePointArc(
        ((body_length) * (0.34), (half) * (0.745)),
        ((body_length) * (0.45), (half) * (0.723)),
    )
    .threePointArc(
        ((body_length) * (0.556), (half) * (0.835)),
        ((body_length) * (0.684), (half) * (0.986)),
    )
    .threePointArc(
        ((body_length) * (0.837), (half) * (0.913)),
        ((body_length) * (0.924), (half) * (0.618)),
    )
    .threePointArc(
        ((body_length) * (1), (half) * (0.123)),
        ((body_length) * (0.977), (half) * (-0.355)),
    )
    .threePointArc(
        ((body_length) * (0.893), (half) * (-0.856)),
        ((body_length) * (0.676), (half) * (-0.955)),
    )
    .threePointArc(
        ((body_length) * (0.504), (half) * (-0.808)),
        ((body_length) * (0.356), (half) * (-0.771)),
    )
    .threePointArc(
        ((body_length) * (0.233), (half) * (-0.883)),
        ((body_length) * (0.1), (half) * (-0.996)),
    )
    .threePointArc(
        ((body_length) * (-0.064), (half) * (-0.986)),
        ((body_length) * (-0.163), (half) * (-0.731)),
    )
    .threePointArc(
        ((body_length) * (-0.066), (half) * (-0.557)),
        ((body_length) * (0.049), (half) * (-0.549)),
    )
    .threePointArc(((body_length) * (0.156), (half) * (-0.375)), (0, -neck))
    .close()
)
stock_blank = perimeter.extrude(thickness)
stock = stock_blank.translate((0, 0, -thickness))
near_pocket_blank = (
    cq.Workplane("XY")
    .rect(socket, pocket_width)
    .extrude(pocket_depth + 1)
    .translate((0, 0, -(pocket_depth + 1) / 2))
)
near_pocket = near_pocket_blank.translate(
    (near_x, 0, (-pocket_depth) + ((pocket_depth + 1) * (0.5)))
)
route_near = stock.cut(near_pocket)
far_pocket_blank = (
    cq.Workplane("XY")
    .rect(socket, pocket_width)
    .extrude(pocket_depth + 1)
    .translate((0, 0, -(pocket_depth + 1) / 2))
)
far_pocket = far_pocket_blank.translate(
    (far_x, 0, (-pocket_depth) + ((pocket_depth + 1) * (0.5)))
)
route_far = route_near.cut(far_pocket)
circuit_blank = (
    cq.Workplane("XY")
    .rect(length * 0.298, width * 0.12)
    .extrude(thickness * 0.71)
    .translate((0, 0, -(thickness * 0.71) / 2))
)
circuit = circuit_blank.translate(
    (length * 0.692, width * 0.256, (-thickness - 1) + ((thickness * 0.71) * (0.5)))
)
body = route_far.cut(circuit)
result = body
