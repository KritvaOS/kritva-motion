"""The PR gate treats the test gates, the conformance manifest and the golden traces as protected paths.

A change to the scripts that decide whether the unit, integration and regression gates pass, to the
conformance manifest those gates check, or to the golden traces the regression gate compares, can turn a
failing gate into a passing one. The PR gate (rule R04) must therefore report such a change for human
review, as it already does for `.github/`, `scripts/pipeline/` and `scripts/security/`. The test runs the
gate's own rule function on one changed file at a time with `.github/kritva-gate.json`. Software evidence only.
"""
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GATE_CONFIG = ROOT / ".github" / "kritva-gate.json"

# One file per kind; each must exist so the test cannot pass on a path that is no longer there.
MUST_BE_PROTECTED = [
    "scripts/test_gate.py",
    "scripts/integration_gate.py",
    "scripts/regression_gate.py",
    "scripts/regression_update.py",
    "tests/manifest/conformance_manifest.json",
    "tests/regression/golden/move_and_cancel.json",
]
NOT_PROTECTED = "src/kritva_motion/__init__.py"


def load_pr_gate():
    spec = importlib.util.spec_from_file_location("motion_pr_gate", ROOT / "scripts" / "pipeline" / "pr_gate.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def r04(gate_module, gate, path):
    results = gate_module.static_rules(gate, [], [{"path": path, "status": "modified"}], lambda *a: None)
    return [r for r in results if r["rule"] == "R04"][0]


class TestProtectedPaths(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.gate_module = load_pr_gate()
        cls.gate = json.loads(GATE_CONFIG.read_text(encoding="utf-8"))

    def test_the_listed_files_exist(self):
        self.assertEqual([p for p in MUST_BE_PROTECTED + [NOT_PROTECTED] if not (ROOT / p).is_file()], [])

    def test_a_change_to_a_gate_script_manifest_or_golden_trace_needs_review(self):
        unprotected = [p for p in MUST_BE_PROTECTED if r04(self.gate_module, self.gate, p)["level"] == "PASS"]
        self.assertEqual(unprotected, [])

    def test_a_change_to_ordinary_source_is_not_flagged(self):
        self.assertEqual(r04(self.gate_module, self.gate, NOT_PROTECTED)["level"], "PASS")


if __name__ == "__main__":
    unittest.main()
