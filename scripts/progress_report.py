#!/usr/bin/env python3
#==============================================================================
# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
#
# File        : progress_report.py
# Description : Render status/STATUS.md (progress bars) from the pinned program snapshot
#
# Component   : Infrastructure
# Module      : Program Status Reporting
# Layer       : Development Infrastructure
#
# Requirements: kritva-program decisions D-120 and D-165, README standard D-055 sections 2 and 7
# API         : Command-line progress report generator and drift check
#
# Author      : KritvaOS
# Created     : 08-11-2026
#==============================================================================
"""Render or check status/STATUS.md from status/program_snapshot.json.

  progress_report.py --write    regenerate status/STATUS.md
  progress_report.py --check    exit 1 if status/STATUS.md differs from what the snapshot renders, or if the
                                snapshot is more than STALE_DAYS days old (or its age cannot be read)

The snapshot is this repository's slice of the kritva-program consolidated status, copied in by
kritva-program (tools/publish_repo_progress.py). This script does not read the program repository and
makes no network call, so a change of program data never turns this check red by itself. A refresh is
a deliberate pull request, and one is due at least every STALE_DAYS days: --check fails on an older snapshot
(--write only warns). STALE_DAYS is the program's documented age limit (D-165, age_warning_days in
kritva-program v2/tracking/sources.json).

The bar shows ACCEPTED weight only, as decided by kritva-program. Execution, evidence, acceptance and
release readiness stay separate rows and are never merged into one figure (README standard section 7).
This repository sends facts only and earns no credit by itself; this file is a derived snapshot that can
lag the program. Standard library only.
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

SNAPSHOT = Path("status/program_snapshot.json")
REPORT = Path("status/STATUS.md")
STATUS_JSON = Path("status/status.json")
WIDTH = 20
STALE_DAYS = 60  # kritva-program D-165: age_warning_days in v2/tracking/sources.json
SCHEMA_VERSION = 2
MILESTONES = ["M0", "M1", "M2", "M3", "M4", "M5", "M7", "M8"]  # M6 (physical validation) is on HOLD
REQUIRED = ["schema_version", "repo", "repository", "program", "foundation", "milestones", "baseline_tasks",
            "execution", "evidence_notes", "titles", "tasks"]


def bar(done, total, width=WIDTH):
    n = 0 if not total else round(width * done / total)
    return "█" * n + "░" * (width - n)


def fmt(x):
    return f"{x:g}"


def share(done, total):
    return f"{100 * done / total:.1f}%" if total else "n/a"


def rows(snap):
    """Progress rows: (label, accepted weight, total weight). Foundation first, then the V2 milestones."""
    out = []
    f = snap["foundation"]
    if f["weight"]:
        out.append(("Foundation (PRE_V2)", f["accepted_weight"], f["weight"]))
    for m in MILESTONES:
        v = snap["milestones"].get(m)
        if not v or not (v["baseline"] + v["point"]):
            continue
        title = snap["titles"].get(m, "")
        out.append((f"{m} {title}".strip(), v["accepted"], v["baseline"] + v["point"]))
    return out


def totals(snap):
    r = rows(snap)
    b = snap["baseline_tasks"]
    f = snap["foundation"]
    return {"accepted": sum(x[1] for x in r), "total": sum(x[2] for x in r),
            "accepted_tasks": f["accepted_tasks"] + b["accepted_tasks"],
            "tasks": f["tasks"] + b["baseline_tasks"] + b["rows"]}


def validate(snap):
    problems = [f"snapshot field missing: {k}" for k in REQUIRED if k not in snap]
    if problems:
        return problems
    if snap["schema_version"] != SCHEMA_VERSION:
        problems.append(f"snapshot schema_version {snap['schema_version']} is not {SCHEMA_VERSION}")
    t = totals(snap)
    if t["accepted"] > t["total"]:
        problems.append("accepted weight is larger than total weight")
    for label, a, n in rows(snap):
        if a > n:
            problems.append(f"{label}: accepted weight {fmt(a)} is larger than total {fmt(n)}")
    tasks = snap["tasks"]
    ids = [x["id"] for x in tasks]
    if len(ids) != len(set(ids)):
        problems.append("a task id appears twice in the snapshot")
    if sum(x["weight"] for x in tasks) != t["total"]:
        problems.append(f"task weights {fmt(sum(x['weight'] for x in tasks))} do not add up to total weight {fmt(t['total'])}")
    if sum(x["weight"] for x in tasks if x["accepted"]) != t["accepted"]:
        problems.append("accepted task weights do not add up to accepted weight")
    if len(tasks) != t["tasks"]:
        problems.append(f"{len(tasks)} task rows but {t['tasks']} tasks counted")
    return problems


def cell(text):
    return str(text).replace("|", "/").replace("\n", " ").strip()


def task_order(x):
    m = x["milestone"]
    return (0 if m == "Foundation" else 1 + int(m[1:]) if m[:1] == "M" and m[1:].isdigit() else 99, x["id"])


def task_tables(snap):
    L = []
    base = sorted((x for x in snap["tasks"] if x["kind"] == "baselined"), key=task_order)
    plan = sorted((x for x in snap["tasks"] if x["kind"] == "planned"), key=task_order)
    if base:
        L += ["## Baselined tasks", "",
              "Tasks in the approved program baseline. Weight is the baseline weight. Acceptance is decided by kritva-program; "
              "execution is this repository's own report.", "",
              "| Task | Title | Milestone | Weight | Execution | Acceptance |", "|---|---|---|---|---|---|"]
        for x in base:
            L.append(f"| `{x['id']}` | {cell(x['title'])} | {x['milestone']} | {fmt(x['weight'])} | {x['execution']} | "
                     f"{'ACCEPTED' if x['accepted'] else 'NOT ACCEPTED'} |")
        L.append("")
    if plan:
        L += ["## Planned tasks (not baselined)", "",
              "Owner-approved V2 planning scope that is not in the baseline yet. Weights are estimates (point value). "
              "These earn no credit until they are baselined and accepted.", "",
              "| Task | Title | Milestone | Estimated weight | Execution | Acceptance |", "|---|---|---|---|---|---|"]
        for x in plan:
            L.append(f"| `{x['id']}` | {cell(x['title'])} | {x['milestone']} | {fmt(x['weight'])} | {x['execution']} | NOT BASELINED |")
        L.append("")
    return L


def render(snap):
    t = totals(snap)
    p = snap["program"]
    ex = snap["execution"]
    L = ["<!-- GENERATED by scripts/progress_report.py from status/program_snapshot.json. Do not edit by hand. -->", "",
         f"# Progress: {snap['repository']}", "",
         f"Derived snapshot of the kritva-program status view, taken {p['generated_at']} at baseline v{p['baseline_version']}"
         f"{' (APPROVED)' if p.get('baseline_approved') else ' (NOT APPROVED)'}. It can lag the program. "
         f"The program view is the record: [{p['view']}]({p['view']}).", "",
         "This repository sends facts only and earns no program credit by itself. Acceptance is decided by kritva-program, "
         "and this file never approves anything.", "",
         "## Accepted progress", "",
         "```text",
         f"Accepted weight: {share(t['accepted'], t['total'])}  ({fmt(t['accepted'])} / {fmt(t['total'])} weight, "
         f"{t['accepted_tasks']} of {t['tasks']} tasks)",
         bar(t["accepted"], t["total"]), "```", "",
         "Accepted weight over total weight, where total covers completed Foundation work, baselined V2 tasks and "
         "owner-approved V2 planning tasks that are not baselined yet. Planning-only tasks are in the total and earn "
         "nothing until they are baselined and accepted. Weights are estimates.", "",
         "## Milestones", "",
         "| Milestone | Progress | Accepted / total weight | Share |", "|---|---|---|---|"]
    for label, a, n in rows(snap):
        L.append(f"| {label} | `{bar(a, n)}` | {fmt(a)} / {fmt(n)} | {share(a, n)} |")
    L.append(f"| **All** | `{bar(t['accepted'], t['total'])}` | **{fmt(t['accepted'])} / {fmt(t['total'])}** | **{share(t['accepted'], t['total'])}** |")
    L += ["", "Milestone dates are owner-approved planning dates in the program, not delivery commitments.", ""]
    L += task_tables(snap)
    L += ["## Four states, kept apart", "",
          "| State | This repository | Decided by |", "|---|---|---|",
          f"| Execution | {ex['complete']} of {ex['tasks']} baselined tasks reported COMPLETE by this repository | this repository's own report |",
          "| Evidence | " + ("; ".join(snap["evidence_notes"]) if snap["evidence_notes"] else "no evidence gap recorded for this repository in the program's evidence health")
          + " | the program's CI run verification |",
          f"| Acceptance | {fmt(t['accepted'])} / {fmt(t['total'])} weight (bar above) | kritva-program approvals |",
          f"| Release readiness | Program-level only: {p['release_state']}, evaluated {p.get('release_evaluated_at') or p['generated_at']} "
          "(READY means no open program release gate and every baseline task credited). It is not this repository's or any deliverable's "
          "readiness, and this progress figure is not readiness | program gates |", "",
          "Reported execution is not acceptance, and a bar is not release readiness. Refresh this file by running "
          "`tools/publish_repo_progress.py` in kritva-program and merging the resulting pull request here.", ""]
    return "\n".join(L)


def load(root):
    return json.loads((root / SNAPSHOT).read_text(encoding="utf-8"))


def identity_problem(root, snap):
    sj = root / STATUS_JSON
    if sj.is_file():
        repo = json.loads(sj.read_text(encoding="utf-8")).get("repo")
        if repo and repo != snap.get("repository"):
            return f"snapshot is for {snap.get('repository')} but {STATUS_JSON} reports {repo}"
    return None


def age_warning(snap, now=None):
    try:
        got = dt.datetime.strptime(snap["program"]["generated_at"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
    except (KeyError, ValueError):
        return "snapshot generated_at is missing or not in YYYY-MM-DDTHH:MM:SSZ form"
    days = ((now or dt.datetime.now(dt.timezone.utc)) - got).days
    return (f"snapshot is {days} days old (snapshots older than {STALE_DAYS} days are stale, kritva-program D-165); "
            "refresh it" if days > STALE_DAYS else None)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--write", action="store_true")
    g.add_argument("--check", action="store_true")
    ap.add_argument("--root", default=".")
    a = ap.parse_args(argv)
    root = Path(a.root)
    if not (root / SNAPSHOT).is_file():
        print(f"progress_report: {SNAPSHOT} not found")
        return 1
    snap = load(root)
    problems = validate(snap)
    ident = None if problems else identity_problem(root, snap)
    if ident:
        problems.append(ident)
    if problems:
        for x in problems:
            print(f"FAIL {x}")
        return 1
    text = render(snap)
    stale = age_warning(snap)
    if stale and a.check:
        print(f"FAIL {stale}")
        return 1
    if stale:
        print(f"WARN {stale}")
    if a.write:
        (root / REPORT).write_text(text, encoding="utf-8")
        print(f"progress_report: wrote {REPORT}")
        return 0
    have = (root / REPORT).read_text(encoding="utf-8") if (root / REPORT).is_file() else None
    if have != text:
        print(f"FAIL {REPORT} does not match {SNAPSHOT}: run `python3 scripts/progress_report.py --write`")
        return 1
    print(f"progress_report: PASS ({REPORT} matches {SNAPSHOT})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
