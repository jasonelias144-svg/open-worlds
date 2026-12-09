import ast
import importlib.util
import tempfile
import unittest
from pathlib import Path

import composition_writing as studio


RAIN = ["# Convert a reading to a count of buckets.\ndef rain(reading):\n    return max(0, min(30, reading))",
        "def rain_total(a, b, c):\n    a = rain(a)\n    return a + rain(b) + rain(c)"]
PITCH = ["def direction(a, b):\n    return (b > a) - (b < a)\n\ndef turning(a, b, c):\n    first = direction(a, b)\n    second = direction(b, c)\n    return 1 if first * second < 0 else 0"]
ROOM = ["def available(capacity, occupied):\n    return max(0, capacity - occupied)",
        "def admit(capacity, occupied, requested):\n    return min(available(capacity, occupied), requested)"]

GUIDE = [
    "## Observe\nWait under the carved arch until the last bell fades. Listen for the smaller sound that starts behind it and follow its return across the courtyard.",
    "## Try\nTap the rail beside the fountain twice and rest. Let a partner choose the space between the next two taps while you count the echoes aloud.",
    "## Check\nWalk to the far wall and repeat the same pattern. Describe which tap reaches your ear last and whether your partner heard the same two sounds.",
]
VERSE = [
    "One copper bell hung above the courtyard.\nQuiet shoes crossed the little painted bridge.\nA sparrow tested the archway.\nThe dark water kept its answer.",
    "Listen beside the courtyard after rain.\nThe bridge has learned a lower note.\nA gardener waits with her wrists still.\nOur last echo goes on alone.",
]


class CompositionWritingTests(unittest.TestCase):
    def test_catalog_and_starters(self):
        self.assertEqual(len(studio.challenges("text")), 3)
        for ex in studio.challenges("code"):
            self.assertEqual(ex["extension"], "py")
            self.assertGreater(len(ex["examples"]), 3)
            draft = studio.export_draft("code", ex["id"], [ex["starter"]])["solution.py"]
            self.assertTrue(ast.parse(draft))
            with self.assertRaises(ValueError):
                studio.compose("code", ex["id"], [ex["starter"]])

    def test_three_documents_complete_and_reopen(self):
        viewpoints = [p.replace(h, v) for p, h, v in zip(GUIDE, ("## Observe", "## Try", "## Check"),
                                                        ("Voice I", "Voice II", "Afterword"))]
        for exercise, parts, filename in (("field-guide", GUIDE, "document.md"),
                                          ("verse-cycle", VERSE, "document.txt"),
                                          ("two-perspectives", viewpoints, "document.txt")):
            with self.subTest(exercise), tempfile.TemporaryDirectory() as temp:
                with self.assertRaises(ValueError):
                    studio.compose("text", exercise, parts[:1], "Bridge")
                draft = studio.export_draft("text", exercise, parts[:1], "Bridge")
                self.assertIn(parts[0], draft[filename].decode())
                result = studio.compose("text", exercise, parts, "Bridge")
                path = Path(temp) / filename
                path.write_bytes(result[filename])
                saved = path.read_text(encoding="utf-8")
                for part in parts:
                    self.assertIn(part, saved)
                self.assertTrue(saved.startswith("# Bridge\n" if filename.endswith(".md") else "Bridge\n"))
        with self.assertRaisesRegex(ValueError, "Carry one image"):
            studio.compose("text", "verse-cycle", [VERSE[0], "Quietly lift bright leaves away.\nPeace settles over dappled ground.\nWillows lean toward our listening friend.\nFireflies offer twenty silent lanterns."])

    def test_export_matches_external_python(self):
        catalog = {ex["id"]: ex for ex in studio.challenges("code")}
        for identifier, parts in (("rain-gauge", RAIN), ("pitch-step", PITCH), ("room-budget", ROOM)):
            with self.subTest(identifier), tempfile.TemporaryDirectory() as temp:
                program = studio.compose("code", identifier, parts)["solution.py"]
                path = Path(temp) / "garden.py"
                path.write_bytes(program)
                # Only these authored test fixtures are imported. Production
                # never imports submitted modules or invokes a shell.
                spec = importlib.util.spec_from_file_location("garden", path)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                for example in catalog[identifier]["examples"]:
                    args = example["args"]
                    name = example["function"]
                    self.assertEqual(studio.sandbox_run(parts, name, args), example["expected"])
                    self.assertEqual(getattr(module, name)(*args), example["expected"])
                    self.assertIn("def " + name, path.read_text(encoding="utf-8"))

    def test_collaborator_edits_existing_function_and_keeps_others(self):
        poor_edit = "def rain(reading):\n    return max(0, reading)"
        with self.assertRaisesRegex(ValueError, "expects"):
            studio.compose("code", "rain-gauge", RAIN + [poor_edit])
        text = studio.export_draft("code", "rain-gauge", RAIN + [poor_edit])["solution.py"].decode()
        self.assertTrue(text.startswith("# coding: utf-8"))
        self.assertIn("def rain_total", text)
        self.assertEqual(text.count("def rain("), 1)
        self.assertEqual(studio.sandbox_run(RAIN + [poor_edit], "rain_total", [2, 7, 50]), 59)
        self.assertIn(b"# Convert a reading", studio.compose("code", "rain-gauge", RAIN)["solution.py"])

    def test_limits_and_errors_even_on_unused_lines(self):
        for source in ["import statistics\n", "def tune(x):\n    return x.real",
                       "def tune(x):\n    return x ** 2", "def tune(x):\n    return missing",
                       "def tune(x):\n    return len(x) if False else x",
                       "def tune(a, a):\n    return a", "def tune(a):\n    return 1000001"]:
            with self.subTest(source), self.assertRaises(ValueError):
                studio.validate_contribution("code", "rain-gauge", source)
        for expression, error in [("again(x)", "Recursive"), ("1000000 * x", "1000000"),
                                  ("x // (x - x)", "Division by zero"), ("future(x)", "Define future")]:
            with self.subTest(expression), self.assertRaisesRegex(ValueError, error):
                studio.sandbox_run(["def again(x):\n    return " + expression], "again", [3])
        doubling = [f"def f{i}(x):\n    return f{i+1}(x) - f{i+1}(x)" for i in range(12)]
        with self.assertRaisesRegex(ValueError, "1200-step"):
            studio.sandbox_run(doubling + ["def f12(x):\n    return x"], "f0", [0])
        with self.assertRaises(ValueError):
            studio.validate_contribution("text", "field-guide", "Too brief.")
        with self.assertRaises(ValueError):
            studio.compose("text", "field-guide", GUIDE, "one\ntwo")


if __name__ == "__main__":
    unittest.main()
