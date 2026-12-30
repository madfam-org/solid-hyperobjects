"""String peg · Clavija de cuerda · CERN-OHL-W-2.0

A single turned shaft with a collar, a short extension and an elliptical paddle. The collar meets the outside cheek.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


diameter = float(PARAM(lambda: diameter, 7.1))
reach = float(PARAM(lambda: reach, 28))
length = float(PARAM(lambda: length, 24))
wing = float(PARAM(lambda: wing, 20))
thickness = float(PARAM(lambda: thickness, 6))

post_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(diameter / 2, reach, cq.Vector(0, 0, -(reach) / 2))]
)
post = post_blank.translate((0, 0, (-reach) + ((reach) * (0.5))))
shaft = post.rotate((0, 0, 0), (1, 0, 0), 90)
collar_blank = cq.Workplane("XY").newObject(
    [
        cq.Solid.makeCylinder(
            diameter * 0.72, diameter * 0.53, cq.Vector(0, 0, -(diameter * 0.53) / 2)
        )
    ]
)
collar = collar_blank.translate((0, 0, (diameter * 0.53) * (0.5)))
flare = collar.rotate((0, 0, 0), (1, 0, 0), 90)
stalk_blank = cq.Workplane("XY").newObject(
    [
        cq.Solid.makeCylinder(
            diameter * 0.42, length * 0.59, cq.Vector(0, 0, -(length * 0.59) / 2)
        )
    ]
)
stalk = stalk_blank.translate((0, 0, (length * 0.59) * (0.5)))
link = stalk.rotate((0, 0, 0), (1, 0, 0), 90)
oval = cq.Workplane("XY").center(0, -length * 0.68).ellipse(wing / 2, length * 0.32)
hand_blank = oval.extrude(thickness)
hand = hand_blank.translate((0, 0, -thickness / 2))
shaft_cap = shaft.union(flare)
tab = link.union(hand)
peg = shaft_cap.union(tab)
result = peg
