#!/usr/bin/env python3
"""Fail when a GitHub Actions `uses:` reference is not pinned to a full commit SHA.

Usage: check_action_pins.py [PATH...]        (default: .github)
Each PATH is a YAML file or a directory searched recursively for *.yml and *.yaml.
A `uses:` value passes when it is
  - a local action or reusable workflow (./...),
  - a docker:// image pinned by digest (docker://IMAGE@sha256:<64 hex>), or
  - OWNER/REPO[/PATH]@<40 hex> followed by a version comment (# vX.Y.Z).
Anything else fails: a tag, a branch, a short SHA, a SHA with no version comment,
a docker:// tag, or a `uses:` key whose value cannot be read on its line.
Commented-out lines are skipped. The number of failures allowed is zero: the
ratchet starts at zero because every action was pinned when it was added.
Exit 0 when every reference passes, 1 when any fails (FILE:LINE: reason),
2 when a PATH does not exist or no YAML file is found.
"""
import os
import re
import sys

KEY = re.compile(r"^\s*(?:-\s+)?uses\s*:")
USES = re.compile(r"""^\s*(?:-\s+)?uses\s*:\s*(?P<q>["']?)(?P<ref>[^\s"'#]+)(?P=q)\s*(?P<comment>#.*)?$""")
SHA_PIN = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:/[^@\s]+)?@[0-9a-f]{40}$")
DOCKER_DIGEST = re.compile(r"^docker://[^@\s]+@sha256:[0-9a-f]{64}$")
VERSION_COMMENT = re.compile(r"^#\s*v?\d+(?:\.\d+)*")


def check_line(line):
    """Return a failure reason for one line, or None when it passes or holds no uses: key."""
    if line.lstrip().startswith("#") or not KEY.match(line):
        return None
    m = USES.match(line.rstrip("\r\n"))
    if not m:
        return "uses: value cannot be read on this line"
    ref, comment = m.group("ref"), m.group("comment")
    if ref.startswith("./"):
        return None
    if ref.startswith("docker://"):
        return None if DOCKER_DIGEST.match(ref) else "docker image not pinned by digest: " + ref
    if not SHA_PIN.match(ref):
        return "not pinned to a full commit SHA: " + ref
    if not comment or not VERSION_COMMENT.match(comment):
        return "SHA pin has no version comment (# vX.Y.Z): " + ref
    return None


def yaml_files(paths):
    for p in paths:
        if os.path.isdir(p):
            for root, dirs, files in os.walk(p):
                dirs.sort()
                for name in sorted(files):
                    if name.endswith((".yml", ".yaml")):
                        yield os.path.join(root, name)
        elif os.path.isfile(p):
            yield p
        else:
            raise FileNotFoundError(p)


def main(argv):
    paths = argv or [".github"]
    try:
        files = list(yaml_files(paths))
    except FileNotFoundError as e:
        print("check_action_pins: no such path: %s" % e, file=sys.stderr)
        return 2
    if not files:
        print("check_action_pins: no YAML files under %s" % " ".join(paths), file=sys.stderr)
        return 2
    bad = 0
    for path in files:
        with open(path, encoding="utf-8") as f:
            for n, line in enumerate(f, 1):
                reason = check_line(line)
                if reason:
                    print("%s:%d: %s" % (path, n, reason))
                    bad += 1
    if bad:
        print("check_action_pins: %d unpinned action reference(s); pin each to a full commit SHA "
              "with a version comment, e.g. uses: actions/checkout@<40-hex-sha> # v5.1.0" % bad)
        return 1
    print("check_action_pins: %d file(s), every action reference pinned" % len(files))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
