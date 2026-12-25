"""drum-shell: the numbers in its article, and that every setting changes the part.

The article states pitches and stresses. They are worked out again here by other means: the
constant 2.405 from the series of the Bessel function, and the stresses by solving the wall
numerically instead of using the closed formula. The settings are followed through the node
graph without a CAD kernel, so that this runs in the manifests lane; with CadQuery installed
the script is also built, and its volume and box are compared.
"""
import json
import math
import pathlib
import re

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = ROOT / "drum-shell"
MANIFEST = json.loads((HERE / "project.json").read_text())
GRAPH = json.loads((HERE / "drum-shell.graph.json").read_text())
README = (HERE / "docs" / "README.md").read_text()
DEFAULTS = {p["id"]: p["default"] for p in MANIFEST["parameters"]}
PRESETS = {p["id"]: {**DEFAULTS, **p["values"]} for p in MANIFEST["presets"]}
TENSION = 3.0  # N/mm, as in the article
POISSON = 0.35
LIMIT = 5.0  # MPa, the article's assumption


def rows(columns):
    """The article's table rows with this many cells, by preset."""
    found = {}
    for line in README.splitlines():
        cells = [c.strip() for c in line.strip("|").split("|")]
        name = cells[0].strip("`")
        if name in PRESETS and len(cells) == columns:
            found[name] = cells[1:]
    assert set(found) == set(PRESETS)
    return found


# ── Pitch ────────────────────────────────────────────────────────────────────
def bessel_j0(x):
    term = total = 1.0
    for k in range(1, 40):
        term *= -(x * x / 4.0) / (k * k)
        total += term
    return total


def first_zero():
    low, high = 2.0, 3.0
    for _ in range(60):
        middle = (low + high) / 2.0
        low, high = (middle, high) if bessel_j0(middle) > 0 else (low, middle)
    return low


def crest_radius_of(v):
    return v["head_diameter"] / 2.0 - v["crest_offset"]


def pitch(v, tension, weight=0.35):
    """Hz, from the wave speed on the head and the first zero."""
    speed = math.sqrt(tension * 1000.0 / weight)
    return first_zero() * speed / (math.tau * crest_radius_of(v) / 1000.0)


def test_the_constant_is_the_first_zero():
    assert first_zero() == pytest.approx(2.405, abs=5e-4)


def test_the_pitch_table():
    names = ["C", "C♯", "D", "D♯", "E", "F", "F♯", "G", "G♯", "A", "A♯", "B"]
    for name, (radius, one, two, three, note) in rows(6).items():
        v = PRESETS[name]
        assert float(radius) == pytest.approx(crest_radius_of(v), abs=0.5)
        for cell, tension in ((one, 1.0), (two, 2.0), (three, 3.0)):
            assert float(cell) == pytest.approx(pitch(v, tension), abs=0.51)
        letter, octave, cents = re.fullmatch(r"([A-G]♯?)(\d) ([+-]\d+)", note).groups()
        midi = names.index(letter) + 12 * (int(octave) + 1) + int(cents) / 100.0
        assert 440.0 * 2.0 ** ((midi - 69) / 12.0) == pytest.approx(pitch(v, 3.0), rel=5e-4)


def test_the_estimate_for_air_and_the_effect_of_one_millimetre():
    lower, cents = [], []
    for v in PRESETS.values():
        a = crest_radius_of(v)
        air = 2.0 * 8.0 * 1.204 * (a / 1000.0) / (3.0 * math.pi)
        lower.append(100.0 * (1.0 - math.sqrt(0.35 / (0.35 + air))))
        cents.append(1200.0 * math.log2((a + 1.0) / a))
    low, high = map(int, re.search(r"gives (\d+) to (\d+) % lower", README).groups())
    assert (round(min(lower)), round(max(lower))) == (low, high)
    low, high = map(int, re.search(r"by (\d+) to (\d+) cents", README).groups())
    assert (round(min(cents)), round(max(cents))) == (low, high)


# ── Load ─────────────────────────────────────────────────────────────────────
def solve(matrix, load):
    """Gaussian elimination for a banded, positive definite matrix."""
    n = len(load)
    for i in range(n):
        for j in range(i + 1, min(i + 4, n)):
            factor = matrix[j][i] / matrix[i][i]
            for k in range(i, min(i + 4, n)):
                matrix[j][k] -= factor * matrix[i][k]
            load[j] -= factor * load[i]
    x = [0.0] * n
    for i in reversed(range(n)):
        known = sum(matrix[i][k] * x[k] for k in range(i + 1, min(i + 4, n)))
        x[i] = (load[i] - known) / matrix[i][i]
    return x


def wall_by_elements(v, height=None, pieces=160):
    """Squeeze, bending and pull (MPa) of a strip of wall held by its own hoops.

    A strip 1 mm wide bends like a beam; each hoop resists it like a spring of stiffness
    E t / R². Loaded by the inward pull of the head at its free upper end.
    """
    t = v["shell_wall"]
    middle = v["head_diameter"] / 2.0 - t / 2.0
    young = 2000.0  # cancels out of the stresses
    bend = young * t ** 3 / (12.0 * (1.0 - POISSON ** 2))
    spring = young * t / middle ** 2
    h = (height or v["shell_height"]) / pieces
    size = 2 * (pieces + 1)
    matrix = [[0.0] * size for _ in range(size)]
    beam = [[12, 6 * h, -12, 6 * h], [6 * h, 4 * h * h, -6 * h, 2 * h * h],
            [-12, -6 * h, 12, -6 * h], [6 * h, 2 * h * h, -6 * h, 4 * h * h]]
    bed = [[156, 22 * h, 54, -13 * h], [22 * h, 4 * h * h, 13 * h, -3 * h * h],
           [54, 13 * h, 156, -22 * h], [-13 * h, -3 * h * h, -22 * h, 4 * h * h]]
    for e in range(pieces):
        for i in range(4):
            for j in range(4):
                matrix[2 * e + i][2 * e + j] += (
                    bend / h ** 3 * beam[i][j] + spring * h / 420.0 * bed[i][j])
    moved = solve(matrix, [TENSION] + [0.0] * (size - 1))
    hoop = [young * moved[2 * i] / middle for i in range(pieces + 1)]
    moments = []
    for e in range(pieces):
        w0, s0, w1, s1 = moved[2 * e:2 * e + 4]
        moments.append(bend * (s1 - s0) / h)  # at the middle of the piece
    return max(hoop), 6.0 * max(map(abs, moments)) / t ** 2, -min(hoop)


def test_the_load_table_against_a_numerical_wall():
    for name, cells in rows(7).items():
        v = PRESETS[name]
        pull, squeeze, bending, glue, joint, slenderness = map(float, cells)
        a, t = crest_radius_of(v), v["shell_wall"]
        middle = v["head_diameter"] / 2.0 - t / 2.0
        assert pull == pytest.approx(math.tau * a * TENSION, abs=0.51)
        # A wall long enough for the formula: six times its natural length.
        natural = math.sqrt(middle * t) / (3.0 * (1.0 - POISSON ** 2)) ** 0.25
        found = wall_by_elements(v, height=6.0 * natural)
        assert (squeeze, bending) == pytest.approx(found[:2], rel=0.02), name
        assert glue == pytest.approx(found[2], rel=0.05, abs=0.006), name
        left = t - v["tongue_width"] - 2.0 * v["joint_clearance"]
        assert joint == pytest.approx(TENSION * a / middle / left, abs=0.006)
        assert slenderness == pytest.approx(v["shell_height"] / natural, abs=0.06)


def test_every_preset_stays_under_the_stated_limit_at_its_real_height():
    for name, v in PRESETS.items():
        squeeze, bending, glue = wall_by_elements(v)
        assert max(squeeze, bending, glue) < LIMIT, name
        if name == "banjo-rim":
            stated = re.search(r"its squeeze is ([\d.]+) MPa and the pull across stave glue ([\d.]+)",
                               README).groups()
            assert (squeeze, glue) == pytest.approx(tuple(map(float, stated)), abs=0.05)


def test_the_wall_warning_is_the_same_limit():
    rule = next(c["expression"] for c in MANIFEST["constraints"] if c["severity"] == "warning")
    factor = float(re.search(r">= ([\d.]+) \* head_diameter", rule).group(1))
    for head in (100.0, 250.0, 400.0):
        v = {"head_diameter": head, "shell_wall": (factor * head) ** (1.0 / 3.0)}
        assert wall_by_elements(v, height=300.0)[0] == pytest.approx(LIMIT, rel=0.05)


# ── Every setting changes the part ───────────────────────────────────────────
# Settings that need another one switched on first, and the part they are seen in.
GOBLET = {"goblet": True, "shell_height": 200.0}
CASES = {p["id"]: ("shell", {}) for p in MANIFEST["parameters"]}
CASES.update({
    "goblet": ("shell", {"shell_height": 200.0}),
    "waist_diameter": ("shell", GOBLET),
    "waist_depth": ("shell", GOBLET),
    "cross_hole_depth": ("shell", {"cross_hole_diameter": 20.0}),
    "stave_count": ("stave", {}),
    "ring_count": ("ring", {}),
    "ring_number": ("ring", {}),
    "tongue_width": ("stave", {}),
    "tongue_depth": ("stave", {}),
    "joint_clearance": ("stave", {}),
})
MOVES = {"head_diameter": 200.0, "shell_height": 180.0, "shell_wall": 12.0, "taper": 10.0,
         "belly": 12.0, "waist_diameter": 100.0, "waist_depth": 105.0, "crest_radius": 2.0,
         "crest_offset": 4.0, "edge_inner_depth": 8.0, "edge_outer_depth": 4.0,
         "floor_thickness": 8.0, "rod_count": 6, "lug_hole_diameter": 7.0,
         "lug_hole_depth": 80.0, "lug_hole_spacing": 30.0, "vent_diameter": 8.0,
         "cross_hole_diameter": 20.0, "cross_hole_depth": 80.0, "stave_count": 10,
         "ring_count": 3, "ring_number": 2, "tongue_width": 4.0, "tongue_depth": 5.0,
         "joint_clearance": 0.3}


def moved(setting):
    part, base = CASES[setting]
    before = {**DEFAULTS, **base}
    after = {**before, setting: MOVES.get(setting, not before[setting])}
    return part, before, after


def test_every_setting_has_a_move_inside_its_range():
    for p in MANIFEST["parameters"]:
        if p["type"] == "slider":
            assert p["min"] <= MOVES[p["id"]] <= p["max"] and MOVES[p["id"]] != p["default"]


def tree(part, values):
    """What the graph would build: the chosen nodes with every number worked out."""
    expression = pytest.importorskip("hyperobject_graph.expression")
    names = dict(values)

    def work_out(source):
        return expression.evaluate(expression.parse_expression(source), names)

    def number(x):
        if isinstance(x, dict):
            return work_out(x["expr"])
        return [number(i) for i in x] if isinstance(x, list) else x

    for entry in GRAPH["derived"]:
        names[entry["id"]] = work_out(entry["expr"])
    nodes = {n["id"]: n for n in GRAPH["nodes"]}
    built = {}

    def visit(node_id):
        if node_id not in built:
            node = nodes[node_id]
            params = {k: number(x) for k, x in node.get("params", {}).items()}
            inputs = node.get("inputs", {})
            if node["type"] == "select":
                built[node_id] = visit(inputs["if_true" if params["when"] else "if_false"])
            else:
                built[node_id] = (node["type"], sorted(params.items()),
                                  [visit(i) for _, i in sorted(inputs.items())])
        return built[node_id]

    return visit(GRAPH["outputs"][part])


@pytest.mark.parametrize("setting", list(DEFAULTS))
def test_every_setting_reaches_the_graph(setting):
    part, before, after = moved(setting)
    assert tree(part, before) != tree(part, after)


def build(part, values):
    cq = pytest.importorskip("cadquery")
    scope = {"cq": cq, "math": math, "target_part": part, **values}
    exec(compile((HERE / "main.py").read_text(), "main.py", "exec"), scope)
    solid = scope["result"]
    assert solid.val().isValid() and len(solid.solids().vals()) == 1
    return solid


@pytest.mark.parametrize("setting", list(DEFAULTS))
def test_every_setting_changes_the_solid(setting):
    def measure(part, values):
        solid = build(part, values).val()
        box = solid.BoundingBox()
        return solid.Volume(), box.xlen, box.ylen, box.zlen

    part, before, after = moved(setting)
    one, two = measure(part, before), measure(part, after)
    assert max(abs(a - b) for a, b in zip(one, two)) > 0.01


@pytest.mark.parametrize("name", ["conga-staves", "djembe-rings"])
def test_neighbours_fit_without_overlap(name):
    """The tongue of one piece lies in the groove of the next and touches nothing."""
    v = PRESETS[name]
    if name == "conga-staves":
        one = build("stave", v)
        two = one.rotate((0, 0, 0), (0, 0, 1), 360.0 / v["stave_count"])
    else:
        one, two = build("ring", {**v, "ring_number": 2}), build("ring", {**v, "ring_number": 3})
    boxes = [s.val().BoundingBox() for s in (one, two)]
    shared = [min(getattr(b, axis + "max") for b in boxes)
              - max(getattr(b, axis + "min") for b in boxes) for axis in "xyz"]
    assert min(shared) > v["tongue_depth"] * 0.8  # they do reach into each other
    assert sum(s.Volume() for s in one.intersect(two).solids().vals()) < 0.01
