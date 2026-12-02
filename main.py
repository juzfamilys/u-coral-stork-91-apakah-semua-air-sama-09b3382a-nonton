#!/usr/bin/env python3
"""Apakah semua air sama? -- one-line entry for make.fun.

The bounty asks, in Indonesian, for a one-line answer: is all water
the same, and why? Funny, sharp, or poetic is allowed, as long as it
stays one line and straight to the point. This program keeps that
answer and writes it, alone, into entry.txt inside the directory the
grader hands over through MAKEFUN_OUTPUT_DIR (/output when the
variable is not set).

Pure Python standard library: only os and sys are imported.
"""

import os
import sys

TEXT = "Tidak: air mineral bikin segar, air laut bikin haus, dan air mata mantan bikin kapok \u2014 sama-sama air, beda nasib."

LIMIT = 140


def abort(why):
    print("entry rejected: " + why, file=sys.stderr)
    return 1


def validate(line):
    if not line:
        return "the line is empty"
    if line != line.strip():
        return "stray space at an end of the line"
    if "\n" in line or "\r" in line:
        return "the line spans more than one line"
    if len(line) > LIMIT:
        return "the line is %d characters, over the %d limit" % (len(line), LIMIT)
    if not line.endswith("."):
        return "the line does not end with a full stop"
    return ""


def main(argv):
    if argv == ["--check"]:
        flaw = validate(TEXT)
        if flaw:
            return abort(flaw)
        print("line OK: %d characters, one line, ends with a period" % len(TEXT))
        return 0
    if argv:
        return abort("unknown arguments: " + " ".join(argv))
    flaw = validate(TEXT)
    if flaw:
        return abort(flaw)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    data = TEXT.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        back = handle.read()
    if back != data:
        return abort("what came back from disk is not what was written")
    print("%d bytes written to %s" % (len(data), path))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
