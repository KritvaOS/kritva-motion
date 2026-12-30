#!/usr/bin/env python3
#==============================================================================
# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
#
# File        : test_check_ci_policy.py
# Description : Tests of the CI policy checker: each rule is broken once in a copy of the real workflows
#
# Component   : Infrastructure
# Module      : Continuous Integration
# Layer       : Development Infrastructure
#
# Requirements: kritva-standard ci/CI_POLICY.md (approved 2026-12-30)
# API         : Python unittest
#
# Author      : KritvaOS
# Created     : 30-12-2026
#==============================================================================
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "ci"))

import check_ci_policy as policy  # noqa: E402


class CiPolicy(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name) / "workflows"
        shutil.copytree(ROOT / ".github" / "workflows", self.dir)

    def change(self, name, old, new):
        path = self.dir / name
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def assert_error(self, part):
        errors = policy.check(self.dir)
        self.assertTrue(any(part in error for error in errors), errors)

    def test_the_real_workflows_pass(self):
        self.assertEqual(policy.check(self.dir), [])

    def test_preflight_with_a_path_filter(self):
        self.change("preflight.yml", "  pull_request:\n", "  pull_request:\n    paths: [\"src/**\"]\n")
        self.assert_error("without a filter")

    def test_preflight_on_every_branch(self):
        self.change("preflight.yml", "    branches: [main]\n", "    branches: [main, develop]\n")
        self.assert_error("without a filter")

    def test_preflight_job_with_a_condition(self):
        self.change("preflight.yml", "    runs-on:", "    if: github.actor != 'x'\n    runs-on:")
        self.assert_error("'if'")

    def test_preflight_step_that_ignores_a_failure(self):
        self.change("preflight.yml", "      - name: CI policy\n", "      - name: CI policy\n        continue-on-error: true\n")
        self.assert_error("no step may use")

    def test_preflight_renamed(self):
        self.change("preflight.yml", "    name: Preflight (light)", "    name: Preflight")
        self.assert_error("the required check")

    def test_preflight_without_bash(self):
        self.change("preflight.yml", "    shell: bash", "    shell: sh")
        self.assert_error("shell: bash")

    def test_preflight_with_a_long_timeout(self):
        self.change("preflight.yml", "timeout-minutes: 10", "timeout-minutes: 60")
        self.assert_error("10 minutes or less")

    def test_preflight_missing(self):
        (self.dir / "preflight.yml").unlink()
        self.assert_error("preflight.yml: missing")

    def test_long_validation_with_an_automatic_trigger(self):
        for trigger in ("  push:\n", "  pull_request:\n", "  schedule:\n    - cron: \"0 1 * * *\"\n"):
            with self.subTest(trigger=trigger):
                self.setUp()
                self.change("manual-validation.yml", "  workflow_dispatch:\n", trigger + "  workflow_dispatch:\n")
                self.assert_error("by hand only")

    def test_long_validation_without_the_commit_in_the_name(self):
        text = (self.dir / "manual-validation.yml").read_text(encoding="utf-8")
        line = next(x for x in text.splitlines() if x.startswith("    name: Manual / ") and "sha" in x)
        self.change("manual-validation.yml", line, "    name: Manual / something")
        self.assert_error("the tested commit")

    def test_unknown_workflow(self):
        (self.dir / "new.yml").write_text("on: push\njobs:\n  a:\n    steps: []\n", encoding="utf-8")
        self.assert_error("not listed in MANUAL")

    def test_second_job_with_the_name_of_the_required_check(self):
        (self.dir / "new.yml").write_text("on: push\njobs:\n  a:\n    name: Preflight (light)\n    steps: []\n", encoding="utf-8")
        self.assert_error("must not use the name")

    def test_changed_trigger_of_the_secret_scan(self):
        self.change("secret-scan.yml", "  pull_request:\n", "")
        self.assert_error("secret-scan.yml: the triggers differ")


if __name__ == "__main__":
    unittest.main()
