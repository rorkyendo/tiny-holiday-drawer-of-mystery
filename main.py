#!/usr/bin/env python3
"""Name a Tiny Holiday for Today — make.fun entry.

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it, at most 140 characters) to /output/entry.txt, as the
competition requires. The output directory can be overridden with
MAKEFUN_OUTPUT_DIR for local testing; the grader's /output is the
default.

The holiday: everyone keeps one drawer of mystery. The ritual is
finishable in two minutes today — open it, rescue one useful thing —
and "formally pardon" lands the small joke on the last clause without
explaining it.
"""

import os

LINE = (
    "Drawer of Mystery Day: open that one drawer, rescue one useful "
    "thing, and formally pardon everything else in it."
)


def main() -> None:
    # Gate checks, mirrored locally so a bad edit fails before submit.
    # Brief checks too: a named holiday, then a way to celebrate it.
    name, sep, celebration = LINE.partition(": ")
    assert sep and name.endswith(" Day"), "entry must name a holiday"
    assert celebration.endswith("."), "celebration must be one line"
    assert "\n" not in LINE, "entry must be one line"
    assert LINE.strip(), "entry must not be only whitespace"
    assert 1 <= len(LINE) <= 140, "entry outside 1-140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
