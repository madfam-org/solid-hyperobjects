"""Flared bell · Pabellón acústico · CERN-OHL-W-2.0

Radial wall, reinforced lip. The flare control blends two families of area expansion. The meridian is sampled more finely toward the mouth.
"""

import cadquery as cq


def PARAM(getter, default):
    """Use the assembly value when it exists in the CAD environment."""
    try:
        value = getter()
        return default if value is None else value
    except NameError:
        return default


bore = float(PARAM(lambda: bore, 21))
rim = float(PARAM(lambda: rim, 104))
length = float(PARAM(lambda: length, 187))
wall = float(PARAM(lambda: wall, 1.4))
lip = float(PARAM(lambda: lip, 1.35))
flare = float(PARAM(lambda: flare, 0.6))

r = bore / 2
spread = (rim - bore) / 2
meridian = (
    cq.Workplane("XZ")
    .polyline(
        (
            (r + spread * (0.00000000 + (0.00000000) * flare), length * 0.00000000),
            (r + spread * (0.01778000 + (-0.00911250) * flare), length * 0.07167675),
            (r + spread * (0.04317651 + (-0.02566282) * flare), length * 0.14167524),
            (r + spread * (0.07559173 + (-0.04872010) * flare), length * 0.20994479),
            (r + spread * (0.11441675 + (-0.07735665) * flare), length * 0.27643012),
            (r + spread * (0.15903009 + (-0.11058400) * flare), length * 0.34107068),
            (r + spread * (0.20879588 + (-0.14726313) * flare), length * 0.40379974),
            (r + spread * (0.26306160 + (-0.18600365) * flare), length * 0.46454329),
            (r + spread * (0.32115526 + (-0.22507256) * flare), length * 0.52321859),
            (r + spread * (0.38238179 + (-0.26233628) * flare), length * 0.57973241),
            (r + spread * (0.44601829 + (-0.29525919) * flare), length * 0.63397858),
            (r + spread * (0.51130774 + (-0.32097898) * flare), length * 0.68583475),
            (r + spread * (0.57745031 + (-0.33647490) * flare), length * 0.73515792),
            (r + spread * (0.64359096 + (-0.33883845) * flare), length * 0.78177793),
            (r + spread * (0.70880105 + (-0.32564973) * flare), length * 0.82548779),
            (r + spread * (0.77204947 + (-0.29545731) * flare), length * 0.86602832),
            (r + spread * (0.83215398 + (-0.24835894) * flare), length * 0.90306213),
            (r + spread * (0.88769071 + (-0.18669642) * flare), length * 0.93612479),
            (r + spread * (0.93679851 + (-0.11595313) * flare), length * 0.96451866),
            (r + spread * (0.97663027 + (-0.04632059) * flare), length * 0.98701307),
            (r + spread * (1.00000000 + (0.00000000) * flare), length * 1.00000000),
            (rim / 2 + wall + lip, length),
            (
                r + spread * (0.97663027 + (-0.04632059) * flare) + wall + lip * 0.18,
                length * 0.98701307,
            ),
            (
                r + spread * (0.93679851 + (-0.11595313) * flare) + wall,
                length * 0.96451866,
            ),
            (
                r + spread * (0.88769071 + (-0.18669642) * flare) + wall,
                length * 0.93612479,
            ),
            (
                r + spread * (0.83215398 + (-0.24835894) * flare) + wall,
                length * 0.90306213,
            ),
            (
                r + spread * (0.77204947 + (-0.29545731) * flare) + wall,
                length * 0.86602832,
            ),
            (
                r + spread * (0.70880105 + (-0.32564973) * flare) + wall,
                length * 0.82548779,
            ),
            (
                r + spread * (0.64359096 + (-0.33883845) * flare) + wall,
                length * 0.78177793,
            ),
            (
                r + spread * (0.57745031 + (-0.33647490) * flare) + wall,
                length * 0.73515792,
            ),
            (
                r + spread * (0.51130774 + (-0.32097898) * flare) + wall,
                length * 0.68583475,
            ),
            (
                r + spread * (0.44601829 + (-0.29525919) * flare) + wall,
                length * 0.63397858,
            ),
            (
                r + spread * (0.38238179 + (-0.26233628) * flare) + wall,
                length * 0.57973241,
            ),
            (
                r + spread * (0.32115526 + (-0.22507256) * flare) + wall,
                length * 0.52321859,
            ),
            (
                r + spread * (0.26306160 + (-0.18600365) * flare) + wall,
                length * 0.46454329,
            ),
            (
                r + spread * (0.20879588 + (-0.14726313) * flare) + wall,
                length * 0.40379974,
            ),
            (
                r + spread * (0.15903009 + (-0.11058400) * flare) + wall,
                length * 0.34107068,
            ),
            (
                r + spread * (0.11441675 + (-0.07735665) * flare) + wall,
                length * 0.27643012,
            ),
            (
                r + spread * (0.07559173 + (-0.04872010) * flare) + wall,
                length * 0.20994479,
            ),
            (
                r + spread * (0.04317651 + (-0.02566282) * flare) + wall,
                length * 0.14167524,
            ),
            (
                r + spread * (0.01778000 + (-0.00911250) * flare) + wall,
                length * 0.07167675,
            ),
            (
                r + spread * (0.00000000 + (0.00000000) * flare) + wall,
                length * 0.00000000,
            ),
        )
    )
    .close()
)
bell = meridian.revolve(360, (0, 0), (0, 1))
result = bell
