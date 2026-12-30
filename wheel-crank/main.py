"""Wheel crank · Manivela de rueda · CERN-OHL-W-2.0

The straight throw holds a rounded grip beyond the end of the spindle. The socket passes through both faces.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


stock = float(PARAM(lambda: stock, 12))
throw = float(PARAM(lambda: throw, 75))
reach = float(PARAM(lambda: reach, 54))

bar_blank = (
    cq.Workplane("XY").rect(stock, throw).extrude(21).translate((0, 0, -(21) / 2))
)
bar = bar_blank.translate((stock / 2, throw / 2, 0.0))
boss_0_stock_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(10.5, stock, cq.Vector(0, 0, -(stock) / 2))]
)
boss_0_stock = boss_0_stock_blank.translate((0, 0, (stock) * (0.5)))
boss_0_axis = boss_0_stock.rotate((0, 0, 0), (0, 1, 0), 90)
boss_0 = boss_0_axis.translate((0, 0, 0))
bar_0 = bar.union(boss_0)
boss_1_stock_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(10.5, stock, cq.Vector(0, 0, -(stock) / 2))]
)
boss_1_stock = boss_1_stock_blank.translate((0, 0, (stock) * (0.5)))
boss_1_axis = boss_1_stock.rotate((0, 0, 0), (0, 1, 0), 90)
boss_1 = boss_1_axis.translate((0, throw, 0))
bar_1 = bar_0.union(boss_1)
bore_stock_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(4.03, stock + 2, cq.Vector(0, 0, -(stock + 2) / 2))]
)
bore_stock = bore_stock_blank.translate((0, 0, (stock + 2) * (0.5)))
bore_axis = bore_stock.rotate((0, 0, 0), (0, 1, 0), 90)
bore = bore_axis.translate((-1, 0, 0))
socket = bar_1.cut(bore)
grip_stock_blank = cq.Workplane("XY").newObject(
    [cq.Solid.makeCylinder(12.4, reach, cq.Vector(0, 0, -(reach) / 2))]
)
grip_stock = grip_stock_blank.translate((0, 0, (reach) * (0.5)))
grip_axis = grip_stock.rotate((0, 0, 0), (0, 1, 0), 90)
grip = grip_axis.translate((stock - 1, throw, 0))
handle = socket.union(grip)
result = handle
