#!/usr/bin/env python3
"""Regression test for the conflict-marker step of commit-message-check (kritva-motion issue 78).

Pull request 57 changed five files and left stash conflict markers in three of them (ACCEPTANCE_CRITERIA.md,
planning/CHANGELOG.md, planning/TASKS.md); pull request 58 removed them. This test rebuilds that change in a
throw-away git repository and runs the exact command of the workflow step on it: the step must fail and name the
three marked files, and must pass on the corrected change. The marker lines are built in code, so no file of this
repository holds a marker.
"""

import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = ROOT / ".github" / "workflows" / "commit-message-check.yml"
CHECKER = ROOT / "scripts" / "check_conflict_markers.py"
STEP = "Check changed files for merge-conflict markers"

START, MIDDLE, END = "<" * 7 + " Updated upstream", "=" * 7, ">" * 7 + " Stashed changes"

# The files of pull request 57 as they were on its base (shortened stand-ins with the same structure).
BASE = {
    "ACCEPTANCE_CRITERIA.md": "# Acceptance criteria\n\n| AC-307 | review |\n\n## 3C. Functional criteria\n\n"
                              "| AC-507 | review |\n\n## 4. Interface and API compatibility\n",
    "planning/CHANGELOG.md": "# Changelog\n\n## Unreleased\n\n- Closed milestone V2-M2-MOTION-003.\n\n"
                             "- KOS-MOTION-003 PR-02.\n\n- Started KOS-MOTION-003.\n",
    "planning/TASKS.md": "# Tasks\n\n| KOS-MOTION-002 | ACCEPTED |\n| KOS-MOTION-003 | ACCEPTED |\n\nLater tasks.\n",
    "status/STATUS.md": "# Progress\n\nSnapshot taken 2026-11-09 at baseline v12.\n",
    "status/program_snapshot.json": "{\n  \"baseline\": \"v12\"\n}\n",
}

# What pull request 57 merged: markers in the first three files, ordinary changes in the two status files.
PR57 = {
    "ACCEPTANCE_CRITERIA.md": "# Acceptance criteria\n\n| AC-307 | review |\n\n" + START + "\n## 3C. Functional criteria\n\n"
                              "| AC-507 | review |\n\n" + MIDDLE + "\n" + END + "\n## 4. Interface and API compatibility\n",
    "planning/CHANGELOG.md": "# Changelog\n\n## Unreleased\n\n" + START + "\n- Closed milestone V2-M2-MOTION-003.\n\n"
                             "- KOS-MOTION-003 PR-02.\n\n" + MIDDLE + "\n" + END + "\n- Started KOS-MOTION-003.\n",
    "planning/TASKS.md": "# Tasks\n\n| KOS-MOTION-002 | ACCEPTED |\n" + START + "\n| KOS-MOTION-003 | ACCEPTED |\n\nLater tasks.\n"
                         + MIDDLE + "\n| KOS-MOTION-003 | IN_PROGRESS |\n\nLater tasks.\n" + END + "\n",
    "status/STATUS.md": "# Progress\n\nSnapshot taken 2026-11-15 at baseline v14.\n",
    "status/program_snapshot.json": "{\n  \"baseline\": \"v14\"\n}\n",
}

# Lines of each marked file that hold a marker (1-based).
EXPECTED = {"ACCEPTANCE_CRITERIA.md": [5, 10, 11], "planning/CHANGELOG.md": [5, 10, 11], "planning/TASKS.md": [4, 8, 12]}


def step_command():
    """The run line of the workflow step, read from the workflow file itself."""
    lines = WORKFLOW.read_text(encoding="utf-8").splitlines()
    for i, line in enumerate(lines):
        if line.strip() == f"- name: {STEP}":
            indent = len(line) - len(line.lstrip())
            for nxt in lines[i + 1:]:
                if nxt.strip().startswith("- ") and len(nxt) - len(nxt.lstrip()) == indent:
                    break
                m = re.match(r"^\s*run:\s*(.+)$", nxt)
                if m:
                    return m.group(1)
    return None


class ConflictMarkerStep(unittest.TestCase):
    def setUp(self):
        self.command = step_command()
        self.assertIsNotNone(self.command, f"{WORKFLOW.name} has no step named {STEP!r} with a run line")
        self.tmp = tempfile.mkdtemp()
        self.env = dict(os.environ, GIT_AUTHOR_NAME="test", GIT_AUTHOR_EMAIL="", GIT_COMMITTER_NAME="test",
                        GIT_COMMITTER_EMAIL="", GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", BASE_REF="main")
        self.git("init", "-q")
        self.write(BASE)
        (Path(self.tmp) / "scripts").mkdir()
        shutil.copy(CHECKER, Path(self.tmp) / "scripts" / CHECKER.name)
        self.commit("base")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.tmp, env=self.env, check=True, capture_output=True)

    def write(self, files):
        for name, text in files.items():
            path = Path(self.tmp) / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")

    def commit(self, message):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", message)

    def run_step(self):
        p = subprocess.run(["bash", "--noprofile", "--norc", "-eo", "pipefail", "-c", self.command],
                           cwd=self.tmp, env=self.env, capture_output=True, text=True)
        return p.returncode, p.stdout + p.stderr

    def test_the_pull_request_57_change_fails_and_names_the_three_marked_files(self):
        self.write(PR57)
        self.commit("pull request 57")
        code, out = self.run_step()
        self.assertNotEqual(code, 0, out)
        found = {}
        for line in out.splitlines():
            m = re.match(r"^(.+):(\d+): merge-conflict marker$", line)
            if m:
                found.setdefault(m.group(1), []).append(int(m.group(2)))
        self.assertEqual(found, EXPECTED, out)

    def test_the_corrected_change_passes(self):
        fixed = dict(PR57)
        fixed.update({name: BASE[name] for name in EXPECTED})   # pull request 58 restored the three files
        self.write(fixed)
        self.commit("pull request 57 without markers")
        code, out = self.run_step()
        self.assertEqual(code, 0, out)

    def test_a_marker_in_a_file_the_change_does_not_touch_is_not_checked(self):
        self.write({"old.md": START + "\n" + END + "\n"})
        self.commit("old marker on the base")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.write({"status/STATUS.md": "# Progress\n\nrefreshed\n"})
        self.commit("unrelated change")
        code, out = self.run_step()
        self.assertEqual(code, 0, out)

    def test_a_deleted_file_is_skipped(self):
        (Path(self.tmp) / "planning" / "TASKS.md").unlink()
        self.commit("delete")
        code, out = self.run_step()
        self.assertEqual(code, 0, out)


if __name__ == "__main__":
    unittest.main()
