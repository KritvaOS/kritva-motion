#!/usr/bin/env python3
"""Fail when any given text file holds merge-conflict markers.

Usage: check_conflict_markers.py FILE...
Exit 0 when no markers are found, 1 when any are, printing FILE:LINE for each.
Binary files (NUL byte in the first 8 KiB) and missing paths are skipped.
"""
import re
import sys

START = re.compile(r"^<<<<<<<( |$)")
MIDDLE = re.compile(r"^=======$")
END = re.compile(r"^>>>>>>>( |$)")


def marker_lines(lines):
    """Return the 1-based line numbers that hold conflict markers.

    A bare "=======" line counts only inside an open "<<<<<<<" block, so
    reStructuredText or Markdown underlines are not reported.
    """
    found = []
    inside = False
    for number, line in enumerate(lines, 1):
        line = line.rstrip("\r\n")
        if START.match(line):
            inside = True
            found.append(number)
        elif END.match(line):
            inside = False
            found.append(number)
        elif inside and MIDDLE.match(line):
            found.append(number)
    return found


def main(paths):
    problems = 0
    for path in paths:
        try:
            with open(path, "rb") as handle:
                data = handle.read()
        except (FileNotFoundError, IsADirectoryError):
            continue
        if b"\0" in data[:8192]:
            continue
        for number in marker_lines(data.decode("utf-8", "replace").splitlines()):
            print(f"{path}:{number}: merge-conflict marker")
            problems += 1
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
