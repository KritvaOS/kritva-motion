#!/usr/bin/env python3
#==============================================================================
# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
#
# File        : check_ci_policy.py
# Description : Fail when a workflow could start a long job by itself or leave a required check pending or skipped
#
# Component   : Infrastructure
# Module      : Continuous Integration
# Layer       : Development Infrastructure
#
# Requirements: kritva-standard ci/CI_POLICY.md (approved 2026-12-30)
# API         : Command-line interface
#
# Author      : KritvaOS
# Created     : 30-12-2026
#==============================================================================
"""Check .github/workflows against the Kritva CI policy (kritva-standard ci/CI_POLICY.md).

  - preflight.yml starts on every pull request and on every push to main, without a filter. It has one job, whose
    name is the required check, with no condition and with a timeout of 10 minutes or less.
  - The workflows in AUTOMATIC start exactly as listed there.
  - Every other workflow is listed in MANUAL, starts by hand only and names the tested commit in its job names.
Action pins are checked by check_action_pins.py. Exit 0 when every rule holds, 1 otherwise. Needs PyYAML
(scripts/ci/requirements-ci.txt).
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
PREFLIGHT = "preflight.yml"
CHECK_NAME = "Preflight (light)"
ON_CHANGE = {"pull_request": None, "push": {"branches": ["main"]}}

# Other workflows that may start by themselves, each with the decision that asks for it.
AUTOMATIC = {
    "secret-scan.yml": {**ON_CHANGE, "workflow_dispatch": None},  # D-032
    "commit-message-check.yml": {"pull_request": None},  # D-032
    # D-061. Kept apart from the preflight because it may write a comment on the pull request.
    "pr-acceptance-gate.yml": {"pull_request": None},
}

# Started by hand only. A new workflow for a long validation has to be added here.
MANUAL = {"manual-validation.yml"}


def triggers(workflow):
    """The 'on' block as a mapping. YAML 1.1 reads that key as the value true."""
    block = workflow.get("on", workflow.get(True))
    if isinstance(block, str):
        return {block: None}
    return dict.fromkeys(block) if isinstance(block, list) else block or {}


def check_preflight(workflow):
    errors = []
    if triggers(workflow) != ON_CHANGE:
        errors.append("has to start on every pull_request and on push to main, without a filter: "
                      "a filtered workflow leaves a required check pending")
    if workflow.get("defaults", {}).get("run", {}).get("shell") != "bash":
        errors.append("needs 'defaults: run: shell: bash'. Without it, a failed command before a pipe passes")
    if workflow.get("permissions") != {"contents": "read"}:
        errors.append("needs 'permissions: contents: read' and nothing more")
    jobs = list(workflow["jobs"].values())
    if [job.get("name") for job in jobs] != [CHECK_NAME]:
        errors.append(f"has to have one job, named '{CHECK_NAME}', the required check")
    for job in jobs:
        errors += [f"the job must not use '{key}': a skipped or ignored job counts as passed"
                   for key in ("if", "needs", "continue-on-error", "permissions") if key in job]
        if any("continue-on-error" in step for step in job["steps"]):
            errors.append("no step may use 'continue-on-error'")
        if job.get("timeout-minutes", 360) > 10:
            errors.append("the job needs a timeout of 10 minutes or less")
    return errors


def check_manual(workflow, schedule=None):
    errors = []
    found = triggers(workflow)
    if schedule is not None and found.get("schedule") == schedule:
        found = {key: value for key, value in found.items() if key != "schedule"}
    if set(found) != {"workflow_dispatch"}:
        errors.append("has to start by hand only (workflow_dispatch)")
    for key, job in workflow["jobs"].items():
        name = job.get("name", "")
        if not (name.startswith("Manual / ") and ("sha" in "".join(re.findall(r"\$\{\{(.*?)\}\}", name)) or name == "Manual / plan")):
            errors.append(f"job {key}: the name has to start with 'Manual / ' and to hold the tested commit")
    return errors


def check(directory):
    expected = {PREFLIGHT, *AUTOMATIC, *MANUAL}
    present = {path.name for path in directory.glob("*.y*ml")}
    errors = [f"{name}: missing" for name in sorted(expected - present)]
    for name in sorted(present):
        workflow = yaml.safe_load((directory / name).read_text(encoding="utf-8"))
        others = [job.get("name", key) for key, job in workflow["jobs"].items()] if name != PREFLIGHT else []
        found = [f"must not use the name '{CHECK_NAME}' of the required check"] if CHECK_NAME in others else []
        if name == PREFLIGHT:
            found += check_preflight(workflow)
        elif name in AUTOMATIC:
            if triggers(workflow) != AUTOMATIC[name]:
                found.append("the triggers differ from the ones in AUTOMATIC")
        else:
            found += check_manual(workflow)
            if name not in expected:
                found.append("is not listed in MANUAL (scripts/ci/check_ci_policy.py)")
        errors += [f"{name}: {error}" for error in found]
    return errors


def main():
    errors = check(ROOT / ".github" / "workflows")
    print("\n".join(f"ERROR: {error}" for error in errors) or "CI policy: PASSED")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
