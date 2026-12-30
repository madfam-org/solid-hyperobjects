"""Keyboard bed · Bastidor del teclado · CERN-OHL-W-2.0

The top of the bed is z = 0. The balance rail is centred at y = 0. The rear join is the vertical end of the bed.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


clear_width = float(PARAM(lambda: clear_width, 1227))
front = float(PARAM(lambda: front, 164))
rear = float(PARAM(lambda: rear, 98))
stock = float(PARAM(lambda: stock, 24))
lift = float(PARAM(lambda: lift, 12))
rail_width = float(PARAM(lambda: rail_width, 11))
cheek = float(PARAM(lambda: cheek, 38))
rise = float(PARAM(lambda: rise, 55))
lip = float(PARAM(lambda: lip, 19))

outside = clear_width + 2 * cheek
center = (rear - front) / 2
base_blank = (
    cq.Workplane("XY")
    .rect(outside, front + rear)
    .extrude(stock)
    .translate((0, 0, -(stock) / 2))
)
base = base_blank.translate((0, center, (-stock) + ((stock) * (0.5))))
beam_blank = (
    cq.Workplane("XY")
    .rect(clear_width + cheek, rail_width)
    .extrude(lift + 1)
    .translate((0, 0, -(lift + 1) / 2))
)
beam = beam_blank.translate((0, 0, (-1) + ((lift + 1) * (0.5))))
bed_rail = base.union(beam)
bass_cheek_blank = (
    cq.Workplane("XY")
    .rect(cheek, front + rear)
    .extrude(rise + 1)
    .translate((0, 0, -(rise + 1) / 2))
)
bass_cheek = bass_cheek_blank.translate(
    (-1 * (clear_width + cheek) / 2, center, (-1) + ((rise + 1) * (0.5)))
)
with_bass = bed_rail.union(bass_cheek)
treble_cheek_blank = (
    cq.Workplane("XY")
    .rect(cheek, front + rear)
    .extrude(rise + 1)
    .translate((0, 0, -(rise + 1) / 2))
)
treble_cheek = treble_cheek_blank.translate(
    (1 * (clear_width + cheek) / 2, center, (-1) + ((rise + 1) * (0.5)))
)
with_treble = with_bass.union(treble_cheek)
fallboard_blank = (
    cq.Workplane("XY")
    .rect(clear_width + cheek, lip)
    .extrude(rise + 1)
    .translate((0, 0, -(rise + 1) / 2))
)
fallboard = fallboard_blank.translate((0, rear - lip / 2, (-1) + ((rise + 1) * (0.5))))
case = with_treble.union(fallboard)
result = case
