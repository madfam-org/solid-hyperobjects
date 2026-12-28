"""Two-part nesting vessel, millimetres. Original profile of revolution.

One connected solid per part. Both halves are emitted open end up for printing.
In the assembled frame, the cap's z is height minus its print z. The datum for
insertion is the flat interior floor. Only coaxial insertion is intended.
"""
import cadquery as cq


def PARAM(get, default):
    try:
        return get()
    except NameError:
        return default


diameter = float(PARAM(lambda: diameter, 56.0))
clearance = float(PARAM(lambda: clearance, 0.30))
coupon = PARAM(lambda: coupon, False)
part = str(PARAM(lambda: target_part, "base"))
if not 32 <= diameter <= 96 or not 0.15 <= clearance <= 0.50:
    raise ValueError("Outside the supported diameter or radial clearance range")
if part not in ("base", "cap"):
    raise ValueError("Choose base or cap")
# The platform serializes checkbox values as 0 or 1. An unchecked box must
# never silently become true through a non-empty string such as "false".
if not isinstance(coupon, (bool, int)) or coupon not in (0, 1):
    raise ValueError("coupon must be a boolean or a checkbox value of 0 or 1")
coupon = bool(coupon)

R = diameter / 2
H = diameter * 1.5
wall = 1.8
seat = 0.41 * H
tongue = 4.0
male = R - wall - clearance
bore = male - 1.2

# Fractional axial station and radius. Straight land over the entire lap.
# The flats on the crown and foot are intentional build-plate contacts.
outline = [(0, .74), (.055, .865), (.12, .945), (.20, .987),
           (.30, 1), (.51, 1), (.56, .965), (.61, .89),
           (.655, .815), (.675, .80), (.70, .81), (.745, .83),
           (.785, .835), (.83, .82), (.87, .79), (.91, .725),
           (.95, .625), (1, .49)]
outside = [(r * R, h * H) for h, r in outline]


def radius(z):
    for (r0, a), (r1, b) in zip(outside, outside[1:]):
        if a <= z <= b:
            return r0 + (r1 - r0) * (z - a) / (b - a)
    raise ValueError("Station outside the vessel")


def strip(a, b, inset):
    points = [(radius(a), a)] + [(r, z) for r, z in outside if a < z < b]
    return [(r - inset, z) for r, z in points + [(radius(b), b)]]


# Distinct land, shoulder and lead-in. The inward change is ramped so the
# inner lip does not begin with a flat, unsupported overhang. Coupons keep
# the same cross sections and build directions at the joint.
if part == "base":
    start = seat - 5 if coupon else 0
    floor = start if coupon else wall
    profile = strip(start, seat - .25, 0)
    profile += [(R - .25, seat), (male, seat), (male, seat + tongue - .4),
                (male - .3, seat + tongue), (bore, seat + tongue),
                (bore, seat - .5)]
    profile += strip(floor, seat - 2.5, wall)[::-1]
    if not coupon:
        profile += [(0, wall), (0, 0)]
    print_profile = [(r, z - start) for r, z in profile]
else:
    end = seat + 4.5 if coupon else H
    roof = end if coupon else H - wall
    profile = [(R - .25, seat)] + strip(seat + .25, end, 0)
    if not coupon:
        profile += [(0, H), (0, H - wall)]
    profile += strip(seat + .4, roof, wall)[::-1] + [(R - wall + .3, seat)]
    print_profile = [(r, end - z) for r, z in profile]

# The Studio and multipart exports share a frame. Park both open ends up
# on z=0 with 4 mm of air between them, including in the coupon mode.
axis_x = (R + 2) * (-1 if part == "base" else 1)
result = (cq.Workplane("XZ").polyline(print_profile).close()
          .revolve(360, (0, 0), (0, 1))
          .translate((axis_x, 0, 0)))
