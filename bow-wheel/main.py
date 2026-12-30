"""Bowing wheel · Rueda de fricción · CERN-OHL-W-2.0

A round bowing surface turns with its 8 mm nominal spindle. The hub blends into the rim through two concentric steps. The assembly carries the continuous rotation joint.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


radius = float(PARAM(lambda: radius, 87))
stock = float(PARAM(lambda: stock, 12))
journal = float(PARAM(lambda: journal, 121))
extension = float(PARAM(lambda: extension, 53))

rim_stock_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(radius, stock, cq.Vector(0, 0, -(stock) / 2))]
)
rim_stock = rim_stock_blank.translate((0, 0, (stock) * (0.5)))
rim_axis = rim_stock.rotate((0, 0, 0), (0, 1, 0), 90)
rim = rim_axis.translate((-stock * 0.5, 0, 0))
lighten_stock_blank = cq.Workplane("XY").newObject(
    [
        cq.Solid.makeCylinder(
            radius * 0.846, stock + 2, cq.Vector(0, 0, -(stock + 2) / 2)
        )
    ]
)
lighten_stock = lighten_stock_blank.translate((0, 0, (stock + 2) * (0.5)))
lighten_axis = lighten_stock.rotate((0, 0, 0), (0, 1, 0), 90)
lighten = lighten_axis.translate((-stock * 0.5 - 1, 0, 0))
ring = rim.cut(lighten)
web_stock_blank = cq.Workplane("XY").newObject(
    [
        cq.Solid.makeCylinder(
            radius * 0.921, stock * 0.38, cq.Vector(0, 0, -(stock * 0.38) / 2)
        )
    ]
)
web_stock = web_stock_blank.translate((0, 0, (stock * 0.38) * (0.5)))
web_axis = web_stock.rotate((0, 0, 0), (0, 1, 0), 90)
web = web_axis.translate((-stock * 0.19, 0, 0))
hub_stock_blank = cq.Workplane("XY").newObject(
    [
        cq.Solid.makeCylinder(
            radius * 0.174, stock + 9, cq.Vector(0, 0, -(stock + 9) / 2)
        )
    ]
)
hub_stock = hub_stock_blank.translate((0, 0, (stock + 9) * (0.5)))
hub_axis = hub_stock.rotate((0, 0, 0), (0, 1, 0), 90)
hub = hub_axis.translate((-stock * 0.5 - 4.5, 0, 0))
rod_stock_blank = cq.Workplane("XY").newObject(
    [
        cq.Solid.makeCylinder(
            3.996,
            journal + extension + 12,
            cq.Vector(0, 0, -(journal + extension + 12) / 2),
        )
    ]
)
rod_stock = rod_stock_blank.translate((0, 0, (journal + extension + 12) * (0.5)))
rod_axis = rod_stock.rotate((0, 0, 0), (0, 1, 0), 90)
rod = rod_axis.translate((0, 0, 0))
bearing_shoulder_stock_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(4.61, 3.7, cq.Vector(0, 0, -(3.7) / 2))]
)
bearing_shoulder_stock = bearing_shoulder_stock_blank.translate((0, 0, 1.85))
bearing_shoulder_axis = bearing_shoulder_stock.rotate((0, 0, 0), (0, 1, 0), 90)
bearing_shoulder = bearing_shoulder_axis.translate((journal - 3.7, 0, 0))
inner_stop = rod.union(bearing_shoulder)
handle_shoulder_stock_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(6.64, 5.26, cq.Vector(0, 0, -(5.26) / 2))]
)
handle_shoulder_stock = handle_shoulder_stock_blank.translate((0, 0, 2.63))
handle_shoulder_axis = handle_shoulder_stock.rotate((0, 0, 0), (0, 1, 0), 90)
handle_shoulder = handle_shoulder_axis.translate((journal + extension - 5.26, 0, 0))
outer_stop = inner_stop.union(handle_shoulder)
disc = ring.union(web)
spindle = hub.union(outer_stop)
rotor = disc.union(spindle)
result = rotor
