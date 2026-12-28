"""Flat leaves, recessed connector strips, pulls and tiny letterpress cards.

Single-body CadQuery cartridge. The long flex axis runs along Y. Place the
uninterrupted face on the bed in every mode. All dimensions in millimetres.
"""
import cadquery as cq


def PARAM(get, default):
    try:
        return get()
    except NameError:
        return default


width = float(PARAM(lambda: width, 36))
length = float(PARAM(lambda: length, 28))
thickness = float(PARAM(lambda: thickness, 1.2))
styles = ("plain", "flex", "crest", "pull", "cue_es", "cue_en")
style = float(PARAM(lambda: detail, 0))
if style not in (0, 1, 2, 3, 4, 5):
    raise ValueError("Unknown panel detail")
detail = styles[int(style)]
ordinal = float(PARAM(lambda: ordinal, 1))
part = str(PARAM(lambda: target_part, "leaf"))
if part != "leaf":
    raise ValueError("Unknown part or detail")
if not (14 <= width <= 240 and 8 <= length <= 240 and .6 <= thickness <= 1.6):
    raise ValueError("Outside the supported leaf dimensions")
if ordinal not in (1, 2, 3, 4, 5):
    raise ValueError("Index must be a whole number from one to five")
number = int(ordinal)
result = cq.Workplane("XY").box(width, length, thickness, centered=(True, True, False))
if detail == "flex":
    # Print this component separately in flexible stock. With an 18 mm width,
    # the two 6 mm bonding lands flank a 6 mm free, 0.4 mm thick web.
    result = (result.faces(">Z").workplane()
              .rect(6, length + 2).cutBlind(.4 - thickness))
elif detail == "crest":
    if width < 16 or length < 84:
        raise ValueError("A spine needs at least a 16 by 84 mm leaf")
    # The backing shows through a progression of five graduated openings.
    # A centreline datum keeps the two bonded halves visually symmetrical.
    for i in range(5):
        result = (result.faces(">Z").workplane(centerOption="ProjectedOrigin")
                  .moveTo(0, (i - 2) * 15).hole(3 + i * 1.5))
elif detail == "pull":
    if width < 26 or length < 14:
        raise ValueError("A pierced pull needs a 26 by 14 mm leaf")
    # The free end points left. The other end bonds to the opaque screen.
    holes = [(6 - width / 2, (i - (number - 1) / 2) * 2.4) for i in range(number)]
    result = (result.edges("|Z").fillet(2)
              .faces(">Z").workplane().pushPoints(holes).hole(1.8))
elif detail in ("cue_es", "cue_en"):
    if width < 16 or length < 11:
        raise ValueError("A clue needs at least a 16 by 11 mm leaf")
    # Four-letter rebus prompts from an original 3 by 5 dot alphabet.
    # Separate raised squares avoid a font dependency and point contacts.
    alphabet = {
        "A": ["010", "101", "111", "101", "101"],
        "C": ["111", "100", "100", "100", "111"],
        "D": ["110", "101", "101", "101", "110"],
        "E": ["111", "100", "110", "100", "111"],
        "F": ["111", "100", "110", "100", "100"],
        "H": ["101", "101", "111", "101", "101"],
        "I": ["111", "010", "010", "010", "111"],
        "L": ["100", "100", "100", "100", "111"],
        "M": ["101", "111", "111", "101", "101"],
        "N": ["101", "111", "111", "111", "101"],
        "O": ["111", "101", "101", "101", "111"],
        "R": ["110", "101", "110", "101", "101"],
        "S": ["111", "100", "111", "001", "111"],
        "T": ["111", "010", "010", "010", "010"],
        "Y": ["101", "101", "010", "010", "010"],
    }
    words = (["COLA", "FLOR", "RAYA", "SALA", "HILO"] if detail == "cue_es"
             else ["TAIL", "ROSE", "LINE", "ROOM", "CORD"])
    dots = []
    for index, glyph in enumerate(words[number - 1]):
        for row, line in enumerate(alphabet[glyph]):
            for col, bit in enumerate(line):
                if bit == "1":
                    dots.append(((4 * index + col - 7) * .94, 1.1 + (2 - row) * .94))
    dots.extend([((i - (number - 1) / 2) * 1.9, -3.1) for i in range(number)])
    result = (result.edges("|Z").fillet(1.2)
              .faces(">Z").workplane().pushPoints(dots).rect(.72, .72).extrude(.4))
