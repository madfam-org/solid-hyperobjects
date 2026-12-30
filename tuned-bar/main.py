"""Undercut tone bar · Lámina con rebaje · CERN-OHL-W-2.0

Twenty-four straight facets describe a symmetric relief. Shoulder redistributes removal at intermediate positions without changing the central thickness. The top lies in a single plane. The flat ends accept two soft supports.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


length = float(PARAM(lambda: length, 315))
width = float(PARAM(lambda: width, 46))
thickness = float(PARAM(lambda: thickness, 18))
cut_depth = float(PARAM(lambda: cut_depth, 0.588))
cut_span = float(PARAM(lambda: cut_span, 0.26))
shoulder = float(PARAM(lambda: shoulder, 0))

arch = (
    cq.Workplane("YZ")
    .polyline(
        (
            (-length / 2, 0),
            (length * cut_span * -12 / 12, 0),
            (
                length * cut_span * -11 / 12,
                thickness * cut_depth * 397 / 1728 * (1 + shoulder * 1331 / 1728),
            ),
            (
                length * cut_span * -10 / 12,
                thickness * cut_depth * 728 / 1728 * (1 + shoulder * 1000 / 1728),
            ),
            (
                length * cut_span * -9 / 12,
                thickness * cut_depth * 999 / 1728 * (1 + shoulder * 729 / 1728),
            ),
            (
                length * cut_span * -8 / 12,
                thickness * cut_depth * 1216 / 1728 * (1 + shoulder * 512 / 1728),
            ),
            (
                length * cut_span * -7 / 12,
                thickness * cut_depth * 1385 / 1728 * (1 + shoulder * 343 / 1728),
            ),
            (
                length * cut_span * -6 / 12,
                thickness * cut_depth * 1512 / 1728 * (1 + shoulder * 216 / 1728),
            ),
            (
                length * cut_span * -5 / 12,
                thickness * cut_depth * 1603 / 1728 * (1 + shoulder * 125 / 1728),
            ),
            (
                length * cut_span * -4 / 12,
                thickness * cut_depth * 1664 / 1728 * (1 + shoulder * 64 / 1728),
            ),
            (
                length * cut_span * -3 / 12,
                thickness * cut_depth * 1701 / 1728 * (1 + shoulder * 27 / 1728),
            ),
            (
                length * cut_span * -2 / 12,
                thickness * cut_depth * 1720 / 1728 * (1 + shoulder * 8 / 1728),
            ),
            (
                length * cut_span * -1 / 12,
                thickness * cut_depth * 1727 / 1728 * (1 + shoulder * 1 / 1728),
            ),
            (
                length * cut_span * 0 / 12,
                thickness * cut_depth * 1728 / 1728 * (1 + shoulder * 0 / 1728),
            ),
            (
                length * cut_span * 1 / 12,
                thickness * cut_depth * 1727 / 1728 * (1 + shoulder * 1 / 1728),
            ),
            (
                length * cut_span * 2 / 12,
                thickness * cut_depth * 1720 / 1728 * (1 + shoulder * 8 / 1728),
            ),
            (
                length * cut_span * 3 / 12,
                thickness * cut_depth * 1701 / 1728 * (1 + shoulder * 27 / 1728),
            ),
            (
                length * cut_span * 4 / 12,
                thickness * cut_depth * 1664 / 1728 * (1 + shoulder * 64 / 1728),
            ),
            (
                length * cut_span * 5 / 12,
                thickness * cut_depth * 1603 / 1728 * (1 + shoulder * 125 / 1728),
            ),
            (
                length * cut_span * 6 / 12,
                thickness * cut_depth * 1512 / 1728 * (1 + shoulder * 216 / 1728),
            ),
            (
                length * cut_span * 7 / 12,
                thickness * cut_depth * 1385 / 1728 * (1 + shoulder * 343 / 1728),
            ),
            (
                length * cut_span * 8 / 12,
                thickness * cut_depth * 1216 / 1728 * (1 + shoulder * 512 / 1728),
            ),
            (
                length * cut_span * 9 / 12,
                thickness * cut_depth * 999 / 1728 * (1 + shoulder * 729 / 1728),
            ),
            (
                length * cut_span * 10 / 12,
                thickness * cut_depth * 728 / 1728 * (1 + shoulder * 1000 / 1728),
            ),
            (
                length * cut_span * 11 / 12,
                thickness * cut_depth * 397 / 1728 * (1 + shoulder * 1331 / 1728),
            ),
            (length * cut_span * 12 / 12, 0),
            (length / 2, 0),
            (length / 2, thickness),
            (-length / 2, thickness),
        )
    )
    .close()
)
bar_blank = arch.extrude(width)
bar = bar_blank.translate((-width / 2, 0, 0))
result = bar
