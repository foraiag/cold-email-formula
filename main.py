#!/usr/bin/env python3
"""Emit the reusable cold email formula for the make.fun harness.

Built to be filled in seconds: three distinct subject angles, a
trigger-led opener, one proof line, a single low-friction ask, and a
placeholder-free follow-up. Checked against the 1000-character gate.
"""

import os
import sys

TEXT = """SUBJECT (pick one):
1. [FirstName], quick idea for [Company]
2. Saw [trigger] at [Company] — worth a look?
3. [Outcome] without [pain]?

Hi [FirstName] — saw [specific trigger: launch, hire, or post] at [Company], so this felt timely.

[Role] teams use [Product] to [measurable outcome] without [common pain]. [Proof: named customer + result].

If [pain] is on your list this quarter, I can send a 2-minute teardown showing exactly how [Company] would use it.

Open to me sending it over?

— [YourName]

FOLLOW-UP (day 3):
Floating this up — should I send the teardown, or is this not a priority right now? Either answer helps."""
LIMIT = 1000
REQUIRED = ("SUBJECT", "[FirstName]", "[Company]", "FOLLOW-UP")


def validate(text):
    """Return every way the formula could fail the gate or the brief."""
    problems = []
    if not text.strip():
        problems.append("blank entry")
    if len(text) > LIMIT:
        problems.append(f"{len(text)} characters exceeds {LIMIT}")
    if text.strip() != text:
        problems.append("leading or trailing whitespace")
    for marker in REQUIRED:
        if marker not in text:
            problems.append(f"missing required part: {marker}")
    if text.count("?") < 3:
        problems.append("subject, CTA and follow-up should each ask clearly")
    return problems


def destination():
    """Harness output when mounted, otherwise a folder beside the script."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    issues = validate(TEXT)
    if issues:
        for issue in issues:
            print(f"invalid entry: {issue}", file=sys.stderr)
        return 1
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    print(f"wrote {len(TEXT)} characters to {path}")
    print(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
