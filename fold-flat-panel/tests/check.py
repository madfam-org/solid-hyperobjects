"""Check flatness, graphic details and the flexible profile on native solids."""
from pathlib import Path
import math
import runpy

SOURCE = str(Path(__file__).resolve().parents[1] / "main.py")


def leaf(*args, **extra):
    params = dict(zip(("detail", "width", "length", "thickness", "ordinal"), args))
    params["detail"] = str(("plain", "flex", "crest", "pull", "cue_es", "cue_en").index(params["detail"]))
    drawing = runpy.run_path(SOURCE, init_globals={**params, **extra})
    shape = drawing["result"].val()
    bounds = shape.BoundingBox()
    assert len(shape.Solids()) == 1 and shape.isValid() and shape.Volume() > 0
    z = drawing["thickness"] + (.4 if drawing["detail"].startswith("cue") else 0)
    for actual, expected in [(bounds.xlen, drawing["width"]), (bounds.ylen, drawing["length"]),
                             (bounds.zmin, 0), (bounds.zmax, z)]:
        assert abs(actual - expected) < 1e-5, (actual, expected)
    return shape


if __name__ == "__main__":
    assert math.isclose(leaf("plain", 239, 138, .8).Volume(), 239*138*.8)
    for length in (22, 146):
        assert math.isclose(leaf("flex", 18, length, .6).Volume(), (12*.6+6*.4)*length)
    crest = leaf("crest", 18, 144, .8)
    assert math.isclose(crest.Volume(), (18*144-sum(math.pi*((3+i*1.5)/2)**2 for i in range(5)))*.8)
    for n in range(1, 6):
        pull = leaf("pull", 28, 14, .6, n)
        area = 28*14 - (4-math.pi)*4 - n*math.pi*.9**2
        assert math.isclose(pull.Volume(), .6*area)
        for lang in ("es", "en"):
            assert leaf("cue_"+lang, 16, 11, .6, n).Volume() > 16*11*.6
    for args in [("pull", 14), ("flex", 18, 24, .2), ("crest", 16, 50),
                 ("plain", 241), ("cue_en", 16, 8), ("pull", 28, 14, .8, 2.5)]:
        try:
            leaf(*args)
        except ValueError:
            continue
        raise AssertionError(f"unexpectedly accepted {args}")
    print("19 flat solids, 6 rejected inputs, 2 clue languages")
