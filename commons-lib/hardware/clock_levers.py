# SPDX-License-Identifier: CERN-OHL-W-2.0
# SPDX-FileCopyrightText: 2026 madfam-org
# requires: clock_wheels
"""commons-lib/hardware/clock_levers.py — a detached lever's fork, and the roller it drives.

The fork end of an escapement lever and the double roller on the balance staff. Between beats
the balance swings free of the lever: the pin comes back, enters the slot, unlocks the wheel,
takes the push and leaves. A guard finger under the fork and a small safety roller keep the
lever from crossing over while the pin is away.

Both parts read one parameter dict:
  length        arbor to the pin at the moment it enters the slot
  swing         whole angle the lever turns, degrees
  lift          whole angle the balance turns while the pin is in the slot, degrees
  pin           diameter of the impulse pin
  play          clearance of everything that must pass
  thickness     of the lever
  width         of the fork, across the horns
  guard         thickness of the guard finger, under the lever

Lever frame: the origin on the lever's arbor on the lower face, the fork toward +y.
Roller frame: the origin on the staff at the level of the lever's lower face, the pin toward -y.
"""

import math


def fork_sizes(p):
    """The numbers the fork and the roller must agree on."""
    half, turn_ = math.radians(p["swing"] / 2.0), math.radians(p["lift"] / 2.0)
    reach = p["length"] * math.sin(half) / math.sin(turn_)      # staff to impulse pin
    centre = p["length"] * math.cos(half) + reach * math.cos(turn_)
    flat_ = 0.15 * p["pin"]                                     # the pin is flat on its outer side
    aside = centre * math.sin(half)
    safety = aside + 0.12 * reach + p["play"]                   # safety roller, radius
    finger = centre * math.cos(half) - math.sqrt((safety + p["play"]) ** 2 - aside ** 2)
    return {"half": half, "reach": reach, "centre": centre, "flat": flat_, "safety": safety, "finger": finger}


def lever_fork(p, foot):
    """The lever from `foot` (its y, inside the pallet frame) to the horns, with its guard finger."""
    s = fork_sizes(p)
    thick, slot = p["thickness"], p["pin"] + 2.0 * p["play"]
    top = p["length"] + 0.45 * s["reach"]
    low = s["centre"] - s["reach"] - p["pin"] / 2.0 - 2.0 * p["play"]   # bottom of the slot
    neck = min(0.6 * p["width"], slot + 2.0)
    base = low - 0.8 * p["width"]
    half_width = p["width"] / 2.0
    horn = s["reach"] + s["flat"] + p["play"]
    head = None
    for side in (-1.0, 1.0):
        # Each horn is an arc about the staff as it stands when the pin passes on that side.
        half_head = flat([(0, base), (side * half_width, low - 0.2 * p["width"]), (side * half_width, top), (0, top)], thick)
        half_head = half_head.cut(disc(2.0 * horn, thick + 2.0, -1.0,
                                       -side * s["centre"] * math.sin(s["half"]), s["centre"] * math.cos(s["half"])))
        head = half_head if head is None else head.union(half_head)
    bar_ = flat([(-neck / 2.0, foot), (neck / 2.0, foot), (neck / 2.0, base + 0.35 * p["width"]), (-neck / 2.0, base + 0.35 * p["width"])], thick)
    head = head.union(bar_).cut(flat([(-slot / 2.0, low), (slot / 2.0, low), (slot / 2.0, top + 1), (-slot / 2.0, top + 1)], thick + 2.0, -1.0))
    # The finger hangs under the lever, joined to it by a pad half its thickness inside.
    stem, tip = max(0.9, 0.3 * p["pin"]), 0.3
    finger = flat([(-stem, base), (stem, base), (stem, s["finger"] - 2.0 * stem), (tip, s["finger"]), (-tip, s["finger"]),
                   (-stem, s["finger"] - 2.0 * stem)], p["guard"], -p["guard"])
    pad = flat([(-stem, base), (stem, base), (stem, low - 0.4), (-stem, low - 0.4)], p["guard"] / 2.0 + 0.5 * thick, -p["guard"] / 2.0)
    return head.union(finger.union(pad))


def double_roller(p, bore, table):
    """The roller table with its pin, and the safety roller with its crescent, in one piece."""
    s = fork_sizes(p)
    thick, gap = p["thickness"], p["play"]
    low, high = -p["guard"] - gap, thick + gap
    column = s["centre"] * math.cos(s["half"]) - (p["length"] + 0.45 * s["reach"]) - 2.0 * gap
    column = max(min(column, 0.8 * s["safety"]), bore / 2.0 + 0.8)
    crescent = s["safety"] - (s["centre"] - s["finger"]) + 3.0 * gap
    guard = disc(2.0 * s["safety"], p["guard"], low).cut(
        disc(2.0 * crescent, p["guard"] + 2.0, low - 1.0, 0.0, -s["safety"]))
    pin = disc(p["pin"], high + table / 2.0 - gap, gap, 0.0, -s["reach"])
    edge = -s["reach"] - s["flat"]
    pin = pin.cut(flat([(-p["pin"], edge), (-p["pin"], edge - p["pin"]), (p["pin"], edge - p["pin"]), (p["pin"], edge)], high + table, 0.0))
    body = disc(2.0 * column, high + table - low, low).union(guard)
    body = body.union(disc(2.0 * (s["reach"] + 0.5 * p["pin"] + 1.5), table, high)).union(pin)
    return drill(body, bore)
