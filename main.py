#!/usr/bin/env python3
"""One line to your boss you'd never send.

The moment: a typo corrected via Reply All to 43 people at 9:02, then
thirteen minutes later the same boss asks why you never speak up.
The punch lands on the last three words: the CC button's body count.
Writes exactly one line to /output/entry.txt for the judge.
Pure Python standard library only; deterministic, no input, no network.
"""

import os
import sys

LINE = (
    "You corrected one typo via Reply All to 43 people at 9:02, "
    "then asked at 9:15 why I never speak up — "
    "because your CC button has a body count."
)

MAX_CHARS = 200


def validate(line):
    """Return a list of problems with the line (empty means valid)."""
    problems = []
    if not isinstance(line, str):
        return ["line is not text"]
    if not line.strip():
        problems.append("line is empty or only whitespace")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if "  " in line:
        problems.append("line has a double space")
    if "\n" in line or "\r" in line or "\t" in line:
        problems.append("line is not a single clean line")
    if len(line) > MAX_CHARS:
        problems.append("line is longer than 200 characters")
    if "Reply All" not in line:
        problems.append("line never names the Reply All moment")
    if "43 people" not in line:
        problems.append("line never counts the audience")
    if "9:02" not in line or "9:15" not in line:
        problems.append("line never names both timestamps")
    if not line.endswith("body count."):
        problems.append("line does not land on the body count")
    return problems


def output_path():
    """Grader path /output/entry.txt, overridable for local testing."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def write_entry():
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("invalid entry: " + problem, file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    print(LINE)
    return 0


def self_check():
    cases = [
        (LINE, True),
        ("", False),
        ("   ", False),
        (" " + LINE, False),
        (LINE + " ", False),
        (LINE.replace("43 people", "43  people"), False),
        (LINE.replace(" at 9:02,", "\nat 9:02,"), False),
        (LINE.replace(" at 9:02,", "\tat 9:02,"), False),
        ("x" * 201, False),
        ("My boss is annoying and meetings are bad.", False),
        (LINE.replace("43 people", "everyone"), False),
        (LINE.replace("9:15", "later"), False),
        (LINE.replace("body count.", "bad habit."), False),
    ]
    failures = 0
    for text, should_pass in cases:
        passed = not validate(text)
        if passed != should_pass:
            failures += 1
            print("FAIL case should_pass=%s text=%r" % (should_pass, text[:40]))
    if failures:
        print("self-check: %d failure(s)" % failures)
        return 1
    print("self-check OK: %d cases, line is %d chars" % (len(cases), len(LINE)))
    return 0


def main(argv):
    if argv == ["--check"]:
        return self_check()
    if argv:
        print("usage: python3 main.py [--check]", file=sys.stderr)
        return 2
    return write_entry()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
