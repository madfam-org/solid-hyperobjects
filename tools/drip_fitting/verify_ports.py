"""Check actual passages in the drip-fitting cartridge with the pinned geometry extras."""

import json
import tempfile
import unittest
from pathlib import Path

import trimesh
from y4d_spec.geometry import _exec_cartridge, _export_stl

ROOT = Path(__file__).resolve().parents[2] / "drip-fitting"
MANIFEST = json.loads((ROOT / "project.json").read_text(encoding="utf-8"))
DEFAULTS = {p["id"]: p["default"] for p in MANIFEST["parameters"]}
PORTS = {
    "straight": {"-Z", "+Z"},
    "tee": {"-Z", "+Z", "+X"},
    "elbow": {"+Z", "+X"},
    "end_cap": {"+Z"},
}


def build(parameters):
    return _exec_cartridge(str(ROOT / "main.py"), parameters)


class DripFitting(unittest.TestCase):
    def check_shape(self, parameters, expected):
        result = build(parameters)
        solids = result.val().Solids()
        self.assertEqual(len(solids), 1)
        body = solids[0]
        self.assertTrue(body.isValid())
        self.assertGreater(body.Volume(), 0)

        with tempfile.TemporaryDirectory() as tmp:
            filename = str(Path(tmp) / "part.stl")
            _export_stl(result, filename)
            mesh = trimesh.load_mesh(filename)
        self.assertTrue(mesh.is_volume)
        self.assertEqual(mesh.body_count, 1)
        # The first port opens a blind cavity. Each further port adds one handle.
        self.assertEqual(mesh.euler_number, 4 - 2 * len(PORTS[expected]))

        # Probe through the designed axes rather than trusting a closed mesh.
        # All samples here are away from the planes of the exterior faces.
        bounds = body.BoundingBox()
        self.assertFalse(body.isInside((0, 0, bounds.zmax - 0.05)))
        if expected == "end_cap":
            floor = max(1.6, parameters.get("wall", DEFAULTS["wall"]) + 0.6)
            self.assertTrue(body.isInside((0, 0, floor - 0.05)))
            self.assertFalse(body.isInside((0, 0, floor + 0.05)))
            return

        self.assertEqual(
            body.isInside((0, 0, bounds.zmin + 0.05)),
            "-Z" not in PORTS[expected],
        )
        mid = 0 if expected == "elbow" else (bounds.zmax + bounds.zmin) / 2
        # The elbow's origin is on the edge where both flat bore starts
        # meet. Probe inside both legs and inside their shared volume.
        if expected == "elbow":
            for point in ((0, 0, 0.1), (0.1, 0, 0), (0.1, 0, 0.1)):
                self.assertFalse(body.isInside(point), point)
        else:
            self.assertFalse(body.isInside((0, 0, mid)))
        self.assertTrue(body.isInside((bounds.xmin + 0.05, 0, mid)))
        self.assertEqual(
            body.isInside((bounds.xmax - 0.05, 0, mid)),
            "+X" not in PORTS[expected],
        )

    def test_default_mode_and_selectors(self):
        self.assertEqual(DEFAULTS["fitting"], "elbow")
        for mode, selector, shape in (
            ("straight", "end_cap", "straight"),
            ("tee", "elbow", "tee"),
            ("elbow_cap", "elbow", "elbow"),
            ("elbow_cap", "end_cap", "end_cap"),
        ):
            with self.subTest(mode=mode, selector=selector):
                self.check_shape(
                    dict(DEFAULTS, target_part=mode, fitting=selector), shape
                )

    def test_script_callers(self):
        for inputs, shape in (
            ({}, "straight"),
            ({"fitting": "end_cap"}, "end_cap"),
            ({"target_part": "elbow_cap"}, "elbow"),
        ):
            with self.subTest(inputs=inputs):
                self.check_shape(inputs, shape)

    def test_presets(self):
        expected = {
            "quarter_inch_coupler": "straight",
            "quarter_inch_tee": "tee",
            "half_inch_elbow": "elbow",
        }
        self.assertCountEqual([p["id"] for p in MANIFEST["presets"]], expected.keys())
        for preset in MANIFEST["presets"]:
            with self.subTest(preset=preset["id"]):
                self.assertEqual(preset.get("slug"), preset["id"].replace("_", "-"))
                inputs = {**DEFAULTS, **preset["values"], "target_part": preset["mode"]}
                self.check_shape(inputs, expected[preset["id"]])

    def test_short_wide_coupler_and_cap(self):
        # The hidden roots once extended beyond the coupler's opposite
        # tips and sealed the bore. The cap must retain a blind cavity.
        knobs = {"tube_id": 24, "prong_len": 6, "grip": 1.5, "wall": 3, "barb_count": 1}
        self.check_shape(dict(knobs, target_part="straight"), "straight")
        self.check_shape(
            dict(knobs, target_part="elbow_cap", fitting="end_cap"), "end_cap"
        )

    def test_buried_tip_rejected(self):
        for mode in ("tee", "elbow_cap"):
            # The last two sets finish exactly at the hub, including a
            # decimal combination whose binary sum falls just below 6 mm.
            for tube, length, grip, wall in (
                (24, 6, 1.5, 3),
                (24, 14, 0.5, 1.4),
                (6, 6, 0.8, 1.4),
                (3, 6, 0.8, 2.9),
            ):
                with (
                    self.subTest(
                        mode=mode, tube=tube, length=length, grip=grip, wall=wall
                    ),
                    self.assertRaisesRegex(ValueError, "beyond the hub radius"),
                ):
                    build(
                        {
                            "target_part": mode,
                            "tube_id": tube,
                            "prong_len": length,
                            "grip": grip,
                            "wall": wall,
                        }
                    )


if __name__ == "__main__":
    unittest.main(verbosity=2)
