#!/usr/bin/env python3
"""Unit tests for check_action_pins.py, with must-fail inputs (KCI-X-15)."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "check_action_pins.py")
SHA = "fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09"


class CheckActionPins(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.dir)

    def run_on(self, text, name="wf.yml"):
        path = os.path.join(self.dir, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return subprocess.run([sys.executable, SCRIPT, self.dir], capture_output=True, text=True)

    def assertFails(self, text):
        r = self.run_on(text)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("wf.yml:", r.stdout)

    def assertPasses(self, text):
        r = self.run_on(text)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    # must fail
    def test_tag_fails(self):
        self.assertFails("steps:\n  - uses: actions/checkout@v5\n")

    def test_full_version_tag_fails(self):
        self.assertFails("steps:\n  - name: x\n    uses: actions/setup-python@v6.3.0\n")

    def test_branch_fails(self):
        self.assertFails("steps:\n  - uses: actions/checkout@main\n")

    def test_short_sha_fails(self):
        self.assertFails("steps:\n  - uses: actions/checkout@fbc6f39\n")

    def test_no_ref_fails(self):
        self.assertFails("steps:\n  - uses: actions/checkout\n")

    def test_sha_without_version_comment_fails(self):
        self.assertFails("steps:\n  - uses: actions/checkout@%s\n" % SHA)

    def test_quoted_tag_fails(self):
        self.assertFails("steps:\n  - uses: \"actions/checkout@v5\"\n")

    def test_reusable_workflow_tag_fails(self):
        self.assertFails("jobs:\n  call:\n    uses: org/repo/.github/workflows/x.yml@v1\n")

    def test_docker_tag_fails(self):
        self.assertFails("steps:\n  - uses: docker://alpine:3.20\n")

    def test_unreadable_value_fails(self):
        self.assertFails("steps:\n  - uses: >\n      actions/checkout@v5\n")

    def test_one_bad_line_among_good_fails(self):
        self.assertFails("steps:\n  - uses: actions/checkout@%s # v5.1.0\n  - uses: actions/setup-node@v4\n" % SHA)

    def test_missing_path_is_usage_error(self):
        r = subprocess.run([sys.executable, SCRIPT, os.path.join(self.dir, "nope")], capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)

    def test_no_yaml_files_is_usage_error(self):
        r = subprocess.run([sys.executable, SCRIPT, self.dir], capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)

    # must pass
    def test_sha_with_version_comment_passes(self):
        self.assertPasses("steps:\n  - uses: actions/checkout@%s # v5.1.0\n    with:\n      fetch-depth: 0\n" % SHA)

    def test_quoted_sha_passes(self):
        self.assertPasses("steps:\n  - uses: 'actions/checkout@%s' # v5\n" % SHA)

    def test_reusable_workflow_sha_passes(self):
        self.assertPasses("jobs:\n  call:\n    uses: org/repo/.github/workflows/x.yml@%s # v1.2.0\n" % SHA)

    def test_local_action_passes(self):
        self.assertPasses("steps:\n  - uses: ./.github/actions/setup\n")

    def test_docker_digest_passes(self):
        self.assertPasses("steps:\n  - uses: docker://alpine@sha256:%s\n" % ("a" * 64))

    def test_commented_out_line_is_skipped(self):
        self.assertPasses("steps:\n  # - uses: actions/checkout@v5\n  - run: echo hi\n")


if __name__ == "__main__":
    unittest.main()
